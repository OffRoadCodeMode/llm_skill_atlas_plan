# AGENTS.md — <Project> plan repo

> Governed by Atlas — atlas: 3.0.0

Atlas project '<name>'. Phase: <phase>. Key focus: <one line>.
Active systems: <list>. Active workstreams: <list>.

## Start here
- Status & scoreboard → [project/DASHBOARD.md](project/DASHBOARD.md)
- Snapshot (≤60 lines) → [sessions/CURRENT_STATE.md](sessions/CURRENT_STATE.md)
- Mission anchor → [project/mission.md](project/mission.md)
- MVP & release slice → [project/MVP.md](project/MVP.md)
- Open questions → [project/overview/open-questions.md](project/overview/open-questions.md)

## House rules
- Before plan writes compare both Atlas stamps (`AGENTS.md`, `project/DASHBOARD.md`) with the installed `../_atlas/VERSION`; on mismatch stop and use /atlas-resume (ask before applying).
- Everything traces to `mission.md` (`mission_link`); gates need named-artifact evidence.
- Roll-ups (`overview/*`, `DASHBOARD.md`, `INDEX.md`) update **in the same action** as the source.
- DRs: `DR-NNN-<slug>.md`, `status: proposed|accepted|superseded` + `commitment: directional|committed`, then update `overview/DECISIONS.md` inline.
- Design: exploration lives in `<sys>/design/concept/`; only an explicitly approved `design/<version>/` baseline is agreed design — see `design/INDEX.md` → `selected:`.
- Write for the next reader: rationale and uncertainty live in the owning artifact, not chat.
- Atlas `TASKS.md` = pre-build planning only; coding tasks live in the dev tracker, never duplicated.
- `CURRENT_STATE.md` ≤60 lines; detail goes in `sessions/week-XX/YYYY-MM-DD.md`.
- Commit prefixes: `docs:` `dr:` `system:` `workstream:` `mvp:` `atlas:`.

## People
<who works on this project + agents>
