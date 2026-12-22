---
name: atlas-research
description: Plan and execute goal-driven research (RG-NNN) in an Atlas
  project at project, workstream, or system level. Prefers primary sources,
  keeps cost-research discipline, delegates parallel source work via the
  host adapter. Use when a decision needs evidence the plan doesn't have.
version: 3.0.0
---

# atlas-research — Goal-driven research

**Existing plan:** First compare both plan stamps (`AGENTS.md`, `project/DASHBOARD.md`) with `../_atlas/VERSION`. On any mismatch or uncertainty, pause writes and follow `../_atlas/changelog.md` → Upgrade protocol.

Full spec: `../_atlas/research.md`. Template:
`../_atlas/domains/<domain>/templates/research-doc.md` (software or general).

## Research goals (RG-NNN)

Every research stream has a goal — **the decision it lets us make**
("we are researching to decide …"). Register `RG-NNN` in the owning
system/workstream `INDEX.md` → Research goals (or `project/research/` INDEX
convention for pre-system work). A DR answers it; the last answered goal
triggers the gate-advance question.

## Placement — the owner of the goal is the home

- `project/research/` — pre-system / whole-project exploration. Expect docs
  to migrate into a system as it emerges (empty here later = healthy).
- `<ws>/research/` — research belonging to a process.
- `<sys>/research/` — research for that system's design/tech choices.
  Findings that feed design exploration belong to `design/concept/` as
  context — research is evidence, never design approval
  (`../_atlas/design-baselines.md`).

## Method

1. Define the RG: the decision, the evidence bar, the deadline if any.
2. **Primary sources first** — vendor docs, code, papers, measured spikes;
   secondary synthesis is flagged `confidence: low|medium`.
3. **Cost research discipline** — real prices, dates, links, and currency;
   record into `costs.md` registers when it's a cost finding.
4. **Delegate** — parallel independent source streams go to sub-agents per
   your host file (`../_atlas/hosts/<host>.md` → Delegation); keep the main
   context clean.
5. Write the research doc with frontmatter (`type: research`, `confidence`,
   `sources`, `mission_link`), ≥2 links out, and a Sources section. Write for
   the next reader: someone outside this conversation should be able to
   reconstruct what was learned and what stays undecided
   (`../_atlas/conventions.md` → "Write for the next reader").

## Finish

- Findings that settle a choice → `Call the Skill tool with
  "atlas-decision"` immediately, and mark the RG answered in the INDEX.
- New questions → `Call the Skill tool with "atlas-oq"`.
- Research that needs hands-on measurement → it's a spike:
  `Call the Skill tool with "atlas-design"` (software: `../_atlas/domains/software/spikes.md`).
