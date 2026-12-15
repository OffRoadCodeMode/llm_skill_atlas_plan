# Proposal: Atlas v2.0 — Composable Multi-Skill Architecture

- **Status:** implemented — v2.0.0 shipped (2026-12-15)
- **Origin:** CIA planning retrospective + Atlas ↔ PackHound workflow review (2026-12-03 → 2026-12-15), informed by multi-skill patterns from `mattpocock/skills` (invocation split, router skills, Wayfinder fog-of-war, out-of-scope memory, Design It Twice, handoffs) and autonomous host integration with PackHound/Multica/Devin CLI.

---

## 1. Full Review of Atlas v1.7.0

Atlas v1.7.0 totals **~3,782 lines across 26 markdown files** plus 22 templates,
routed through a single 223-line `SKILL.md` monolith.

### What works well (keep)
- **Mission-anchored planning (`mission_link`):** Keeps scope honest and makes everything traceable.
- **Portable markdown + git backstop:** Standard relative links, Mermaid, YAML frontmatter; works in Obsidian, GitHub, and any editor with zero lock-in.
- **Design-tree interviews (`interview.md`):** Numbered frontier rounds with recommended answers and *"facts are yours, decisions are theirs."*
- **Three-condition DR bar (`atlas-decision`):** Clear, lightweight filter for when a choice deserves a full vs. short DR vs. none.
- **Research Goals (`RG-XXX`):** Tying research to a concrete decision so it has an exit condition.
- **Domain packs & host adapters:** Clean separation between domain phases (`software`, `general`) and host capabilities (`devin`, `claude-code`, `cursor`, `packhound`, etc.).
- **Read-only `audit`:** Verifies inline roll-ups and gates without silently mutating user content.

### Where v1.7.0 struggles (evidence from `CIA_plan` & `PackHound-plan`)

| Failure mode | Evidence | Root cause |
|---|---|---|
| **1. Context overload & inline roll-up drift** | 42 open questions (`OQ-001`–`042`) with only 1 marked resolved despite 6 DRs answering ~10 of them; `CURRENT_STATE.md` swelled to 156 lines; `DASHBOARD.md` still labels workstreams with fresh DRs as *"placeholder"*. | One giant skill asks the LLM to hold ~2,000 lines of rules in memory across a long session. |
| **2. No "human trigger" ergonomics** | Only `/atlas` exists. Users can't explicitly invoke `/atlas-decision`, `/atlas-mvp`, `/atlas-sync`, or `/atlas-audit`. | Single entry point forces the LLM to self-route every verb from a 20-row table. |
| **3. Pre-system / MVP limbo & fake placeholders** | `project/conception/research/` became a catch-all; 8 of 12 workstreams in `CIA_plan` were proto-systems pretending to be workstreams, and 3 were empty `0/0` placeholders. | No first-class MVP/shaping stage (`project/MVP.md`) and no Fog of War (`Not yet specified`) bucket. |
| **4. No brownfield / already-in-flight path** | Existing baselines had to be bolted on as ad-hoc research docs. | `onboarding.md` assumes a blank slate with systems starting at `research`. |
| **5. No project-level or directional DRs** | Pre-system choices were forced into empty workstreams or deferred. | `decision-record.md` banned project-level DRs and had no `directional` vs. `committed` distinction. |
| **6. No persistent "Out of Scope" memory** | Ruled-out ideas lived scattered across Non-goals, session logs, and DRs. | No concept-level out-of-scope register checked before adding scope or writing DRs. |
| **7. Duplicate FEAT-as-TASK bookkeeping & missing reality sync** | `feature-spec.md` instructed mirroring every `FEAT-NNN` into `TASKS.md` (54 drifted rows in `PackHound-plan`), and no skill existed to reconcile shipped software reality back into `MVP.md`, `DASHBOARD.md`, DRs, and OQs. | Planning vs. downstream dev tracker ownership was blurred, and write-back stopped at a narrow `Delivery:` line. |
| **8. Missing contracts, standards, and architectural-pattern gates** | Software systems could reach `implementation` without explicit cross-system contracts, communication patterns, or per-system coding standards. | No `contracts.md` guide and no pre-implementation gate warning. |

---

## 2. Architecture: Atlas v2.0

