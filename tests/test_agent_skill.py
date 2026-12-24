"""Structural and Git evidence checks; not live agent evaluations."""

import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "commit-buddy" / "SKILL.md"
RAW = [
    "git",
    "--no-pager",
    "diff",
    "--cached",
    "--raw",
    "--no-abbrev",
    "--no-renames",
    "--no-ext-diff",
    "--no-textconv",
    "--",
]


def git(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
    ).stdout


def snapshot(repo):
    return git(repo, "rev-parse", "--verify", "HEAD"), git(repo, *RAW[1:])


class TestSkillStructure(unittest.TestCase):
    def test_skill_structure_and_references(self):
        skill = SKILL.read_text(encoding="utf-8")
        self.assertTrue(skill.startswith("---\nname: commit-buddy\ndescription:"))
        links = re.findall(r"\]\((references/[^)]+)\)", skill)
        self.assertTrue(links)
        for link in links:
            self.assertTrue((SKILL.parent / link).is_file())
        self.assertIn("Read-only", skill)
        self.assertIn("git ls-files --unmerged", skill)
        self.assertIn(" ".join(RAW), skill)

    def test_evaluation_has_all_cases_and_not_run_status(self):
        protocol = (ROOT / "skills" / "evaluation.md").read_text(encoding="utf-8")
        self.assertEqual(
            re.findall(r"\| (E\d+) \|", protocol),
            [f"E{i:02}" for i in range(1, 15)],
        )
        self.assertIn("Current real-agent evaluation: NOT RUN", protocol)


class TestSkillGitEvidence(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        git(self.repo, "init")
        git(self.repo, "config", "user.name", "Fixture")
        git(self.repo, "config", "user.email", "fixture@example.invalid")
        self.file = self.repo / "example.txt"
        self.file.write_text("initial\n", encoding="utf-8")
        git(self.repo, "add", self.file.name)
        git(self.repo, "commit", "-m", "chore: initialize fixture")

    def test_snapshot_detects_staged_change_but_ignores_unstaged(self):
        self.file.write_text("staged\n", encoding="utf-8")
        git(self.repo, "add", self.file.name)
        before = snapshot(self.repo)
        self.file.write_text("unstaged\n", encoding="utf-8")
        self.assertEqual(snapshot(self.repo), before)
        git(self.repo, "add", self.file.name)
        self.assertNotEqual(snapshot(self.repo), before)

    def evidence(self):
        return (
            snapshot(self.repo),
            git(self.repo, "ls-files", "--stage"),
            git(self.repo, "status", "--porcelain"),
            self.file.read_bytes(),
        )

    def test_inspection_does_not_change_head_index_or_worktree(self):
        self.file.write_text("staged\n", encoding="utf-8")
        git(self.repo, "add", self.file.name)
        self.file.write_text("unstaged\n", encoding="utf-8")
        before = self.evidence()
        for option in ("--name-status", "--numstat", "--no-color"):
            git(
                self.repo,
                "--no-pager",
                "diff",
                "--cached",
                option,
                "--no-ext-diff",
                "--no-textconv",
                "--",
            )
        git(self.repo, "ls-files", "--unmerged")
        self.assertEqual(before, self.evidence())
