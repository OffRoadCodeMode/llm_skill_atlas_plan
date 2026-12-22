---
title: MVP — <Project>
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: design
status: fresh
mission_link: The smallest release that serves mission.md
---

# MVP — <Project>

## The cut
[One paragraph: what the MVP is and is not — the smallest thing that proves
the mission's value proposition.]

## Exit criteria
- [ ] [Checkable condition that declares the MVP done]

## Feature table
| Feature | Slice | Spec | Notes |
|---------|-------|------|-------|
| <feature> | MVP \| MVP-light \| Later \| Out | [FEAT-NNN](systems/<sys>/features/FEAT-NNN-<slug>.md) | |

## Estimate Headroom
| Feature | Original Est | Projected | Headroom | Notes |
|---------|--------------|-----------|----------|-------|
| | | | | |

<!-- Updated by atlas-sync from Delivery: lines / release summaries.
Headroom = Original - Projected; negative means the estimate is slipping. -->

## Sharp Frontier
[What is decided and locked: the settled shape of the MVP. Each line should
trace to a DR or spec.]

## Fog of War
[What is genuinely `Not yet specified` — named unknowns, not silent gaps.
Each line is an OQ or RG candidate.]

- <unknown> — `Not yet specified`

## Out of scope
See [overview/out-of-scope.md](overview/out-of-scope.md) for the rejected-
concepts register. Concepts ruled out of the MVP live there, not in prose here.

## Candidate systems
[System folders this slice promotes into existence, with target phase.]

## Release ↔ design baseline map
[Project-defined release IDs (MVP, V1, …) are distinct design baselines
unless mapped here. Slices above are scope markers, not design approval —
link each agreed `design/<version>/` baseline to its release as approvals
happen (`../_atlas/design-baselines.md`).]

| Release | Design baseline | Status |
|---------|-----------------|--------|
| MVP | [systems/<sys>/design/MVP/](systems/<sys>/design/MVP/INDEX.md) or — | not yet agreed |