Split Atlas into **15 small, single-purpose skills** in the same repository,
backed by one **`shared/`** core, explicitly split by **invocation mode** so
always-on context stays minimal, packaged cleanly for both **interactive hosts**
and **autonomous hosts (PackHound/Multica)**, and paired with a zero-dependency
deterministic validator (`scripts/atlas-check.py`).

### 2.1 Invocation Split & Host Frontmatter Semantics

- **User-invoked skills (8)** — interactive installs use:
  - `triggers: [user]` in `SKILL.md` frontmatter (Devin CLI native syntax)
  - `disable-model-invocation: true` in `SKILL.md` frontmatter (Claude Code syntax)
  - `policy.allow_implicit_invocation: false` in `agents/openai.yaml` (Codex syntax)
  - **Zero always-on context cost** in interactive desktop sessions; reachable only when the human runs `/atlas-*`.
  - **Proactive suggestion rule:** The model should suggest running `/atlas-challenge`, `/atlas-mvp`, `/atlas-questionnaire`, `/atlas-handoff`, or `/atlas-audit` when their moment arrives.
- **Autonomous host bundles (`scripts/bundle-skills.sh --target packhound`):**
  - Multica materializes attached skills into `{workDir}/.devin/skills/{slug}/SKILL.md` (+ supporting `references/`) for native `devin acp` discovery.
  - Because no human types `/atlas-*` in an autonomous board run, `--target packhound` **strips `triggers: [user]` and `disable-model-invocation: true`** (and sets `allow_implicit_invocation: true`) so PackHound's CEO/PM/Audit roles can invoke every attached Atlas skill autonomously, while keeping interactive desktop installs strictly user-gated.
- **Model-invoked skills (7)** — default triggers (`[user, model]`):
  - Reachable by human, model, and other skills (`Call the Skill tool with "atlas-decision"`).
  - Kept to the smallest high-leverage set so always-on system prompt cost stays tiny.

---

### 2.2 The Skill Set (8 User-Invoked + 7 Model-Invoked)

#### User-invoked skills (8)
| Skill | Purpose | Key upgrades over v1.7.0 |
|---|---|---|
| **`atlas`** *(router)* | Human-friendly entry point ("where do I start / which skill fits?"). | Maps main flow (`new → challenge → mvp → system → design → handoff → sync`), on-ramps (brownfield, foggy idea, pivot, PackHound), and standalone skills. Rule: *read a skill's `SKILL.md` before summarizing or recommending skipping it.* |
| **`atlas-new`** | Onboard a project into Atlas. | Explicit **Greenfield vs. Brownfield/Existing** branch. For existing projects, inspects code repos/docs/audits first and writes `project/baseline.md` before `mission.md`. Registers `~/.atlas/projects.md` and stamps `atlas: 2.0.0`. |
| **`atlas-resume`** | Cold-start orientation & session closeout. | Reads `DASHBOARD.md`, `CURRENT_STATE.md`, `mission.md` (+ `MVP.md` if present). Enforces **≤60-line cap** on `CURRENT_STATE.md` (snapshot, never a changelog), handles daily log + weekly compaction, and checks phase gates. |
| **`atlas-mvp`** | Shape or re-baseline the MVP & release slices. | Absorbs `future/roadmap-releases.md` + **Fog of War**. Owns `project/MVP.md`: cut, exit criteria, feature table (`MVP / MVP-light / Later / Out`), **Sharp Frontier** vs. **Fog of War (`Not yet specified`)**, **Out of scope** links, candidate systems, and **Estimate Headroom** columns (`Original Est / Projected / Headroom`) ready for future velocity-based `/estimation-review`. |
| **`atlas-challenge`** | Opt-in Devil's Advocate / red-team. | Absorbs `future/devils-advocate.md`. Offered after `atlas-new`, before `atlas-mvp` lock, or before expensive system gates (`architecture` / `implementation`). Feeds surviving unknowns to `atlas-oq`, threats to `risks.md`, rejected ideas to `out-of-scope.md`. |
| **`atlas-questionnaire`** | Async stakeholder discovery. | Turns blocking `OQ-XXX` items requiring another person's input into a crisp async Markdown questionnaire (`Context`, `How to answer`, themed single-idea questions with `_Why this matters:_` + answer stubs). |
| **`atlas-handoff`** | **Dual-mode** Atlas → Dev bridge. | **Standalone mode:** writes a dated pointer-only handoff doc (`project/handoffs/YYYY-MM-DD-<slug>.md`) pointing to `INDEX.md`, active DRs, `MVP.md` slice, standards, contracts, and glossary. **Host-integrated mode (e.g. PackHound):** runs a **pre-G0 sprint readiness check** on `FEAT-NNN` specs (sized, checkable ACs, Context pointers, `Depends on:` & `repo:`, no blocking OQs, no ID collisions, per-system coding standards + cross-system architectural/communication patterns verified). |
| **`atlas-audit`** | Read-only integrity, drift, gate & conflict check. | Runs deterministic `scripts/atlas-check.py` first (Tier 1), then semantic checks (Tier 2: mission alignment, contradictions, placement, un-promoted directional DRs, stale OQs, standards/patterns readiness, `CURRENT_STATE.md` bloat) and Tier 3 (DR conflicts → `sessions/conflicts/CONFLICT-XXX.md`). Detects `atlas: 1.x` and offers guided migration. Never mutates project content. |

