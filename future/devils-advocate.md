# Proposal: devil's advocate (idea challenge)

- **Status:** implemented in Atlas 2.0.0 (see `skills/atlas-challenge/`)
- **Origin:** CIA onboarding, 2026-12-03. The user asked the agent to play
  devil's advocate on whether the idea was worth building, right after the
  mission was confirmed. It proved useful: it changed how the mission described
  scope, security and the tech stack, raised new open questions, and produced a
  narrow "wedge" hypothesis for the MVP. Atlas had no agent or step for it;
  the nearest pieces (`interview`, `scope-check`) both assume the mission and
  design are sound.

## Problem

Atlas sharpens shared understanding (`interview`) and checks that work traces
to the mission (`scope-check`), but nothing ever challenges **whether the
mission, or a system's design, is a good idea**. Plans can pass every gate
with evidence and still be built on an unexamined premise.

## Proposal

A new, **opt-in** agent (working name `devils-advocate`; maybe "challenge") that
makes the strongest honest case *against* the current plan, then a fair case
for it, then a verdict, and hands the user numbered rebuttal questions.

### When it is offered (never forced)

1. **After onboarding** — once the mission is confirmed, offer: "Want me to
   play devil's advocate on the idea before we build on it?"
2. **At selected system gates**, e.g. before advancing into `architecture` /
   `design`, and before `build` (the expensive, hard-to-reverse moves).
3. **Possibly** before a high-bar DR (all three DR-bar criteria met) or an
   MVP / scope cut.

### Shape of a run (as done on CIA)

- **Case against** — numbered points, strongest first; no straw men.
- **Case for** — the honest strengths.
- **Verdict** — the agent's own view, labelled as not yet agreed; often a
  narrowed hypothesis to test next.
- **Questions** — interview format (numbered, recommended answers).
- Facts about competitors / platforms are looked up, or explicitly flagged
  **unverified** (`confidence: low`).

### Where the output goes

- A research doc in the owner's `research/` (`conception/research/` for the
  project-level run), frontmatter `type: research`, `contested: true` until
  the user has responded.
- The user's rebuttals logged in the same doc, point by point.
- Points that survive become **risks** (`R-XXX`) or **open questions**
  (`OQ-XXX`); points that change the plan update the mission / DRs in the same
  action; session log entry as usual.

## Open design questions

- Name: `devils-advocate`, `challenge`, `pre-mortem`, `red-team`?
- Separate skill vs an Atlas agent under `references/agents/`? (The user
  described it as "the devil's advocate skill"; an agent inside Atlas keeps
  it close to gates and the interview format.)
- Exactly which gates per domain pack (software vs general) offer it, and is
  the offer recorded in `phases.md` or in the agent spec?
- Does an unanswered challenge **block** a gate, or is it purely advisory?
  (Leaning advisory, consistent with "gates need evidence", not opinions.)
- How to avoid fatigue: offer once per gate, remember a "no" for that system?
- Should verified competitor facts route into a dedicated competitor-review
  research doc rather than the challenge doc?
- Version impact: new optional agent + onboarding/gate offers is likely a
  minor bump.
