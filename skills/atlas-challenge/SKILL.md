---
name: atlas-challenge
description: Opt-in Devil's Advocate red-team for a plan, MVP cut, DR, or
  system gate. Produces Case against / Case for / Verdict with numbered
  rebuttal questions; routes surviving unknowns to atlas-oq, threats to
  risks.md, rejected ideas to out-of-scope.md. Use before locking an MVP,
  before expensive gates, or when the user says "challenge this".
version: 3.0.0
triggers: [user]
disable-model-invocation: true
---

# atlas-challenge — Devil's Advocate (opt-in)

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol.

Soft dependency: something to challenge (mission, MVP.md, DR, gate proposal).
Offered after `/atlas-new`, before MVP lock, or before expensive gates
(`architecture` → `implementation`). Never run uninvited — it costs the
user's attention.

## Method

Read the target plus its traced context (mission_link chains, linked DRs,
OQs). Then argue **against** it seriously — not generic risk-listing but the
strongest specific attack the evidence supports.

Output format:

```
## Case against
1. <strongest argument, with the evidence behind it>
2. ...

## Case for
1. <the strongest honest defense>
2. ...

## Verdict
<holds | holds with conditions | should change — and what would change it>

## Rebuttal questions
Q1 — <question the verdict hinges on>
→ Recommended: <your answer + one-line reason>
Q2 — …
```

- Numbered rebuttal questions work like interview rounds
  (`../_atlas/interview.md`): worded so "yes" accepts the recommendation.
- Attack assumptions, sequencing, estimates, and unstated constraints —
  not style.

## Routing the fallout (all inline, same action)

- **Surviving unknowns** → `Call the Skill tool with "atlas-oq"` — log as
  `OQ-NNN` (with `blocks:` if they gate a phase).
- **Real threats identified** → `risks.md` (owner's file + overview index
  per `../_atlas/conventions.md`).
- **Ideas the challenge kills** → `project/overview/out-of-scope.md` entry
  (date, why, revisit trigger).
- **Decisions overturned or hardened** → `Call the Skill tool with
  "atlas-decision"` (new DR or `supersedes:`).
- If the challenge flips the MVP cut → suggest `/atlas-mvp` to re-baseline.

## Rules

- Steelman both sides; the verdict must follow the evidence, not the
  user's preference.
- A challenge that produces no routing output (no OQs, risks, or changes)
  is a clean pass — say so; don't manufacture findings.
