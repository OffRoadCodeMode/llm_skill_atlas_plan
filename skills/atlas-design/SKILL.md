---
name: atlas-design
description: Software/system design work in an Atlas project — architecture,
  interface contracts, FEAT-NNN feature specs, diagrams (Mermaid/Excalidraw),
  technical spikes, system-map maintenance, Design It Twice for high-bar
  DRs, and the standards/patterns readiness check. Use for anything in a
  system's design/ or features/ folder.
version: 2.1.0
---

# atlas-design — Architecture, contracts, specs, spikes

Dependencies: `../_atlas/domains/<domain>/phases.md`,
`../_atlas/system-lifecycle.md`, `../_atlas/diagram.md`; software pack:
`../_atlas/domains/software/{contracts,spikes,repos}.md` + `templates/`.

## Architecture & system map

- Architecture work produces DRs for key choices + component decomposition
  + data-flow diagrams in `<sys>/design/` (diagrams under
  `design/diagrams/`, Mermaid preferred; Excalidraw companion skill where
  available — `../_atlas/diagram.md`).
- Keep `project/overview/system-map.md` and per-system maps in sync with
  every new edge — inline, same action (`../_atlas/conventions.md` →
  "System maps").

## Contracts

For every cross-system edge, write or update a contract:
`<producer>/design/contracts/<name>.md` (template
`../_atlas/domains/software/templates/contract.md`), linked from both
systems' INDEX and the system-map edge. Patterns, sequencing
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

## Spikes

Timeboxed experiments (spec → run → results) per
`../_atlas/domains/software/spikes.md` +
`templates/{spike-spec,spike-results}.md`. Concluded spikes that settle a
choice → `Call the Skill tool with "atlas-decision"` + gate re-check.

## Design It Twice (high-bar DRs)

For architecture decisions that are expensive to reverse, generate **two or
three genuinely different designs in parallel** — constrained subagents
(`../_atlas/hosts/<host>.md` → Delegation), each given the same constraints
but a different mandated approach. Compare on the DR's Options table with
real trade-offs, then recommend. Capture the winner as a DR via
`Call the Skill tool with "atlas-decision"`.

## Standards & patterns readiness

Before design work advances a system toward `implementation`, check:
per-system coding standards (`project/standards/coding-standards.md` and/or
`systems/<sys>/standards.md`) and documented cross-system patterns/
contracts. Missing → warn and propose writing them first
(`../_atlas/domains/software/phases.md` → pre-implementation gate).
