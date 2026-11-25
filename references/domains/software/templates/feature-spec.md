---
title: Feature — <feature name>
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: design
status: fresh
mission_link: <how this feature serves mission.md>
---

# Feature — <feature name>

> Software pack only. Lives in `<system>/features/`.

## Summary
[One paragraph: what the feature is and the user value.]

## User stories
- As a [user], I want [capability], so that [benefit].
- [As many as it takes to cover the behaviour; one per actor and outcome.]

## Acceptance criteria
- [ ] [Given/When/Then, or a checkable condition]

## Behaviour & edge cases
[Happy path, error paths, edge cases.]

## Out of scope
- [What this feature deliberately does not do, and where that lives instead
  if anywhere. The explicit no-s stop scope creep during the build.]

## Implementation decisions
[The shape agreed before building: the modules or components touched, the
interfaces and contracts between them, the data that changes. No file paths
or line numbers; those go in Context pointers. A decision that is hard to
reverse, surprising, or a real trade-off is a DR; link it here.]

## Testing decisions
- **Test seams:** [Where the feature is tested from: the highest seam that
  exercises it, ideally one. Agreed when the spec is approved.]
- [What is faked at that seam and what is real; what prior-art tests to
  follow; what is not worth a test.]

## Context pointers
- Decisions: [DR-XXX]
- Code: [entry points, modules, functions the builder should read first]
- External: [APIs, docs, prior art]

## Merge Danger (initial)
[low | medium | high, and why: what breaks, for whom, and how hard it is to
undo if this merges wrong. Reviewers re-rate it as the work progresses.]

## Dependencies
- Requirements: [REQ-XXX]
- Decisions: [DR-XXX]
- Other systems: […]

## Tasks
- [ ] TASK-XXX: … (mirror into TASKS.md)

## Links
- Belongs to: [system]
- Realises: [requirement]
