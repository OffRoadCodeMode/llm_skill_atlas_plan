---
name: atlas-resume
description: Cold-start orientation and session closeout for an Atlas project.
  Reads DASHBOARD.md, CURRENT_STATE.md, mission.md, MVP.md; enforces the
  60-line CURRENT_STATE cap; writes daily logs and weekly compaction. Use at
  session start ("where were we?") or end ("wrap up").
version: 3.0.0
triggers: [user]
disable-model-invocation: true
---

# atlas-resume — Session start & closeout

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol.

Hard dependency: an existing Atlas project (`project/` or `plan/project/`).
If none exists, suggest `/atlas-new` instead.

## Version check & upgrade (runs before anything else)

Before orientation *and* before closeout writes, compare the `atlas:` stamps
in `AGENTS.md` and `project/DASHBOARD.md` against `../_atlas/VERSION`:

- **Both match** → continue below.
- **Missing or conflicting stamps** → resolve the source version with the user
  first, per the Upgrade protocol; never repair silently.
- **Both stamps well-formed but older than installed** → conduct the upgrade
  per `../_atlas/changelog.md` → Upgrade protocol: inventory, show the
  proposed source→target map, ask **once** and get an explicit yes *before
  any edit*, validate, restamp last. On no/silence, report the mismatch and
  stop — no writes to a stale-stamped plan.
- **Newer stamp than installed** → stop and report; never downgrade.

## Session start (resume)

1. Read, in order: `project/DASHBOARD.md` → `sessions/CURRENT_STATE.md` →
   `project/mission.md` → `project/MVP.md` (if present).
2. Skim the latest daily log in `sessions/week-XX/` and open items flagged in
   `overview/open-questions.md`, `overview/TASKS.md`, and
   `overview/issue-log.md` (surface the count of `open` entries if >0).
3. Report a short orientation: mission line, per-system phase + gate state,
   active workstreams, top open questions/risks, and the suggested next
   action. In chat, every artifact mention carries type + owner + phase —
   never a bare ID (`../_atlas/conventions.md`). For each system you touch,
   name its **selected design baseline** (`<sys>/design/INDEX.md` →
   `selected:`) or state *no agreed design yet* — concept and discussion
   material is labelled context, never approval
   (`../_atlas/design-baselines.md`).
4. **Proactive gate check:** if evidence suggests a system's gate is met,
   say so now (`Call the Skill tool with "atlas-system"` to advance).

Full continuity spec: `../_atlas/session-continuity.md`.

## Session closeout

1. **Daily log** — append/write `sessions/week-XX/YYYY-MM-DD.md` from
   `../_atlas/templates/session-log.md`: what happened, decisions made
   (DR links), artifacts touched, next actions.
2. **CURRENT_STATE.md** — rewrite as a *snapshot* (where we are, what's next,
   what's blocked). **Hard cap 60 lines.** If it has grown into a narrative,
   compact: move detail to the daily log, keep the snapshot.
3. **Weekly compaction** — at week boundary, fold the week's daily logs into
   a summary line per day and roll open items forward.
4. **Roll-ups** — verify `overview/*` and `DASHBOARD.md` mirror this
   session's changes (they should already — inline rule; fix now if not).
5. **Reconcile the log against owning artifacts** — the session log is the
   safety net: check that every significant turn logged this session landed
   in its owning artifact (DR, design doc, spec, research doc), and surface
   any reasoning still stranded in chat before handing off
   (`../_atlas/conventions.md` → "Write for the next reader").
6. End with a gate check for every system touched this session.

## Rules

- `CURRENT_STATE.md` is never a changelog: no "today we did X" prose beyond
  a next-action line. Detail lives in daily logs.
- Never leave `DASHBOARD.md` Gate cells stale after this session's changes.