#### Model-invoked skills (7)
| Skill | Purpose | Key upgrades over v1.7.0 |
|---|---|---|
| **`atlas-decision`** | Capture, supersede, or review a Decision Record. | Canonical filename `DR-NNN-<slug>.md` (legacy `DR-NNN.md` tolerated). Allows **project-level DRs** (`project/decisions/`). Adds **`commitment: directional \| committed`**. Checks `out-of-scope.md`. Built-in 4-step post-capture inline checklist: conflict scan → `overview/DECISIONS.md` row → close answered `OQ-XXX` → mark answered `RG-XXX` + gate check. |
| **`atlas-oq`** | Log, triage, or resolve open questions (`OQ-XXX`). | Tags `blocks:`, links resolutions to DRs/research, keeps `project/overview/open-questions.md` in sync inline, includes "triage stale OQs against recent DRs" mode. |
| **`atlas-research`** | Plan & execute goal-driven research (`RG-XXX`). | Works at project (`project/research/`), workstream, or system level. Prefers primary sources, preserves cost-research discipline, delegates parallel source work via host adapter. |
| **`atlas-system`** | Create, evolve, split, retire, or advance a system (or sub-system). | Supports **brownfield registration** at actual phase, **promotion** of pre-system research & directional DRs (`git mv` + ID re-qualification), inline scope-check at gates, and **explicit pre-implementation warning** if per-system coding standards or cross-system architectural/communication patterns are missing. |
| **`atlas-workstream`** | Create, advance, or complete a process workstream. | Enforces the placement test (*process to complete*, never a proto-system or fog placeholder). |
| **`atlas-design`** | System architecture, contracts, feature specs, diagrams, spikes. | Absorbs `diagram.md`, `spikes.md`, `feature-spec`, `system-map.md`, and new **`contracts.md`**. Includes **Design It Twice** (3 parallel constrained subagents for high-bar architecture DRs). Enforces clean **Atlas vs. Dev-Tracker ownership**: `FEAT-NNN` specs carry intent, ACs, and `Delivery:` status — never duplicated into Atlas `TASKS.md`. |
| **`atlas-sync`** | Reconcile implemented reality back into the Atlas plan. | **New first-class skill.** Reads shipped feature status (`Delivery:` stamps, release summaries, git history), updates `project/MVP.md` progress & estimate headroom, refreshes `DASHBOARD.md` & `system/INDEX.md` gates, proposes met phase advances, flags DR/contract/OQ divergence for human approval (never silently mutates DRs), compacts `CURRENT_STATE.md` ≤60 lines, and logs any Atlas friction via host adapter. |

> **Retired / folded in:** `orchestrator.md`, `scope-check.md`, `diagram.md`, `spikes.md` (moved to concise reference under `shared/domains/software/`), `session-log.md`, `sync-tasks.md`, and `traceability.md`.

---

### 2.3 Repository Layout, Shared Core, Bundling & Validator

