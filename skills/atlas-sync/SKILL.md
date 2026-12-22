---
name: atlas-sync
description: >
  Reconcile implemented reality back into the Atlas plan —
  reads Delivery: lines, release summaries, and git history; updates
  MVP.md progress and estimate headroom, DASHBOARD.md, system INDEX.md;
  proposes met phase advances; flags DR/contract/OQ divergence for human
  approval; compacts CURRENT_STATE.md. Use after a sprint, release, or
  merge that implemented planned features.
version: 3.0.0
---

# atlas-sync — Reality → plan reconciliation

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol.

Hard dependency: a dev tracker / code reality to reconcile against
(`Delivery:` lines in `FEAT-NNN` specs, release summaries, git history).
In PackHound this runs after sprint/promotion — see
`../_atlas/hosts/packhound.md`.

## What to read

- `FEAT-NNN-<slug>.md` specs — `Delivery:` line (`planned | in-progress |
  in-review | shipped:<release> | blocked`), `release:`, `repo:`,
  `depends_on:`.
- Release summaries / changelog / merged-PR history in the code repos —
  what actually shipped vs. what the plan claims.
- `project/MVP.md`, `DASHBOARD.md`, system `INDEX.md` frontmatter,
  `sessions/CURRENT_STATE.md`.

## Reconcile (inline, same action)

1. **MVP.md** — update feature-table progress and **Estimate Headroom**
   (`Original | Projected | Headroom | Notes`) from Delivery reality.
   Negative headroom → flag for re-slicing (suggest `/atlas-mvp`).
2. **DASHBOARD.md** — refresh system rows, gate cells, milestone lines.
3. **INDEX.md** — sync `status:`/`phase:` frontmatter where reality moved.
4. **Phase advances** — where shipped evidence meets a gate, *propose* the
   advance (`Call the Skill tool with "atlas-system"`); never auto-advance.
5. **CURRENT_STATE.md** — compact to ≤60 lines, snapshot only.
6. Roll-ups: `overview/*` mirrors stay in sync inline.

Apply the accuracy rules while reconciling — code is the truth for current
behaviour; separate *today* from *intent* (`../_atlas/conventions.md` →
"Accuracy rules").

## Divergence — escalate, never silently rewrite

- **DR / contract / scope drift** (shipped code contradicts a DR or
  contract; scope crept beyond MVP): flag it, write the options, escalate
  for human approval (in PackHound: via the G0 process). The fix is a new
  DR or `supersedes:` via `Call the Skill tool with "atlas-decision"` —
  atlas-sync never edits DR content itself.
- **Shipping is not design approval.** Delivered code never retroactively
  approves a `design/<version>/` baseline (`../_atlas/design-baselines.md`);
  report divergence between the agreed baseline and what shipped as a gap
  for the design owner.
- OQs resolved by shipped reality → `Call the Skill tool with "atlas-oq"`.
- Contracts that diverged → follow the breaking-change rule in
  `../_atlas/domains/software/contracts.md` §4.

## Atlas friction log

If the sync itself exposed framework friction (a field nobody maintains, a
format that fights the tracker), log it via the host adapter — e.g.
`sessions/atlas-feedback.md` (PackHound: read-only vendored skills, gated
upstream loop; `../_atlas/hosts/packhound.md`).
