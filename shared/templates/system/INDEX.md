---
title: <System Name>
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: system
system_type: <domain-pack-defined>   # e.g. software: api-service, library | general: physical-assembly
parent: none                          # or <parent-system-name> for a sub-system
status: active                        # active | pending | not-started | retired
phase: <current phase>                # domain-pack-defined; see ../_atlas/domains/<domain>/phases.md
---

# System: <Name>

> A system's **single entry file**: identity + contents. Metadata lives in the
> frontmatter and the authored sections below; the **Contents** section at the
> end is maintained inline (add links as artifacts are added) and verified by
> `audit`. When frontmatter changes, update the dashboard Systems row in the
> same action.

[One-line description of the system.]

## Origin / informed by
[Optional: completed workstream(s) that fed this system, with links. Remove if none.]

## Purpose
[1–3 sentences on what this system does.]

## Boundaries
[What this system owns vs what it delegates to other systems or sub-systems.
Don't delegate a decision this system is built around (e.g. "choosing the
tool") to a separate workstream — that's this system's research goal.]

## Sub-systems
[If this system has child systems, list them here with a one-line description.
Remove this section if no sub-systems exist.]

| Sub-system | Purpose | Phase |
|------------|---------|-------|
| [name] | [one-liner] | [current phase] |

## Research goals
The decisions this system's research exists to make (see
`../_atlas/research.md` → "Research goals"). The research gate is met
when every goal is `answered` (by a DR) or `dropped` (with a reason). When the
last one closes, propose advancing the phase.

| ID | We are researching to decide… | Status | Answered by |
|----|--------------------------------|--------|-------------|
| RG-001 | [decision question] | open | — |

## Design
[The **selected** agreed baseline — name the version and link it, e.g.
[MVP](design/MVP/INDEX.md) — or write **No agreed design yet.** Mirrors
`design/INDEX.md` → `selected:`; see `../_atlas/design-baselines.md`.
Exploratory material lives in `design/concept/` and is context, never
approval. Remove this section until the system has design work.]

## Design discussions
[Dated accounts of thinking: `design/concept/discussions/YYYY-MM-DD-topic.md`.
Mark each link `verbatim` or `synthesis` and note its outcome. Remove this
section if none.]

| Discussion | Kind | Outcome |
|------------|------|---------|
| [YYYY-MM-DD — topic](design/concept/discussions/YYYY-MM-DD-topic.md) | verbatim \| synthesis | [what it led to] |

## Relationships
How this system connects to others. Edges are recorded here and in the relevant
system map in the same action — `project/overview/system-map.md` for a top-level
system, or the parent's `system-map.md` for a sub-system; `audit` verifies the
two agree. One row per related system. Type is defined by the active domain
pack; Direction is `->` (one-way) or `<->` (mutual).
Link a contract artifact when one exists.

| Related system | Type | Direction | Contract / notes |
|-----------------|------|-----------|------------------|
| [system] | [pack-defined] | -> or <-> | [contract link or note] |

## External Links
[Code repo, supplier links, reference materials — or "none yet". Adapts to domain.]

## Contents
> Maintained inline (add links as artifacts are added); verified by `audit`.
> Links to this system's artifacts, subfolders, and any children.

- [Open questions](open-questions.md)
- [Research](research/)
- [Design](design/INDEX.md) — [decisions](design/decisions/) (DRs, canonical), [concept](design/concept/) (exploration: docs, diagrams, contracts, discussions), baselines `design/<version>/` when approved
- [Tasks](TASKS.md)
- [Risks](risks.md)
- [Costs](costs.md)
- [System map](system-map.md) — if this system has sub-systems
- [Sub-systems](systems/) — if this system has sub-systems
- [Workstreams](workstreams/) — if this system has nested workstreams