```text
atlas/
├── README.md
├── LICENSE
├── scripts/
│   ├── link-skills.sh            # Interactive install: symlinks/copies skills/* + shared/ (as _atlas/)
│   ├── bundle-skills.sh          # Self-contained bundles (--target packhound|devin|claude|codex|generic)
│   ├── check-frontmatter.py      # Zero-dep Python check: frontmatter, VERSION, openai.yaml, ../_atlas/ links
│   └── atlas-check.py            # Zero-dep Python Tier-1 plan validator (works on project/ and plan/project/)
├── skills/
│   ├── atlas/                    # User-invoked (8)
│   ├── atlas-new/
│   ├── atlas-resume/
│   ├── atlas-mvp/
│   ├── atlas-challenge/
│   ├── atlas-questionnaire/
│   ├── atlas-handoff/
│   ├── atlas-audit/
│   ├── atlas-decision/           # Model-invoked (7)
│   ├── atlas-oq/
│   ├── atlas-research/
│   ├── atlas-system/
│   ├── atlas-workstream/
│   ├── atlas-design/
│   └── atlas-sync/
├── shared/                       # Shared invariants (NOT a skill — no SKILL.md)
│   ├── VERSION                   # Single source of truth: 2.0.0
│   ├── conventions.md
│   ├── interview.md
│   ├── governance.md
│   ├── changelog.md
│   ├── hosts/                    # devin.md, packhound.md, claude-code.md, cursor.md, codex-cli.md, gemini-cli.md, openclaw.md, hermes.md, generic.md
│   ├── domains/
│   │   ├── software/             # phases.md, system-types.md, repos.md, spikes.md, contracts.md, templates/
│   │   └── general/              # phases.md, system-types.md, templates/
│   └── templates/                # agents-root, mission, baseline, mvp, dashboard, decision-record, out-of-scope, questionnaire, handoff, ...
├── examples/
│   └── example-project/
└── future/
```

#### Resolving `shared/` cleanly across both install modes
- **Interactive (`scripts/link-skills.sh`):** symlinks `skills/atlas*` and `shared/` (as `_atlas/`) into the host skills directory. Every skill references `../_atlas/...`.
- **Self-contained bundle (`scripts/bundle-skills.sh --target packhound --out <dir>`):** copies each skill into `<out>/<skill>/`, copies `shared/` into `<out>/<skill>/references/_atlas/`, rewrites `../_atlas/` → `references/_atlas/` in bundled `SKILL.md` files, strips `triggers: [user]` / `disable-model-invocation: true`, and bundles `scripts/atlas-check.py` alongside `atlas-audit` and `atlas-sync`.

---

### 2.4 Locked Design Decisions

1. **Skill naming:** `atlas-*` prefix across all 15 skills (`atlas`, `atlas-new`, …, `atlas-sync`).
2. **Canonical DR filenames:** `DR-NNN-<slug>.md` (human-readable; legacy `DR-NNN.md` tolerated by `atlas-check.py` and `atlas-audit` for v1.x compatibility).
3. **Out-of-scope storage:** Single `project/overview/out-of-scope.md` (created on demand, one `## <Concept>` section per rejected idea).
4. **Atlas vs. Dev-Tracker ownership:** Atlas `TASKS.md` holds **pre-build planning tasks only** (research, spikes, DRs, scoping). Implementation features live as `FEAT-NNN-<slug>.md` specs (with a mechanical `Delivery:` status line), and implementation coding tasks live only in the downstream dev tracker (e.g. PackHound/Multica) — never duplicated into Atlas `TASKS.md`.
5. **Pre-implementation standards & patterns gate:** `atlas-system`, `atlas-design`, and `atlas-handoff` warn explicitly if a software system moves toward `implementation` without per-system coding standards (`project/standards/coding-standards.md` and/or `systems/<sys>/standards.md`) and documented cross-system architectural/communication patterns (`contracts.md` / `system-map.md`).
6. **Zero-dependency Python tooling:** Both `scripts/check-frontmatter.py` and `scripts/atlas-check.py` use Python 3 stdlib only (no Node required), so they run identically on WSL, macOS, Linux, CI, and PackHound's Python runtime container.
7. **Upstream Atlas feedback loop (PackHound):** Vendored Atlas bundles in PackHound are read-only; runtime/agent friction logs to `<app>-plan/plan/sessions/atlas-feedback.md` and Audit escalates vetted fixes as `atlas-upstream` proposals for human-gated upstream application and release sync.
