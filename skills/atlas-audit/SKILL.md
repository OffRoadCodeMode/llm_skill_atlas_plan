---
name: atlas-audit
description: >
  Read-only integrity, drift, gate, and conflict check for an
  Atlas project. Runs `../_atlas/scripts/atlas-check.py` (Tier 1 mechanical), then
  semantic checks (Tier 2) and DR conflict detection (Tier 3). Reports
  version-stamp mismatches and suggests /atlas-resume — never migrates.
  Never mutates project content. Use for periodic health checks, scheduled
  audits, or before relying on the plan.
version: 3.0.0
triggers: [user]
disable-model-invocation: true
---

# atlas-audit — Verify, never repair

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol.

Audit verifies that Atlas's inline discipline held; it reports, proposes,
and escalates — it **never rewrites project content** (its only writes are
its own records: `sessions/conflicts/CONFLICT-NNN.md`, audit logs).

## Tier 1 — mechanical (run first)

Run the bundled validator:

```
python3 ../_atlas/scripts/atlas-check.py <plan-root> [--code-repo <owner/repo>=<path> | --code-root <dir>]
# bundled installs: references/_atlas/scripts/atlas-check.py (rewritten automatically)
```

When code repos are checked out locally, pass `--code-repo` (repeatable) or
`--code-root` so it also verifies that code pointers in active specs resolve.

It checks merge-conflict markers (HALT, exit 2), broken relative links,
`CURRENT_STATE.md` >60 lines, `atlas:` stamp, INDEX/dashboard coverage,
DR frontmatter + `DECISIONS.md` coverage, duplicate `FEAT-NNN` IDs /
FEAT-rows-in-TASKS.md, and the pre-implementation standards warning.
Full checks: `../_atlas/audit.md` and the script's `--help`.

## Tier 2 — semantic (agent)

- `CURRENT_STATE.md` >60 lines → compaction needed (propose, don't rewrite).
- **Stale OQs** — open questions answered by a newer DR/research doc;
  propose closing via `Call the Skill tool with "atlas-oq"`.
- **Un-promoted directional DRs** — `commitment: directional` DRs whose
  owning system now exists → propose promotion via `atlas-system`.
- **Stale issue-log entries** — `open` rows in `overview/issue-log.md`
  older than a sprint, or `planned (FEAT-NNN)` links pointing at missing
  specs → propose triage via `Call the Skill tool with "atlas-issues"`.
- **Standards/patterns readiness** — software systems at `design`+ without
  `project/standards/coding-standards.md` or `systems/<sys>/standards.md`,
  or edges with no contract/DR → warn.
- **Placement** — `project/research/` docs that belong to a system/
  workstream; workstreams that are proto-systems; MVP Fog-of-War items that
  are now decidable.
- **Design honesty** (`../_atlas/design-baselines.md`) — `design/` exists
  without `design/INDEX.md`; `selected:` pointing at a nonexistent baseline;
  flat files under `design/` that belong in `concept/`; baseline indexes
  missing approver/date/scope; **gate or handoff claims resting on concept
  material** (concept ≠ approval — report only, never reclassify).
- **Next-reader gaps** — significant session-log turns that never landed in
  an owning artifact (DR, spec, design doc): report the gap, don't move
  content.
- **Gate honesty** — dashboard Gate cells vs. actual evidence.

## Tier 3 — DR conflict detection

Scan `overview/DECISIONS.md` + all DRs for same-topic disagreements without
`supersedes:` / `contradicts:` markers. Each real conflict →
`sessions/conflicts/CONFLICT-NNN.md` (both sides, dates, evidence, proposed
resolution paths) and a headline in the report. Details:
`../_atlas/audit.md` → "Canonical audit prompt".

## Version stamp check (report only)

Compare the `atlas:` stamps in `AGENTS.md` and `project/DASHBOARD.md` with
`../_atlas/VERSION`. Any mismatch (or a missing/ambiguous stamp) is reported
as a finding with one suggested action: **run `/atlas-resume`**, which offers
and conducts the confirmed upgrade via `../_atlas/changelog.md` → Upgrade
protocol. Audit **never** migrates, restamps, or writes project content on a
mismatch — an old-stamped plan is a finding, not a fix target.

## Reporting

Structured report: HALT/ERROR/WARN/INFO by tier with evidence paths.
Proposed repairs are listed as options for the user — audit is read-only
by design (`../_atlas/conventions.md` → principle 5).
