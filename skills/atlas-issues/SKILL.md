---
name: atlas-issues
description: >
  Log or triage out-of-scope issues (ISSUE-NNN) in an Atlas
  project's append-only issue log — bugs, codebase gaps, doc drift, flaky
  tests, and tech debt found during implementation or verification. Log
  entries live in project/overview/issue-log.md; triage updates only the
  Status field. Use whenever a problem is discovered that is real but
  outside the current task's scope.
version: 3.0.0
---

# atlas-issues — Out-of-scope issue log

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol.

Artifact: `project/overview/issue-log.md` (template
`../_atlas/templates/overview/issue-log.md`) — an append-only table of
problems discovered while doing other work. It exists so real issues are
captured without silently expanding a task's scope.

## Log

- Append the next `ISSUE-NNN` row. Fields: **Date**, **Found in** (card /
  PR / session), **System / Where** (system + module or code pointer),
  **Problem** (verified against the code, not assumed), **Impact**,
  `Status: open`.
- Verify the claim against the code before logging — see
  `../_atlas/conventions.md` → "Accuracy rules". If it isn't real, don't
  log it; if it isn't out-of-scope, fix it in the task.
- Never rewrite or delete prior entries — the log is permanent history.

## Review / Triage

- List `open` entries grouped by system and impact; recommend a
  disposition per entry with a one-line rationale.
- Update **only the `Status:` field**: `planned (FEAT-NNN)` |
  `deferred (<reason>)` | `wont-fix (<reason>)` | `resolved (<sha>)`.
- Accepted fixes route through the normal feature-spec / G0 flow:
  `Call the Skill tool with "atlas-design"` for the spec. The issue-log
  entry stays recorded permanently — it is history, not a task tracker.

## Rules

- Never silently fix out-of-scope problems during a task — log them and
  finish the task you were given.
- Never delete an entry, even when `wont-fix` — the record explains why.
- A `Status:` change is the only edit an existing row ever gets.
