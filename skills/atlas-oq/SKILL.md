---
name: atlas-oq
description: >
  Log, triage, or resolve open questions (OQ-NNN) in an Atlas
  project. Handles the blocks: tag, inline overview/open-questions.md sync,
  and stale-OQ triage against recent DRs. Use whenever an unresolved
  question appears or gets answered.
version: 3.0.0
---

# atlas-oq — Open questions

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol.

Register: owner's `open-questions.md` (system/workstream) or
`project/overview/open-questions.md` for cross-cutting + index. Template:
`../_atlas/templates/open-questions.md`. Rules:
`../_atlas/conventions.md` → "Open Questions".

## Log

- `OQ-NNN`, numbered per register. Fields: question, `blocks:` (what it
  gates — REQ, phase, FEAT), raised date, owner register.
- **Inline sync (same action):** if blocking or significant, add the link
  line to `overview/open-questions.md` index at once.
- If the question needs *another person* → suggest `/atlas-questionnaire`.
  If it needs an experiment → it's a spike or research goal, not an OQ:
  `Call the Skill tool with "atlas-research"`.

## Resolve

- Tick resolved with the answer + a link to what answered it (DR, research
  doc, questionnaire). Remove from the overview index (or move to Resolved)
  in the same action.
- An OQ answered by a decision → ensure the DR exists via
  `Call the Skill tool with "atlas-decision"`; link both ways.
- Resolving a `blocks:` OQ → re-check the blocked gate/spec immediately.

## Triage (stale-OQ sweep)

On demand or when audit flags drift: compare each open OQ against recent
DRs and research docs. Anything already answered → propose closing (with
the evidence link); anything superseded → close with reason; anything
blocking but unaddressed → surface it as the next action.

## Rules

- Never silently close an OQ — the resolution names its evidence.
- `blocks:` is honest: only tag what the question truly gates.
