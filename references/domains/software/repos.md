# Software domain pack — repos

Where the plan and the code live, and when a system gets its own repo.

## The plan repo is separate
Every software project keeps its Atlas plan in a **dedicated plan repo**
(e.g. `<app>-plan`), from day one, even while there is only one code repo.
Code repos hold code; the plan repo holds the mission, systems, decisions
and feature specs for all of them. A code repo's `AGENTS.md` links back to
the plan repo and to the system folder(s) it implements.

(Existing projects that keep `plan/` inside the product repo can stay that
way; propose moving it out when a second code repo appears.)

## Which repo holds a system
- Each system's `INDEX.md` frontmatter carries `repo: <owner>/<name>`, or
  `repo: none` while no code exists yet. A system lives in **one** repo; a
  repo may hold several systems. Sub-systems inherit the parent's repo unless
  they set their own.
- The dashboard Systems table has a **Repo** column (after Type), updated
  inline whenever a system's `repo:` changes, like the other frontmatter
  columns. `audit` checks they match.
- Details (branches, paths, CI, the traceability matrix) stay in the system's
  `code-repos.md`.

## When to suggest a new repo
Repos **emerge**, like systems — don't split upfront. Start with one code repo
and recommend a new one when a system (or group of systems):

1. uses a **different language or toolchain** from the rest of its repo;
2. is **deployed or released independently** (its own cadence or runtime);
3. sits behind a different **security or access boundary** (secrets,
   compliance scope, who may change it);
4. has, or will soon have, a **different owner or team**;
5. is **reused** by more than one app (a shared library or service);
6. makes the existing repo's build or tests **too slow** to work with.

The agent **recommends** the split with the reason and the systems it would
move; the user **confirms**. Record it as a DR in the affected system(s),
update their `repo:` fields and the dashboard in the same plan change. Moving
existing code is a feature like any other; the plan change comes first.
