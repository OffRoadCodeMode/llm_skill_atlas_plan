---
name: atlas-system
description: Create, evolve, split, retire, or advance Atlas systems and
  hierarchical sub-systems. Handles brownfield registration at actual
  phase, promotion of pre-system research and directional DRs, inline
  scope-checks at gates, and the pre-implementation standards/patterns
  warning. Use when a new buildable thing emerges or a system's phase
  changes.
version: 3.0.0
---

# atlas-system — System lifecycle

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol.

Full spec: `../_atlas/system-lifecycle.md`. Template:
`../_atlas/templates/system/INDEX.md`. Phases per domain pack:
`../_atlas/domains/<domain>/phases.md`. Design baselines:
`../_atlas/design-baselines.md`.

## Create

- Systems **emerge** — recommend (name, type, boundaries), user confirms.
  Then scaffold `INDEX.md` (`type: system`, `system_type`, `parent`,
  `status`, `phase`, `repo:`), update `DASHBOARD.md` row + `system-map.md`
  inline. No empty subfolders — folders appear with their first artifact.
- Sub-systems live in `<parent>/systems/<sub>/` with `parent:` set; same
  structure recursively.
- **Brownfield registration:** systems that already exist (code, running
  services) register at their *actual* phase — don't walk them through
  gates retroactively; note the registration in the INDEX Origin section.

## Promote (pre-system → system)

When a candidate system materializes (from `MVP.md` → Candidate systems,
or `project/research/` work):

- `git mv` the relevant research docs into `<sys>/research/` and
  **directional** DRs into `<sys>/design/decisions/` (re-qualify IDs:
  `project/DR-003` → `sys/DR-001` per-owner numbering; update links and the
  DECISIONS.md row in the same action).
- Re-check each promoted DR's `commitment:` — most flip to `committed` or
  get superseded once they land in a real system.

## Advance (the gate)

- Propose the advance **the moment a gate looks met** — a DR answers the
  last RG, a spike concludes, a later-phase artifact lands, session
  resume/end. Ask with evidence: *"RG-002 answered by DR-004, spikes
  concluded — advance feed-collector to requirements?"*
- Every exit criterion must be satisfied by a **named artifact**; blocking
  OQs hold the gate. Never skip a phase silently — name skipped gates.
- **Design-phase and later gates name the baseline.** Where a gate requires
  an agreed design, it is satisfied only by an approved
  `design/<version>/` baseline (exact scope + version — see
  `../_atlas/design-baselines.md`). Concept material never counts, and a gate
  never auto-advances on it.
- **Pre-implementation warning:** before advancing a software system to
  `implementation`, verify per-system coding standards
  (`project/standards/coding-standards.md` and/or
  `systems/<sys>/standards.md`) **and** documented cross-system
  architectural/communication patterns (`contracts.md` artifacts,
  system-map edges, DRs — `../_atlas/domains/software/contracts.md`).
  Missing either → **warn explicitly** and propose writing them first.
- **Scope-check** at every gate: does this advance still serve
  `mission.md`? If not, flag it.

## Evolve / split / retire

- Boundary shifts, splits, and retirements are DR-worthy
  (`Call the Skill tool with "atlas-decision"`); then update INDEX,
  dashboard, system-map, and `repo:` fields inline.
- Retired systems move under `status: retired` (or `_archive/`), links
  preserved, `status: superseded` where applicable.
