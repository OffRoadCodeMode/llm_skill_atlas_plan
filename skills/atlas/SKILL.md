---
name: atlas
description: Router for the Atlas planning framework. Use when the user asks
  where to start, which Atlas skill fits a task, or wants an overview of the
  planning flow. Atlas turns a folder into a mission-anchored planning wiki
  (systems, phases, DRs, MVP, session continuity). Not for one-off drafts.
version: 3.0.0
triggers: [user]
disable-model-invocation: true
---

# Atlas — Router

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol.

Atlas is a composable planning framework: **16 small skills** backed by one
shared core (`../_atlas/` — conventions, hosts, domain packs, templates).
This skill routes; it does not do the work itself.

**Systems** are things you build (phases, design, artifacts). **Workstreams**
are processes you complete (tasks, research, decisions — no gates). Everything
traces to `project/mission.md`. Shared rules: `../_atlas/conventions.md`.

## The main flow

```
atlas-new → atlas-challenge → atlas-mvp → atlas-system → atlas-design
        → atlas-handoff → (build in dev tracker) → atlas-sync
```

- **`/atlas-new`** — onboard a project (greenfield *or* brownfield).
- **`/atlas-challenge`** — opt-in Devil's Advocate before locking the MVP or an
  expensive gate.
- **`/atlas-mvp`** — shape or re-baseline `project/MVP.md` (Sharp Frontier,
  Fog of War, feature table, Estimate Headroom).
- **`atlas-system`** — create/advance systems & sub-systems (model-invoked).
- **`atlas-design`** — architecture, contracts, `FEAT-NNN` specs, spikes.
- **`/atlas-handoff`** — pointer-only handoff doc, or the PackHound pre-G0
  readiness check.
- **`atlas-sync`** — reconcile shipped reality back into the plan.

Around the flow: `/atlas-resume` (session start/close),
`atlas-decision` + `atlas-oq` + `atlas-research` + `atlas-workstream` +
`atlas-issues` (capture primitives), `/atlas-questionnaire` (async
stakeholder input), `/atlas-audit` (read-only integrity check).

## On-ramps

| Situation | Route |
|---|---|
| Brand-new idea | `/atlas-new` → `/atlas-challenge` → `/atlas-mvp` |
| Brownfield / code exists | `/atlas-new` (brownfield branch → `baseline.md` first) |
| Foggy idea, can't name systems | `/atlas-new` then `/atlas-mvp` — park unknowns in Fog of War (`Not yet specified`) |
| Existing Atlas project | `/atlas-resume`; it checks the plan stamps first, then the project files drive the next step |
| Plan stamps ≠ installed `VERSION` | `/atlas-resume` shows the proposed source→target map and asks once via `../_atlas/changelog.md` → Upgrade protocol — before any other work; no upgrade offer on newer/missing/ambiguous stamps (resolve the source first, stop on newer) |
| PackHound board run | Roles invoke skills directly (bundled, triggers stripped) — see `../_atlas/hosts/packhound.md` |
| Just one verb (decide, research, question, issue) | Standalone: `atlas-decision`, `atlas-research`, `atlas-oq`, `atlas-workstream`, `atlas-issues` |

## Router rules

- **Read a skill's `SKILL.md` before summarizing it or recommending skipping
  it** — never describe a skill from its name alone.
- **Version mismatch routes to `/atlas-resume`, not to work — and asks
  once.** When both `atlas:` stamps are well-formed but older than
  `../_atlas/VERSION`, `/atlas-resume` shows the proposed source→target map
  and asks once per `../_atlas/changelog.md` → Upgrade protocol; the router
  does not ask separately. On decline or silence the plan stays untouched.
  Newer, missing, or ambiguous stamps get no upgrade offer — resolve the
  source with the user first; never downgrade a newer stamp.
- To hand control to a model-invoked skill, write: `Call the Skill tool with
  "<skill>"`. For user-invoked skills, *suggest the user run `/<skill>`*
  (autonomous hosts like PackHound invoke directly).
- Load `../_atlas/` files on demand, never all upfront.

## Host environments

| Host | Read |
|------|------|
| Claude Code | `../_atlas/hosts/claude-code.md` |
| Cursor | `../_atlas/hosts/cursor.md` |
| Codex CLI | `../_atlas/hosts/codex-cli.md` |
| Gemini CLI | `../_atlas/hosts/gemini-cli.md` |
| OpenClaw | `../_atlas/hosts/openclaw.md` |
| Hermes | `../_atlas/hosts/hermes.md` |
| Devin CLI / Windsurf | `../_atlas/hosts/devin.md` |
| PackHound (Multica/Devin ACP) | `../_atlas/hosts/packhound.md` |
| Anything else | `../_atlas/hosts/generic.md` |

## Core principles (invariants for every skill)

1. Everything traces to `mission.md` (`mission_link`).
2. Systems & workstreams **emerge** — recommend, user confirms.
3. Gates need named-artifact evidence; propose advances proactively.
4. Roll-ups are updated **in the same action** as the source.
5. Audit verifies, never repairs. DRs are never silently rewritten.
6. `CURRENT_STATE.md` ≤60 lines — snapshot, not changelog.
7. Coding tasks live in the dev tracker, never in Atlas `TASKS.md`.
