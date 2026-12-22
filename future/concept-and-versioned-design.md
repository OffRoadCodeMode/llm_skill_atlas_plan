# Separate concept work from agreed designs by version

- **Status:** implemented in Atlas 3.0.0 (see `../shared/design-baselines.md`,
  `../shared/templates/{design-index,design-baseline,design-discussion}.md`)
- **Origin:** CIA Vault, 2026-12-22. Follow-up to [Design discussions](design-discussions.md).

## Problem

A new reader opening `design/` should be able to answer two questions without reading every document: **What have we agreed to build for this version? Where can I explore alternatives without changing that agreement?**

Today a research-stage system can have polished diagrams, working examples, discussions and valid decisions in the same tree. `status: draft` helps inside a file but not in a folder listing. A committed decision covers its stated choice, not every detail of a diagram that cites it. A successful spike is evidence, not design approval.

## Proposal

Make the difference visible in the structure of each system's `design/` folder. Reserve `concept/` for exploration and give each agreed product version its own home, starting with `MVP/` where appropriate. The names below illustrate the idea; create folders only when there is content.

```text
<system>/design/
├── INDEX.md                 # Agreed baselines, current target, concepts and gaps
├── concept/                 # Working ideas, not instructions to build
│   ├── discussions/         # Dated history of the thinking
│   ├── diagrams/            # Journeys, competing options, experiments
│   ├── decisions/           # Directional DRs or links to relevant decisions
│   └── alternative-a.md
├── MVP/                     # Only what has been explicitly agreed for MVP
│   ├── INDEX.md             # Approved scope, references and outstanding gaps
│   ├── architecture.md
│   ├── decisions/
│   ├── diagrams/
│   └── contracts/
├── V1/                      # Next agreed baseline, if distinct from MVP
│   ├── decisions/
│   └── diagrams/
└── V2/                      # Same structure when needed
```

### How a design becomes agreed

1. Start alternatives, worked examples and exploratory diagrams in `concept/`, even when targeting a particular release. Preserve dated discussions as history. A concept can cite an existing commitment without acquiring its authority.
2. Ask the design owner to confirm the exact scope and target version. A polished draft, a merge, a passed spike or inclusion in `project/MVP.md` is not approval. Neither the folder name nor `status: fresh` is sufficient evidence on its own.
3. Publish only the accepted parts in the version folder. Record who agreed, when, the scope, source concept and applicable decision IDs. Link both ways. Leave rejected options, verbatim discussions and unsettled details in `concept/`. If only part of a design is agreed, label the remaining gaps in the version index.
4. Explore changes back in `concept/` without silently editing the agreed baseline. On approval, explicitly amend that version or record a successor with links to what it replaces. Keep earlier versions readable. A design version is not evidence that it has shipped.

### Decisions and agent behaviour

- Keep decision identity per owner, not per folder: `vault/DR-001` remains one record across versions. Retain commitment, history, supersession and the global `DECISIONS.md` entry. Use links where multiple versions share a decision. Do not duplicate or renumber a DR when promoting a concept. Keep project and workstream decisions at their existing scopes.
- Allow valid system-wide commitments before any release design exists. During migration, leave those records at their existing canonical paths and link them rather than forcing them into an unapproved version. Treat the permanent home for shared DRs as an open question.
- The system index and agent resume guidance should name the selected baseline or state **no agreed design yet**. Use applicable commitments and the requested version's approved material for implementation. Show concepts as context only, including in search results. Never fall back to the newest draft or count it as an approved design for a gate.

## Worked example: CIA Vault

The café record-to-Markdown walkthrough, the meeting discussion and competing ways to handle concurrent edits are concept material. The PostgreSQL authority in `vault/DR-001` can remain committed without approving the example schema. `vault/DR-002` is directional; the TigerFS trial does not select an engine. The spike stays under `spikes/` as evidence. The index can honestly report **no agreed MVP design yet**. Later, if the owner accepts one data flow but not TigerFS, publish that flow alone and leave engine selection open.

## Handoff for an Atlas implementation session

- Reconcile this proposal with [Design discussions](design-discussions.md) (`design/discussions/` versus `design/concept/discussions/`) and [Standalone plan artifacts](standalone-plan-artifacts.md). Update conventions, software phase guidance, templates, skills and examples together. Do not equate the research/design phase with approval status.
- Review path assumptions in decision, diagram and contract discovery, `scripts/atlas-check.py`, audit/gates, resume and delivery integration. Preserve owner-qualified links, feature `release:` mappings and cross-system contract references. Check downstream readers such as PackHound before switching paths.
- Support existing flat layouts during transition. Produce a reviewable classification and link-repair plan before moving anything. Flag ambiguous material for its owner; never auto-approve from the old path. Roll out to CIA and assess PackHound separately after Atlas support is ready.
- Test four cases: only concepts exist; a small part is approved for MVP; MVP remains authoritative while V1 is explored; a legacy plan with shared DRs and contract links migrates without duplicate IDs or broken references.

## Open design questions

- Should version names follow release IDs, and is MVP an alias for V1 or a separate baseline? How do `MVP-light` and `Later` map, if at all?
- Should each version be a complete snapshot or explicitly inherit unchanged parts of an earlier version?
- Where should a cross-version system decision live permanently: a shared register with per-version links, or the first applicable version?
- What is the smallest review record that lets a person and the validator distinguish approved scope from a copy of a draft?
