---
title: FEAT-NNN — <feature name>
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: design
status: fresh
release: MVP | MVP-light | Later
repo: <owner>/<repo>            # code repo that will implement this feature
depends_on: [FEAT-NNN]          # optional: feature specs that must land first
mission_link: <how this feature serves mission.md>
---

# FEAT-NNN — <feature name>

> Software pack only. Lives in `<system>/features/`. Canonical filename:
> `FEAT-NNN-<slug>.md`.

Delivery: planned

<!-- The `Delivery:` line above is the single mechanical write-back the
dev tracker / atlas-sync updates (planned | in-progress | in-review |
shipped:<release> | blocked). Humans/agents do not hand-maintain it. -->

## Summary
[One paragraph: what the feature is and the user value.]

## User stories
- As a [user], I want [capability], so that [benefit].

## Acceptance criteria
- [ ] [Given/When/Then, or a checkable condition]

## Behaviour & edge cases
[Happy path, error paths, edge cases.]

## Out of scope
- [What this feature deliberately does not do, and where that lives instead.]

## Implementation decisions
[Modules/components touched, interfaces and contracts between them, data that
changes. Link the contract artifact for cross-system edges. A decision that is
hard to reverse or a real trade-off is a DR; link it here.]

## Testing decisions
- **Test seams:** [highest seam that exercises the feature, ideally one.]
- [What is faked vs. real; prior-art tests to follow; what is not worth a test.]

## Context pointers
- Decisions: [DR-XXX]
- Contracts: [contract name/link, if cross-system]
- Code: [entry points, modules, functions the builder should read first]
- External: [APIs, docs, prior art]

## Merge Danger (initial)
[low | medium | high, and why.]

## Dependencies
- Requirements: [REQ-XXX]
- Decisions: [DR-XXX]
- Other systems: […]

## Links
- Belongs to: [system]
- Realises: [requirement]

<!-- Implementation tasks belong in the downstream dev tracker
(PackHound/Multica, Linear, Jira) — NEVER mirror them into Atlas TASKS.md.
This spec + its Delivery: line is the whole Atlas-side record. -->
