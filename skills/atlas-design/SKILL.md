---
name: atlas-design
description: Software/system design work in an Atlas project — architecture,
  interface contracts, FEAT-NNN feature specs, diagrams (Mermaid/Excalidraw),
  technical spikes, system-map maintenance, Design It Twice for high-bar
  DRs, and the standards/patterns readiness check. Use for anything in a
  system's design/ or features/ folder.
version: 3.0.0
---

# atlas-design — Architecture, contracts, specs, spikes

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol.

Dependencies: `../_atlas/domains/<domain>/phases.md`,
`../_atlas/system-lifecycle.md`, `../_atlas/diagram.md`,
`../_atlas/design-baselines.md` (concept vs agreed contract); software pack:
`../_atlas/domains/software/{contracts,spikes,repos}.md` + `templates/`.

## Concept vs agreed design (read first)

`<sys>/design/` separates exploration from agreement
(`../_atlas/design-baselines.md`):

- **Working material lives in `design/concept/`** — loose docs, `diagrams/`,
  `contracts/`, `discussions/YYYY-MM-DD-topic.md`. Nothing flat under
  `design/` except `INDEX.md`, `decisions/`, `concept/`, and version folders.
- **Agreed material lives in `design/<version>/`** — created only when the
  design owner explicitly approves scope + version (approver, date, scope,
  provenance recorded in the baseline INDEX; template
  `../_atlas/templates/design-baseline.md`). `design/INDEX.md` → `selected:`
  names the baseline or `none`.
- Design work produces concept docs, discussions, and DRs — **not**
  approvals. When the owner agrees a scope, publish the accepted pieces into
  the version folder — the source stays in `concept/` — link both ways, and
  update `design/INDEX.md` + the system INDEX *Design* section in the same
  action.

## Architecture & system map

- Architecture work produces DRs for key choices + component decomposition
  + data-flow diagrams (exploratory diagrams under
  `design/concept/diagrams/`, Mermaid preferred; Excalidraw companion skill
  where available — `../_atlas/diagram.md`). Approved diagrams land in
  `design/<version>/diagrams/` on baseline approval.
- Keep `project/overview/system-map.md` and per-system maps in sync with
  every new edge — inline, same action (`../_atlas/conventions.md` →
  "System maps").

## Contracts

For every cross-system edge, write or update a contract:
`<producer>/design/concept/contracts/<name>.md` while working (template
`../_atlas/domains/software/templates/contract.md`), linked from both
systems' INDEX and the system-map edge. An approved contract **publishes the
accepted pieces** into `design/<version>/contracts/` with its baseline —
retain the source draft in `concept/contracts/` and update the consumer/INDEX
links and the system-map edge to the published path; never overwrite an
active (approved) contract file with a newer draft. Patterns, sequencing
(`FEAT-A` producer → `FEAT-B` consumer via `depends_on:`), and the
breaking-change rule: `../_atlas/domains/software/contracts.md`.

## Feature specs (FEAT-NNN-<slug>.md)

- Template `../_atlas/domains/software/templates/feature-spec.md`; carries
  `release:`, `repo:`, optional `depends_on:`, checkable ACs, Context
  pointers, and a mechanical `Delivery:` line.
- **Ownership boundary (hard):** the spec is the whole Atlas-side record.
  Coding tasks live **only** in the downstream dev tracker — never mirror
  them into Atlas `TASKS.md` (`../_atlas/conventions.md` → Atlas vs.
  Dev-Tracker ownership).
- Follow the accuracy rules: code is the truth; invariants name their
  enforcing module (`../_atlas/conventions.md` → "Accuracy rules").
- `release:` and `Delivery:` stay independent of design approval; set
  `baseline:` to the agreed `design/<version>/` when the spec implements an
  approved scope (`../_atlas/design-baselines.md` → "Versions and releases").

## Spikes

Timeboxed experiments (spec → run → results) per
`../_atlas/domains/software/spikes.md` +
`templates/{spike-spec,spike-results}.md`. Concluded spikes that settle a
choice → `Call the Skill tool with "atlas-decision"` + gate re-check.

## Design It Twice (high-bar DRs)

For architecture decisions that are expensive to reverse, generate **two or
three genuinely different designs in parallel** — constrained subagents
(`../_atlas/hosts/<host>.md` → Delegation), each given the same constraints
but a different mandated approach. Write the candidates into
`design/concept/` (they are explorations, however polished). Compare on the
DR's Options table with real trade-offs, then recommend. Capture the winner
as a DR via `Call the Skill tool with "atlas-decision"` — the DR settles the
choice; only owner approval promotes any candidate into a baseline.

## Standards & patterns readiness

Before design work advances a system toward `implementation`, check:
per-system coding standards (`project/standards/coding-standards.md` and/or
`systems/<sys>/standards.md`) and documented cross-system patterns/
contracts. Missing → warn and propose writing them first
(`../_atlas/domains/software/phases.md` → pre-implementation gate).
