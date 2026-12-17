#!/usr/bin/env python3
"""Tests for shared/scripts/atlas-check.py — existing checks plus the
--code-repo / --code-root code-pointer verification (check #9)."""
import os, subprocess, sys, tempfile, unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "..", "shared", "scripts", "atlas-check.py")


def write(root, rel, text):
    p = os.path.join(root, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as fh:
        fh.write(text)
    return p


def make_plan(tmp, feat_delivery="", pointers=("`lib/ok.py`",)):
    """Minimal clean plan with one system mapping to repo 'owner/rep1'."""
    plan = os.path.join(tmp, "plan")
    write(plan, "AGENTS.md", "# Plan\n\n> atlas: 2.1.0\n")
    write(plan, "sessions/CURRENT_STATE.md", "# State\n\nIdle.\n")
    write(plan, "project/DASHBOARD.md", "# Dashboard\n\nsys1\n")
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


if __name__ == "__main__":
    unittest.main()
