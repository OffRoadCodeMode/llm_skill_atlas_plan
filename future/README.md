# future/ — proposed improvements to Atlas

The table below records which ideas shipped and in which version. Nothing
here is loaded by the
router or followed by agents; a proposal only takes effect once it is fleshed
out, moved into `skills/` / `shared/` templates, logged in
`shared/changelog.md` and versioned (see `shared/governance.md`).

One file per proposal, with:

- **Status:** `idea` → `fleshing-out` → `accepted` (moved into the skill;
  note the version) or `dropped` (keep the file, say why).
- **Origin:** where the need was felt (project, date).
- **Problem**, **Proposal**, **Open design questions**.

## Proposals

| Proposal | Status | Origin |
|----------|--------|--------|
| [Devil's advocate](devils-advocate.md) — opt-in idea challenge after onboarding and at selected gates | implemented in 2.0.0 | CIA onboarding, 2026-12-03 |
| [Roadmap and releases](roadmap-releases.md) — MVP / release 1, 2, 3 feature slices and a roadmap artifact | implemented in 2.0.0 | CIA planning, 2026-12-03 |
| [Multi-skill restructure](multi-skill-restructure.md) — 15 composable skills split by invocation mode | implemented in 2.0.0 | CIA planning retrospective, 2026-12-03 → 2026-12-15 |
| [Standalone plan artifacts](standalone-plan-artifacts.md) — "write for the next reader": reasoning lives in owning docs, session log as safety net | implemented in 3.0.0 | CIA planning, 2026-12-20 |
| [Design discussions](design-discussions.md) — dated thinking history, separate from agreed design and decisions | implemented in 3.0.0 | CIA Vault, 2026-12-20 |
| [Concepts and versioned design](concept-and-versioned-design.md) — separate exploratory work from explicitly agreed MVP and later designs | implemented in 3.0.0 | CIA Vault, 2026-12-22 |
