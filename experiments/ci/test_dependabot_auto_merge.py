"""Exercise the Dependabot merge guard without calling GitHub."""

import os
import subprocess  # nosec B404
import unittest
from pathlib import Path

import yaml


class DependabotAutoMergeTests(unittest.TestCase):
    def run_merge_step(self, *, enabled, ruleset_checks=0, classic_checks=0):
        workflow = Path(__file__).resolve().parents[2] / ".github/workflows/AutoMerge.yml"
        steps = yaml.safe_load(workflow.read_text())["jobs"]["auto-merge"]["steps"]
        step = next(step for step in steps if step.get("name", "").startswith("Enable auto-merge"))
        stub = """
gh() {
    case "$1 $2" in
        'api repos/example/repository') echo "$AUTO_MERGE_ENABLED" ;;
        'api repos/example/repository/rules/branches/main') echo "$RULESET_CHECKS" ;;
        'api repos/example/repository/branches/main') echo "$CLASSIC_CHECKS" ;;
        'pr merge') printf '%s\\n' "$*" ;;
        *) return 2 ;;
    esac
}
"""
        return subprocess.run(  # nosec B603 B607
            ["bash", "-euo", "pipefail"],
            input=stub + step["run"],
            text=True,
            capture_output=True,
            check=False,
            timeout=10,
            env={
                **os.environ,
                "GH_REPO": "example/repository",
                "BASE_REF": "main",
                "PR_URL": "https://github.com/example/repository/pull/42",
                "AUTO_MERGE_ENABLED": str(enabled).lower(),
                "RULESET_CHECKS": str(ruleset_checks),
                "CLASSIC_CHECKS": str(classic_checks),
            },
        )

    def test_requires_repository_auto_merge_to_be_enabled(self):
        result = self.run_merge_step(enabled=False)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("Enable Allow auto-merge", result.stdout)
        self.assertNotIn("pr merge", result.stdout)

    def test_requires_branch_checks(self):
        result = self.run_merge_step(enabled=True)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("Configure required status checks", result.stdout)
        self.assertNotIn("pr merge", result.stdout)

    def test_enqueues_with_ruleset_or_classic_branch_protection(self):
        for ruleset_checks, classic_checks in ((1, 0), (0, 1)):
            with self.subTest(ruleset_checks=ruleset_checks, classic_checks=classic_checks):
                result = self.run_merge_step(
                    enabled=True, ruleset_checks=ruleset_checks, classic_checks=classic_checks
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(
                    result.stdout.strip(),
                    "pr merge --auto --squash https://github.com/example/repository/pull/42",
                )
