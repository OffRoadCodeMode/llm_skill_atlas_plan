---
name: atlas-handoff
description: Bridge the Atlas plan to a dev tracker or team. Standalone mode
  writes a dated pointer-only handoff doc in project/handoffs/. Host-
  integrated mode (PackHound) runs the pre-G0 sprint readiness check on
  FEAT-NNN specs. Use when planning is ready to become build work.
version: 2.1.0
triggers: [user]
disable-model-invocation: true
---

# atlas-handoff — Atlas → Dev bridge

Soft dependency: `FEAT-NNN-<slug>.md` specs and/or a stabilized `MVP.md`.
Two modes — pick by host (`../_atlas/hosts/<host>.md`).

## Mode A — Standalone (any host)

Write `project/handoffs/YYYY-MM-DD-<slug>.md` from
`../_atlas/templates/handoff.md`. **Pointer-only**: links to `INDEX.md`s,
`MVP.md`, active DRs, feature specs, standards, contracts, glossary — never
copied content, so the plan stays the source of truth. Add a `Notes` line
for sequencing (`depends_on:` chains) and hazards.

Before writing, run the readiness check (below) and report failures —
write the handoff anyway if the user wants a partial handoff, noting gaps.

## Mode B — Host-integrated (PackHound: pre-G0 readiness check)

Runs before sprint cards are cut (see
`../_atlas/hosts/packhound.md`). For each candidate `FEAT-NNN` spec verify:

1. **Sized** — small enough for one card/run (not an epic in disguise).
2. **Checkable ACs** — every acceptance criterion is testable as written.
3. **Context pointers** — Decisions, Contracts, Code entry points present.
   When code repos are checked out locally, verify the pointers resolve:
   `python3 ../_atlas/scripts/atlas-check.py <plan-root>
   --code-repo <owner/repo>=<path>` (or `--code-root <dir>`).
4. **`repo:` set** and **`depends_on:`** names any cross-repo predecessor
   (`FEAT-A` API in repo 1 → `FEAT-B` consumer in repo 2 — see
   `../_atlas/domains/software/contracts.md` §3).
5. **No blocking OQs** — resolve `blocks:` OQs first
   (`Call the Skill tool with "atlas-oq"`).
6. **No duplicate `FEAT-NNN` IDs** across the plan.
7. **Standards & patterns gate** — per-system coding standards exist
   (`project/standards/coding-standards.md` and/or
   `systems/<sys>/standards.md`) **and** cross-system architectural/
   communication patterns are documented (contracts, system-map edges, DRs).
   Missing either → warn prominently; the sprint is not ready.

Output: per-spec verdicts (`ready` / `not ready: <reasons>`), a blocking
summary, and the recommended next action (fix specs → `atlas-design`, or
proceed to G0).

## Rules

- Handoff docs are dated snapshots — never edit an old one; write a new one.
- The handoff never copies spec content; if a spec is unclear, fix the spec
  (`Call the Skill tool with "atlas-design"`).
