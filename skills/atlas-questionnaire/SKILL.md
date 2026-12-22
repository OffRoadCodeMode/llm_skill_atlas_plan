---
name: atlas-questionnaire
description: Turns blocking open questions (OQ-NNN) that need another
  person's input into an async Markdown questionnaire. Use when the plan is
  blocked on a stakeholder, partner, client, or domain expert who is not in
  the room.
version: 3.0.0
triggers: [user]
disable-model-invocation: true
---

# atlas-questionnaire — Async stakeholder discovery

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol.

Soft dependency: one or more `OQ-NNN` items in
`project/overview/open-questions.md` (or an owner's `open-questions.md`)
tagged `blocks:` and requiring *someone else's* input.
Template: `../_atlas/templates/questionnaire.md`.

## Build the questionnaire

1. Collect the blocking OQs meant for the same respondent (or role). One
   questionnaire per audience — never mix a client and a domain expert.
2. Write `Context` (3–5 lines: what the project is, what's already decided,
   why answers are needed now) and `How to answer` (inline `_Answer:_`
   stubs, "don't know" is valid, return channel/date).
3. Group questions into **themes**; number continuously; **one idea per
   question**. Each carries `_Why this matters:_` — the decision it unblocks
   or the OQ it answers — so the respondent can prioritize.
4. Word questions neutrally (no embedded recommendations here — this is
   discovery, not the interview rounds of `../_atlas/interview.md`).
5. Save to `project/research/questionnaire-<slug>.md` (or the owning
   workstream's `research/`) and link it from each source OQ's row.

## When answers return

- Feed each answer back: resolve the OQ (`Call the Skill tool with
  "atlas-oq"`), or capture the settled choice as a DR
  (`Call the Skill tool with "atlas-decision"`).
- Answers that open new unknowns → new OQs; contradictions → mark the OQ
  `contested: true`, never silently pick one.

## Rules

- Keep it under ~15 questions; past that, split by theme/priority.
- Every question traces to a named OQ or decision — no curiosity questions.
