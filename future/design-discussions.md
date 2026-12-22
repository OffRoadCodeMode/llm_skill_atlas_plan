# Design discussions: keep the history of thinking

- **Status:** implemented in Atlas 3.0.0 (see `../shared/design-baselines.md`
  → "Design discussions", `../shared/templates/design-discussion.md`)
- **Origin:** CIA Vault, 2026-12-20. A meeting-to-dashboard walkthrough explored several ways the system might work before the team agreed a design.

## Problem

A conversation can explain why a question matters, compare alternatives and work through an example without settling anything. A session log is hard to browse by system, while putting speculative details in the design or a decision record can make them look approved.

## Proposal

Give systems a dedicated `design/discussions/YYYY-MM-DD-topic.md` artifact. Treat it as a dated account of thinking, not a requirement, agreed design, decision, implementation instruction or evidence that a phase gate has passed.

- Link from the system index under **Design discussions** and from the daily session log. Label discussion history clearly when retrieving it, including for agents.
- Preserve the examples, diagrams, trade-offs, uncertainty and abandoned alternatives that made the discussion useful. Distinguish a synthesis from a verbatim capture. When exact text is requested, keep dates and status in the filename and index rather than editing the text. Check suitability for repository access before publishing.
- Keep the historical account intact when thinking changes. Link later discussions and outcomes via the index. Track significant unanswered questions in the existing OQ register. Record a real choice separately in the appropriate decision record and update the current design. A discussion never promotes itself.

## Open design questions

- How should Atlas distinguish verbatim and summarised discussions in the index and search results?
- Should project-wide or workstream discussions have equivalent homes?
- When should a session log entry be enough instead of a dedicated discussion?
