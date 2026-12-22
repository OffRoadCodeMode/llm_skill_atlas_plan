# Proposal: standalone plan artifacts ("write for the next reader")

- **Status:** implemented in Atlas 3.0.0 (see `../shared/conventions.md` →
  "Write for the next reader", `../shared/decision-record.md`,
  `../shared/templates/overview/DECISIONS.md`)
- **Origin:** CIA planning, 2026-12-20 — JD asked that the substantive
  reasoning produced in chat (including a full spike report) live in the
  plan itself, for collaborators who never saw the conversation.

## Problem

Rich explanations get stranded in chat. Session logs capture what was
discussed but not always why a result matters; a reader who was not part
of the conversation cannot reconstruct the reasoning, examples or open
points from the artifact alone.

## Proposal

Use a standalone-reader check for decisions, design, research and
results documents: *"Could someone who did not take part in the
conversation understand what we did, why we did it, what we learned and
what remains undecided?"* Documents should include uncertainty, examples
and inline diagrams where they clarify behaviour; raw evidence stays in
the spike's code location. The session log acts as a safety net and a
handoff-reconciliation source (significant exchanges logged as they
happen — changes of direction, loose ends, links to owning artifacts; at
handoff, check the log for outcomes missing from the plan). Chat
summaries link the canonical documents rather than hosting the
reasoning. Use roles rather than personal names for pilot contributors.

### Related hygiene opportunities (observed 2026-12-20)
- Reconcile `shared/decision-record.md` "no project-wide DRs" guidance
  with the three DR homes in use (project / system / workstream).
- Clarify the DECISIONS roll-up index vs DR document roles.
- Validator: exact link + owner vs number-only references; distinguish
  proposed / active / superseded statuses.

## Open design questions
- How lightweight should the check be — proportionality for small changes
  vs a full spike report?
- Manual checklist at handoff vs automated lint (e.g. missing-results,
  missing-link or no-limitations heuristics)?
