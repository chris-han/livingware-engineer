# Research foundations and implementation precedents

Conditional reference for design justification, not a required reading list, package dependency, or claim of validated Livingware performance. The integrated methodology is Livingware's synthesis; no listed publication establishes the complete workflow or its effectiveness.

| Source / project | Reusable insight | Limit |
| --- | --- | --- |
| Studer, Benjamins and Fensel, [Knowledge Engineering: Principles and Methods (1998)](https://doi.org/10.1016/S0169-023X(97)00056-6); CommonKADS, Schreiber et al., Knowledge Engineering and Management (2000) | Knowledge construction is modeling, not mere transfer; distinguish domain, inference and task knowledge. | Historical methods do not prescribe LLM-era runtime ownership. |
| Noy and McGuinness, [Ontology Development 101](https://protege.stanford.edu/publications/ontology_development/ontology101-noy-mcguinness.html) | Competency questions, scope, reuse, iterative ontology construction. | Ontology design is one path, not a universal representation requirement. |
| Klein et al., Critical Decision Method for Eliciting Knowledge (1989) | Elicit cues, decisions and expert experience from concrete events. | Elicited accounts are evidence, not automatically general rules. |
| Suárez-Figueroa et al., NeOn Methodology | Reuse, reengineering, alignment and non-linear knowledge engineering scenarios. | Ontology-network focus; adapt rather than impose its artifact/process model. |
| [W3C PROV](https://www.w3.org/TR/prov-overview/) | Provenance of entities, activities and agents; derivation and responsibility. | Provenance does not by itself verify a claim or grant authority. |
| [DSPy (ICLR 2024)](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f1cf02ce09757f57c3b93c0db83181e0-Abstract-Conference.html) | Separate semantic task interfaces from a particular prompt implementation. | Optimization is not proof of knowledge fidelity. |
| [Bench4KE](https://arxiv.org/abs/2505.24554) and [CQ4OE](https://github.com/oeg-upm/cq4oe-benchmark) | Measure knowledge requirements and ontology construction with scoped reference tasks; preserve prediction/reference separation. | A benchmark's domain and tasks bound its claims. |
| [OntoURL](https://doi.org/10.1016/j.websem.2026.100886) | Separate understanding, reasoning and learning tasks. | Do not infer local system capability from published model scores. |
| [LinkML](https://github.com/linkml/linkml), [Ontology Development Kit](https://github.com/INCATools/ontology-development-kit), [ROBOT](https://github.com/ontodev/robot) | Semantic schemas independent of physical representation; versioned knowledge artifacts and focused validation. | No particular ontology stack is required. |
| [OpenFisca](https://github.com/openfisca/openfisca-core) | Distinguish rule basis, entity, types, periods and executable computation. | Domain-specific, not a general-purpose legal interpreter; no code adoption implied. |
| [Claude Knowledge Wiki](https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki) | Source-linked, reusable descriptive knowledge can create value without formal compilation. | No equivalence between summary and source truth, or implicit production readiness. |

Use primary papers and actual source code when a decision depends on a particular empirical or implementation claim. Follow research-methodology for a new research question or original experiment and the existing dependency decision process for actual adoption. This reference records design precedents, not a benchmark run or license review.
