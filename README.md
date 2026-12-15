# Atlas 2.0: a planning framework, delivered as 15 composable LLM skills

**Atlas** turns a plain folder into a **goal-directed planning wiki**: it
onboards a project, defines its mission, shapes an MVP slice, lets *systems*
emerge as you understand the work, moves them through phase gates with
evidence, captures decisions, logs sessions for continuity, hands planning
off to a dev tracker, and reconciles shipped reality back into the plan.
It works for **any project** via swappable **domain packs** (`software`,
`general`).

**Systems** are things you build (phases, design, artifacts). **Workstreams**
are processes you complete (tasks, research, decisions — no gates).
Everything traces to `project/mission.md`. Output is **portable markdown**:
standard relative links, Mermaid, YAML frontmatter.

> Atlas descends from the **LLM Wiki** lineage (Karpathy; Nous `llm-wiki`)
> but diverges: forward-looking, `system × phase` organised, and split into
> single-purpose skills so only the verb in play costs context.

## The 15 skills

| User-invoked (`/atlas-*`, zero always-on cost) | Purpose |
|---|---|
| `atlas` | Router — main flow, on-ramps, host table |
| `atlas-new` | Onboard a project (greenfield + brownfield `baseline.md`) |
| `atlas-resume` | Session start orientation & closeout (≤60-line CURRENT_STATE cap) |
| `atlas-mvp` | Shape/re-baseline `project/MVP.md` (Sharp Frontier, Fog of War, Estimate Headroom) |
| `atlas-challenge` | Opt-in Devil's Advocate red-team |
| `atlas-questionnaire` | Async stakeholder discovery from blocking OQs |
| `atlas-handoff` | Pointer-only handoff doc / PackHound pre-G0 readiness check |
| `atlas-audit` | Read-only integrity, drift, gate & conflict check (runs `atlas-check.py`) |

| Model-invoked (reachable by model + other skills) | Purpose |
|---|---|
| `atlas-decision` | Capture/supersede DRs (`DR-NNN-<slug>.md`, `commitment:`) |
| `atlas-oq` | Log/triage/resolve open questions |
| `atlas-research` | Goal-driven research (`RG-NNN`) |
| `atlas-system` | Create/advance/split/retire systems & sub-systems |
| `atlas-workstream` | Create/advance/complete process workstreams |
| `atlas-design` | Architecture, contracts, `FEAT-NNN` specs, diagrams, spikes |
| `atlas-sync` | Reconcile shipped reality back into the plan |

All skills read the shared core (`shared/` — conventions, interview,
governance, changelog, `hosts/`, `domains/`, `templates/`), referenced as
`../_atlas/…` when installed.

## Install

### Interactive hosts (symlink or copy)

```bash
scripts/link-skills.sh --host devin            # ~/.config/devin/skills (default)
scripts/link-skills.sh --host claude|codex|cursor|all
scripts/link-skills.sh --dir <project>/.devin/skills --copy   # project-local
# --dry-run previews; --force replaces existing non-symlink targets
```

This links `shared/` → `<dest>/_atlas` and each `skills/atlas*` →
`<dest>/<skill>`. User-invoked skills carry `triggers: [user]` /
`disable-model-invocation: true` — only a human typing `/atlas-*` fires them.

### Self-contained bundle (autonomous hosts)

```bash
scripts/bundle-skills.sh --target packhound --out <dir> --clean
# also: devin|claude|codex|generic
```

Each `<out>/<skill>/` gets `references/_atlas/` vendored in and
`../_atlas/` links rewritten. `--target packhound` **strips** the user
triggers so autonomous CEO/PM/Audit roles can invoke every skill; vendored
bundles are read-only with a gated `atlas-upstream` feedback loop
(`shared/hosts/packhound.md`).

### Any other agent

Clone anywhere and tell your LLM: *"Read `skills/atlas/SKILL.md` at `<path>`
and follow it."*

## Validate

```bash
python3 scripts/check-frontmatter.py                    # repo: 15 skills, version, split, links
python3 scripts/check-frontmatter.py --bundle <dir> --target packhound
python3 scripts/atlas-check.py <plan-repo> [--strict]   # plan health: links, caps, DR/FEAT checks
```

Zero dependencies: bash + Python 3 stdlib only — no Node.

## Upgrading from Atlas 1.x

v2.0 is a **breaking restructure** (one skill → 15). Projects stamped
`atlas: 1.x` keep working: legacy `DR-NNN.md` names are tolerated, and
`/atlas-audit` detects the old stamp and offers guided migration
(`conception/research/` → `project/research/`, `commitment:` on DRs,
`MVP.md`/`out-of-scope.md` on demand, FEAT rows out of `TASKS.md`). History:
`shared/changelog.md`.

## What's in the repo

```
skills/               15 skills, each SKILL.md + agents/openai.yaml
shared/               VERSION, conventions, interview, governance, changelog,
                      hosts/, domains/{software,general}/, templates/
scripts/              link-skills.sh, bundle-skills.sh,
                      check-frontmatter.py, atlas-check.py
examples/             example-project (passes atlas-check clean)
future/               Proposals (multi-skill restructure implemented in 2.0.0)
```

## Status

Current version: `shared/VERSION` (**2.0.0**); history in
`shared/changelog.md`.

## Contributing

Domain packs go under `shared/domains/<name>/`, host adapters under
`shared/hosts/<host>.md`. Rules: `shared/governance.md`. Run
`scripts/check-frontmatter.py` before committing skill changes.

## License

Atlas Personal License — see [LICENSE](LICENSE).
