"""Native SQLite custody for one Livingware dependency plan (stdlib only)."""
from contextlib import closing, contextmanager
import json
import os
from pathlib import Path
import sqlite3
from uuid import uuid4


APPLICATION_ID = 0x4C574450  # LWDP

SCHEMA = (
    "CREATE TABLE graph (id INTEGER PRIMARY KEY CHECK(id = 1), payload TEXT NOT NULL)",
    "CREATE TABLE packages (name TEXT PRIMARY KEY, payload TEXT NOT NULL)",
    "CREATE TABLE facts (property TEXT PRIMARY KEY, payload TEXT NOT NULL)",
)


def dump(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


@contextmanager
def connect(path, mode, *, initialize=False):
    path = Path(path).resolve()
    with closing(sqlite3.connect(path.as_uri() + "?mode=" + mode, uri=True, timeout=5)) as db:
        with db:
            if mode == "rw":
                db.execute("PRAGMA synchronous = FULL")
                db.execute("BEGIN IMMEDIATE")
            else:
                db.execute("BEGIN")
            if not initialize:
                kind = db.execute("PRAGMA application_id").fetchone()[0]
                schema = db.execute("PRAGMA user_version").fetchone()[0]
                if (kind, schema) != (APPLICATION_ID, 1):
                    raise ValueError("not a supported Livingware dependency database")
            yield db


def read(db):
    row = db.execute("SELECT payload FROM graph WHERE id=1").fetchone()
    if row is None:
        raise ValueError("dependency database has no initialized graph")
    return dict(
        json.loads(row[0]),
        packages={name: json.loads(value) for name, value in db.execute("SELECT name, payload FROM packages")},
        facts={prop: json.loads(value) for prop, value in db.execute("SELECT property, payload FROM facts")},
    )


def write_meta(db, snapshot):
    meta = {k: v for k, v in snapshot.items() if k not in {"packages", "facts"}}
    db.execute("INSERT OR REPLACE INTO graph VALUES (1, ?)", (dump(meta),))


def write_snapshot(db, snapshot):
    write_meta(db, snapshot)
    db.execute("DELETE FROM packages")
    db.execute("DELETE FROM facts")
    db.executemany("INSERT INTO packages VALUES (?, ?)", (
        (name, dump(value)) for name, value in snapshot["packages"].items()
    ))
    db.executemany("INSERT INTO facts VALUES (?, ?)", (
        (prop, dump(value)) for prop, value in snapshot.get("facts", {}).items()
    ))


def init(path, snapshot, calculate):
    calculate(snapshot)
    path = Path(path)
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(fd)
    try:
        with connect(path, "rw", initialize=True) as db:
            db.execute(f"PRAGMA application_id = {APPLICATION_ID}")
            db.execute("PRAGMA user_version = 1")
            for statement in SCHEMA:
                db.execute(statement)
            write_snapshot(db, snapshot)
    except Exception:
        path.unlink()
        raise


def snapshot(path):
    with connect(path, "ro") as db:
        return read(db)


def check_revision(current, expected):
    if current["revision"] != expected:
        raise ValueError("stale dependency revision; reload before writing")


def bump(snapshot):
    snapshot["revision"] = uuid4().hex


def replace(path, expected, replacement, calculate):
    """Replace the graph definition for a material replan, never drop live status silently."""
    with connect(path, "rw") as db:
        current = read(db)
        check_revision(current, expected)
        for name, package in current["packages"].items():
            state = package.get("state", "pending")
            if state == "pending":
                continue
            new = replacement["packages"].get(name)
            if new is None or new.get("state") != state or new.get("consumed", []) != package.get("consumed", []):
                raise ValueError(f"replan must preserve recorded state and consumption: {name}")
        for name, package in replacement["packages"].items():
            if package.get("state", "pending") != current["packages"].get(name, {}).get("state", "pending"):
                raise ValueError(f"use transition to change task state: {name}")
        bump(replacement)
        result = calculate(replacement)
        write_snapshot(db, replacement)
        return result


def transition(path, expected, name, change, calculate):
    """Atomically record one task state and its evidence at the expected revision."""
    if not isinstance(change, dict) or change.keys() - {"state", "consumed", "facts", "reconciled"}:
        raise ValueError("transition accepts state, consumed, facts, and reconciled")
    with connect(path, "rw") as db:
        current = read(db)
        check_revision(current, expected)
        package = current["packages"][name]
        before = package.get("state", "pending")
        after = change["state"]
        if (before, after) not in {("pending", "running"), ("running", "done"), ("running", "pending")}:
            raise ValueError(f"unsupported task transition: {before} to {after}")
        if before == "pending" and name not in calculate(current)["ready"]:
            raise ValueError("task is not authorized and dependency-ready")
        if after == "pending" and change.get("reconciled") is not True:
            raise ValueError("read back interrupted effects before returning a task to pending")
        if after != "pending" and "reconciled" in change:
            raise ValueError("reconciled is only used when returning a task to pending")
        if "consumed" in change:
            refs = change["consumed"]
            if not isinstance(refs, list) or any(not isinstance(ref, str) or not ref.strip() for ref in refs):
                raise ValueError("consumed must list exact evidence references")
            package["consumed"] = refs
        facts = change.get("facts", {})
        if not isinstance(facts, dict):
            raise ValueError("facts must map properties to complete evidence record lists")
        current["facts"].update(facts)
        package["state"] = after
        bump(current)
        result = calculate(current)
        if after == "done" and name not in result["accepted"]:
            raise ValueError("done requires qualified evidence for the package and its acceptance dependencies")
        write_meta(db, current)
        db.execute("UPDATE packages SET payload=? WHERE name=?", (dump(package), name))
        db.executemany("INSERT OR REPLACE INTO facts VALUES (?, ?)", (
            (prop, dump(records)) for prop, records in facts.items()
        ))
        return result
