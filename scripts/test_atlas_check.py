#!/usr/bin/env python3
"""Tests for shared/scripts/atlas-check.py — existing checks plus the
--code-repo / --code-root code-pointer verification (check #9)."""
import os, subprocess, sys, tempfile, unittest
from pathlib import Path

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "..", "shared", "scripts", "atlas-check.py")
VERSION = open(os.path.join(os.path.dirname(os.path.dirname(SCRIPT)), "VERSION")).read().strip()


def write(root, rel, text):
    p = os.path.join(root, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as fh:
        fh.write(text)
    return p


def make_plan(tmp, feat_delivery="", pointers=("`lib/ok.py`",)):
    """Minimal clean plan with one system mapping to repo 'owner/rep1'."""
    plan = os.path.join(tmp, "plan")
    write(plan, "AGENTS.md", f"# Plan\n\n> atlas: {VERSION}\n")
    write(plan, "sessions/CURRENT_STATE.md", "# State\n\nIdle.\n")
    write(plan, "project/DASHBOARD.md", f"# Dashboard\n\n> atlas: {VERSION}\n\nsys1\n")
    write(plan, "project/systems/sys1/INDEX.md",
          "---\ntype: system\nphase: design\nrepo: owner/rep1\n---\n\n# sys1\n\n"
          + "\n".join(pointers) + "\n")
    feat = ("---\ntype: feature\n---\n\n# FEAT-001\n\n"
            + (f"Delivery: {feat_delivery}\n" if feat_delivery else "Delivery: planned\n")
            + "\n## Acceptance criteria\n\n- works\n\nPointers: "
            + " ".join(pointers) + "\n")
    write(plan, "project/systems/sys1/features/FEAT-001-x.md", feat)
    return plan


def make_repo(root, rel="owner/rep1"):
    repo = os.path.join(root, rel)
    write(repo, "lib/ok.py", "def do_it():\n    return 1\n")
    return repo


def run_check(*argv):
    return subprocess.run([sys.executable, SCRIPT, *argv],
                          capture_output=True, text=True)


class AtlasCheckTest(unittest.TestCase):
    def test_plan_check_clean_without_code_repo(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            r = run_check(plan)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("0 error(s), 0 warning(s)", r.stdout)

    def test_code_repo_valid_path_and_symbol(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp, pointers=("`lib/ok.py`", "`lib/ok.py::do_it`"))
            repo = make_repo(tmp, "checkout/rep1")
            r = run_check(plan, "--code-repo", f"owner/rep1={repo}")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("0 error(s), 0 warning(s)", r.stdout)

    def test_code_repo_missing_file_warns(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp, pointers=("`lib/missing.py`",))
            repo = make_repo(tmp)
            r = run_check(plan, "--code-repo", f"owner/rep1={repo}")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("WARN", r.stdout)
            self.assertIn("missing code pointer 'lib/missing.py'", r.stdout)

    def test_code_repo_missing_file_strict_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp, pointers=("`lib/missing.py`",))
            repo = make_repo(tmp)
            r = run_check(plan, "--code-repo", f"owner/rep1={repo}", "--strict")
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn("ERROR", r.stdout)
            self.assertIn("missing code pointer 'lib/missing.py'", r.stdout)

    def test_code_repo_missing_symbol_warns(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp, pointers=("`lib/ok.py::nope`",))
            repo = make_repo(tmp)
            r = run_check(plan, "--code-repo", f"owner/rep1={repo}")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("symbol 'nope' not found in 'lib/ok.py'", r.stdout)

    def test_shipped_feat_skipped(self):
        for delivery in ("shipped:v1", "released"):
            with self.subTest(delivery=delivery):
                with tempfile.TemporaryDirectory() as tmp:
                    plan = make_plan(tmp, feat_delivery=delivery,
                                     pointers=("`lib/ok.py`",))
                    # stale pointer lives only in the shipped FEAT spec
                    write(plan, "project/systems/sys1/features/FEAT-001-x.md",
                          "---\ntype: feature\n---\n\n# FEAT-001\n\n"
                          f"Delivery: {delivery}\n\n## Acceptance criteria\n\n"
                          "- works\n\nOld pointer: `lib/gone.py`\n")
                    repo = make_repo(tmp)
                    r = run_check(plan, "--code-repo", f"owner/rep1={repo}")
                    self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                    self.assertNotIn("lib/gone.py", r.stdout)
                    self.assertIn("0 error(s), 0 warning(s)", r.stdout)

    def test_inline_command_not_a_pointer(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp, pointers=("`python3 scripts/foo.py`", "`lib/ok.py`"))
            repo = make_repo(tmp)
            r = run_check(plan, "--code-repo", f"owner/rep1={repo}")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertNotIn("scripts/foo.py", r.stdout)
            self.assertIn("0 error(s), 0 warning(s)", r.stdout)

    def test_code_root_autoresolves_owner_repo(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp, pointers=("`lib/ok.py::do_it`",))
            code_root = os.path.join(tmp, "code")
            make_repo(code_root)  # <code_root>/owner/rep1
            r = run_check(plan, "--code-root", code_root)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("0 error(s), 0 warning(s)", r.stdout)
            self.assertNotIn("unverified", r.stdout)



def make_nested_plan(tmp, stamp="2.1.0"):
    """A plan living in <tmp>/plan/project (nested layout)."""
    plan = os.path.join(tmp, "plan")
    write(plan, "AGENTS.md", f"# Plan\n\n> atlas: {stamp}\n")
    write(plan, "sessions/CURRENT_STATE.md", "# State\n")
    write(plan, "project/DASHBOARD.md", f"# Dashboard\n\n> atlas: {stamp}\n\nsys1\n")
    write(plan, "project/systems/sys1/INDEX.md",
          "---\ntype: system\nphase: research\n---\n\n# sys1\n")
    return plan


def add_design_index(plan, sysname="sys1", selected="none"):
    write(plan, f"project/systems/{sysname}/design/INDEX.md",
          f"---\ntype: design-index\nselected: {selected}\n---\n\n# Design\n")


def add_baseline(plan, ver="MVP", sysname="sys1", approval="partial",
                 approved_by="product-owner", approved_on="2026-10-24",
                 scope="- [store](store.md)",
                 sources="- [notes](../concept/notes.md)",
                 gaps="- schema open", selected="none"):
    write(plan, f"project/systems/{sysname}/design/concept/notes.md", "# notes\n")
    write(plan, f"project/systems/{sysname}/design/{ver}/store.md", "# store\n")
    write(plan, f"project/systems/{sysname}/design/{ver}/diagrams/flow.md", "# flow\n")
    write(plan, f"project/systems/{sysname}/design/{ver}/INDEX.md",
          f"---\ntype: design-baseline\nversion: {ver}\napproval: {approval}\n"
          f"approved_by: {approved_by}\napproved_on: {approved_on}\n---\n\n"
          f"## Approved scope\n{scope}\n\n## Sources\n{sources}\n\n## Gaps\n{gaps}\n")
    add_design_index(plan, sysname, selected or ver)


def dr_text(status="accepted"):
    return (f"---\ntype: decision\nstatus: {status}\nconfidence: high\n"
            f"commitment: committed\n---\n\n# DR\n")


def decisions_md(rows):
    return ("# Decisions\n\n## Proposed\n\n_None._\n\n## Active decisions\n\n"
            "| DR | Owner | Decision | Created | Link |\n|----|-------|----------|---------|------|\n"
            + "\n".join(rows)
            + "\n\n## Superseded\n\n_None._\n")


class ThreeDotZeroTest(unittest.TestCase):
    # ---- check #4: stamps
    def test_old_nested_plan_reports_resume_no_mutations(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_nested_plan(tmp, "2.1.0")
            before_a = Path(plan, "AGENTS.md").read_text()
            before_d = Path(plan, "project", "DASHBOARD.md").read_text()
            r = run_check(tmp, "--json", "--strict")
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn("atlas-resume", r.stdout)
            self.assertIn("2.1.0", r.stdout)
            # read-only: no stamp or content mutations
            self.assertEqual(before_a, Path(plan, "AGENTS.md").read_text())
            self.assertEqual(before_d, Path(plan, "project", "DASHBOARD.md").read_text())

    def test_missing_stamp_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            write(plan, "project/DASHBOARD.md", "# Dashboard\n\nsys1\n")
            r = run_check(plan)
            self.assertEqual(r.returncode, 1)
            self.assertIn("Missing or ambiguous Atlas stamp", r.stdout)

    def test_conflicting_stamps_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            write(plan, "project/DASHBOARD.md", "# Dashboard\n\n> atlas: 2.1.0\n\nsys1\n")
            r = run_check(plan)
            self.assertEqual(r.returncode, 1)
            self.assertIn("Conflicting Atlas stamps", r.stdout)

    def test_newer_stamp_never_downgrades(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            write(plan, "AGENTS.md", "# Plan\n\n> atlas: 9.9.9\n")
            write(plan, "project/DASHBOARD.md", "# Dashboard\n\n> atlas: 9.9.9\n\nsys1\n")
            r = run_check(plan)
            self.assertEqual(r.returncode, 1)
            self.assertIn("never downgrade", r.stdout)

    # ---- check #5: design folders
    def test_concept_only_selected_none_clean(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            add_design_index(plan, selected="none")
            write(plan, "project/systems/sys1/design/concept/notes.md", "# notes\n")
            write(plan, "project/systems/sys1/design/concept/diagrams/flow.md", "# flow\n")
            r = run_check(plan)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_unclassified_flat_design_material_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            add_design_index(plan, selected="none")
            write(plan, "project/systems/sys1/design/old-diagrams.md", "# old\n")
            r = run_check(plan)
            self.assertIn("Unclassified design material", r.stdout)
            self.assertEqual(r.returncode, 1)

    def test_unknown_selected_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            add_design_index(plan, selected="nowhere")
            r = run_check(plan)
            self.assertIn("Invalid selected design baseline", r.stdout)

    def test_valid_partial_mvp_with_concept_clean(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            add_baseline(plan, ver="MVP", approval="partial", selected="MVP")
            write(plan, "project/systems/sys1/design/concept/v1-ideas.md", "# v1\n")
            r = run_check(plan)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_bad_baseline_fields_rejected(self):
        cases = [
            dict(approved_by="<design-owner>"),      # placeholder role
            dict(approved_on="not-a-date"),          # bad date
            dict(scope="- just words, no link"),     # no scope link
            dict(scope="- [notes](../concept/notes.md)"),  # scope may not point at concept/
            dict(scope="- [diagrams](diagrams/)"),         # directory is not a concrete artifact
        ]
        for kw in cases:
            with self.subTest(**kw):
                with tempfile.TemporaryDirectory() as tmp:
                    plan = make_plan(tmp)
                    add_baseline(plan, selected="MVP", **kw)
                    r = run_check(plan)
                    self.assertEqual(r.returncode, 1, kw)
                    self.assertRegex(r.stdout, "approved_on|approved_by|scope|Invalid baseline|Baseline")

    # ---- check #9: contracts only in versioned baselines
    def test_version_contract_code_missing_detected_draft_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp, pointers=())
            add_baseline(plan, selected="MVP")
            write(plan, "project/systems/sys1/design/MVP/contracts/api.md",
                  "# api\n\n`lib/missing.py`\n")
            write(plan, "project/systems/sys1/design/concept/contracts/draft.md",
                  "# draft\n\n`lib/also-missing.py`\n")
            repo = make_repo(tmp)
            r = run_check(plan, "--code-repo", f"owner/rep1={repo}", "--strict")
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("lib/missing.py", r.stdout)
            self.assertNotIn("lib/also-missing.py", r.stdout)

    # ---- check #6: canonical DR rows
    def test_two_owners_share_dr001_with_exact_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            write(plan, "project/decisions/DR-001-hosting.md", dr_text())
            add_design_index(plan, selected="none")
            write(plan, "project/systems/sys1/design/decisions/DR-001-store.md", dr_text())
            write(plan, "project/overview/DECISIONS.md", decisions_md([
                "| DR-001 | project | hosting | 2026-10-01 | [DR-001](../decisions/DR-001-hosting.md) |",
                "| DR-001 | sys1 | store | 2026-10-02 | [DR-001](../systems/sys1/design/decisions/DR-001-store.md) |",
            ]))
            r = run_check(plan)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_dr_row_mismatch_errors(self):
        for label, rows in [
            ("missing row", ["| DR-001 | project | hosting | 2026-10-01 | [DR-001](../decisions/DR-001-hosting.md) |"]),
            ("wrong owner", ["| DR-001 | other | store | 2026-10-02 | [DR-001](../systems/sys1/design/decisions/DR-001-store.md) |",
                             "| DR-001 | project | hosting | 2026-10-01 | [DR-001](../decisions/DR-001-hosting.md) |"]),
        ]:
            with self.subTest(label=label):
                with tempfile.TemporaryDirectory() as tmp:
                    plan = make_plan(tmp)
                    write(plan, "project/decisions/DR-001-hosting.md", dr_text())
                    add_design_index(plan, selected="none")
                    write(plan, "project/systems/sys1/design/decisions/DR-001-store.md", dr_text())
                    write(plan, "project/overview/DECISIONS.md", decisions_md(rows))
                    r = run_check(plan)
                    self.assertEqual(r.returncode, 1, r.stdout)
                    self.assertIn("DECISIONS.md", r.stdout)

    def test_dr_wrong_table_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            write(plan, "project/decisions/DR-001-hosting.md", dr_text(status="accepted"))
            write(plan, "project/overview/DECISIONS.md",
                  decisions_md([]).replace("## Proposed\n\n_None._",
                      "## Proposed\n\n| DR | Owner | Decision | Created | Link |\n|----|-----|-----|-----|-----|\n"
                      "| DR-001 | project | hosting | 2026-10-01 | [DR-001](../decisions/DR-001-hosting.md) |"))
            r = run_check(plan)
            self.assertEqual(r.returncode, 1)
            self.assertIn("no matching DECISIONS.md row", r.stdout)

    def test_duplicate_dr_same_owner_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            write(plan, "project/decisions/DR-001-a.md", dr_text())
            write(plan, "project/decisions/DR-001-b.md", dr_text())
            write(plan, "project/overview/DECISIONS.md", decisions_md([
                "| DR-001 | project | a | 2026-10-01 | [DR-001](../decisions/DR-001-a.md) |",
                "| DR-001 | project | b | 2026-10-02 | [DR-001](../decisions/DR-001-b.md) |",
            ]))
            r = run_check(plan)
            self.assertEqual(r.returncode, 1)
            self.assertIn("duplicate DR-001", r.stdout)

    def test_nested_system_dr_and_slugless(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            write(plan, "project/DASHBOARD.md", f"# Dashboard\n\n> atlas: {VERSION}\n\nsys1\nsub\n")
            write(plan, "project/systems/sys1/systems/sub/INDEX.md",
                  "---\ntype: system\nphase: research\n---\n\n# sub\n")
            write(plan, "project/systems/sys1/systems/sub/design/INDEX.md",
                  "---\ntype: design-index\nselected: none\n---\n\n# Design\n")
            write(plan, "project/systems/sys1/systems/sub/design/decisions/DR-002-z.md", dr_text())
            write(plan, "project/overview/DECISIONS.md", decisions_md([
                "| DR-002 | sys1/sub | z | 2026-10-01 | [DR-002](../systems/sys1/systems/sub/design/decisions/DR-002-z.md) |",
            ]))
            r = run_check(plan)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            # slugless filename fails
            write(plan, "project/systems/sys1/systems/sub/design/decisions/DR-003.md", dr_text())
            r = run_check(plan)
            self.assertEqual(r.returncode, 1)
            self.assertIn("canonical DR-NNN-<slug>", r.stdout)

    def test_dr_wrong_home_errors(self):
        for rel in ("project/systems/sys1/features/DR-001-x.md",
                    "project/systems/sys1/decisions/DR-001-x.md"):  # decisions/ without design/
            with self.subTest(rel=rel):
                with tempfile.TemporaryDirectory() as tmp:
                    plan = make_plan(tmp)
                    write(plan, rel, dr_text())
                    write(plan, "project/overview/DECISIONS.md", decisions_md([]))
                    r = run_check(plan)
                    self.assertEqual(r.returncode, 1)
                    self.assertIn("canonical decisions/ home", r.stdout)

    def test_verbatim_exemption_only_for_capture(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            add_design_index(plan, selected="none")
            write(plan, "project/systems/sys1/INDEX.md",
                  "---\ntype: system\nphase: design\n---\n\n# sys1\n\n"
                  "## Design discussions\n\n"
                  "| [notes](design/concept/discussions/2026-10-24-topic.md) | verbatim | [outcome](research/result.md) |\n")
            write(plan, "project/systems/sys1/design/concept/discussions/2026-10-24-topic.md",
                  "# capture\n\n[past](old.md)\n")
            write(plan, "project/systems/sys1/research/result.md",
                  "# result\n\n[current](missing.md)\n")
            r = run_check(plan)
            self.assertIn("missing.md", r.stdout)
            self.assertNotIn("old.md", r.stdout)

    def test_explicit_feature_baseline(self):
        feat = ("---\ntype: feature\nbaseline: {baseline}\n---\n\n# FEAT-001\n\n"
                "Delivery: planned\n\n## Acceptance criteria\n\n- works\n")
        with tempfile.TemporaryDirectory() as tmp:
            plan = make_plan(tmp)
            add_baseline(plan, selected="MVP")
            write(plan, "project/systems/sys1/features/FEAT-001-x.md",
                  feat.format(baseline="../design/MVP/INDEX.md"))
            r = run_check(plan)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            write(plan, "project/systems/sys1/features/FEAT-001-x.md",
                  feat.format(baseline="../design/concept/notes.md"))
            r = run_check(plan)
            self.assertEqual(r.returncode, 1)
            self.assertIn("design/<version>/INDEX.md", r.stdout)


if __name__ == "__main__":
    unittest.main()
