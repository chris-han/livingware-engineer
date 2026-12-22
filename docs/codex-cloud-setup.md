# Livingware Engineer in Codex Cloud

Use this for a reusable **Codex Cloud** environment, such as `semantier-runtime`. The official [Cloud environment guide](https://learn.chatgpt.com/docs/environments/cloud-environments#reuse-and-update-saved-state) distinguishes preparing an Install script from publishing its filesystem for new tasks. A repository refresh and a running task do not rerun this setup. Keep this out of the Start skill, which is for starting and checking project services.

## Prepare the environment

1. Edit the named environment's draft. Keep its existing repository, application setup and permissions. The setup runner needs Git and a Codex CLI with `plugin marketplace add` and `plugin add`, writing to the persistent profile included in the prepared filesystem. Do not point `CODEX_HOME` at a temporary directory for the published setup.
2. Set `LIVINGWARE_EXPECTED_SHA` to the **reviewed full commit SHA** on [Livingware main](https://github.com/chris-han/livingware-engineer/commits/main/). Each published snapshot pins one reviewed revision; later upgrades change this value and prepare a new snapshot. A known release is [7.4.0 at `78db45a`](https://github.com/chris-han/livingware-engineer/commit/78db45a8b763ba430d9baf934d5cf3f6a27c4f6c); the refresh must still match the exact SHA you select.
3. Allow access to the public `chris-han/livingware-engineer` repository. If Git access is limited to selected repositories, explicitly allow it through the environment's repository controls. Keep other restrictions intact. The public checkout does not require copying a personal PAT, SSH key, Codex auth file or browser session into the snapshot.

Append this Bash block to the existing **Install script**:

```bash
(
  set -euo pipefail
  : "${LIVINGWARE_EXPECTED_SHA:?Set the reviewed Livingware main commit SHA}"
  [[ "$LIVINGWARE_EXPECTED_SHA" =~ ^[0-9a-f]{40}$ ]]
  command -v codex >/dev/null
  command -v git >/dev/null

  market="${CODEX_HOME:-$HOME/.codex}/.tmp/marketplaces/livingware-engineer"
  if [[ ! -e "$market/.git" ]]; then
    codex plugin marketplace add chris-han/livingware-engineer --ref main
  elif [[ "$(git -C "$market" rev-parse HEAD)" != "$LIVINGWARE_EXPECTED_SHA" ]]; then
    codex plugin marketplace upgrade livingware-engineer
  fi

  actual_sha="$(git -C "$market" rev-parse HEAD)"
  if [[ "$actual_sha" != "$LIVINGWARE_EXPECTED_SHA" ]]; then
    printf 'Livingware source mismatch: expected %s, got %s\n' "$LIVINGWARE_EXPECTED_SHA" "$actual_sha" >&2
    exit 1
  fi
  codex plugin add livingware-engineer@livingware-engineer
  codex plugin list --marketplace livingware-engineer
  printf 'Livingware marketplace source: %s\n' "$actual_sha"
)
```

First-time registration and a same-pin rerun use the native Marketplace CLI. A changed tip must pass the SHA check before installation; do not replace the pin just to pass setup. If setup lacks the CLI or repository access, fix that prerequisite or stop the setup; do not copy caches or individual skill files to simulate a Marketplace install.

## Publish and verify discovery

1. Run setup, confirm the expected SHA and the `installed, enabled` version, then **Save and Publish** (or **Republish**). New tasks get the prepared state; running tasks do not change.
2. In the next fresh Cloud task using that environment, ask Codex to identify Livingware’s `frontend-design` skill and state its design-authority rule without editing files. Verify it uses the installed Livingware skill, not an unrelated same-named skill or a file opened manually. A terminal `plugin list` pass only verifies that runner's installation, not the hosted Agent’s discovery.
3. If the hosted Agent cannot discover the plugin, use a supported account/workspace plugin source in the same workspace, where available. See [Cloud plugin discovery](https://learn.chatgpt.com/docs/plugins#check-a-plugin-in-an-existing-codex-cloud-chat) and, for workspace admins, [GitHub marketplace import](https://learn.chatgpt.com/docs/enterprise/plugin-management). A Windows or WSL installation alone does not sync to Cloud. Keep discovery marked unverified until a fresh task can load the skill.

On upgrades, update the reviewed SHA and republish only after the setup check succeeds. Keep independent skills and running tasks unchanged.
