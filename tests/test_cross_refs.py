"""Tests for cross-references between files — ensures nothing points to missing content."""

import re
import subprocess
import pytest
from conftest import REPO_ROOT, PROJECTS


class TestClaudeMdReferences:
    """CLAUDE.md references must resolve to real files."""

    def test_project_paths_in_claudemd(self):
        """CLAUDE.md must reference all 5 options."""
        content = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8")
        for project in PROJECTS:
            assert f"projects/{project}" in content or project in content.lower(), \
                f"CLAUDE.md must reference project: {project}"


class TestNoContextFolder:
    """The course points to the official documentation, not to local copies."""

    def test_context_folder_is_absent(self):
        assert not (REPO_ROOT / "context").exists()

    def test_no_markdown_file_points_to_context_folder(self):
        """No tracked Markdown file except CHANGELOG.md may point to context/."""
        result = subprocess.run(
            ["git", "ls-files", "-z", "--", "*.md"],
            cwd=REPO_ROOT, capture_output=True, text=True,
            encoding="utf-8", timeout=30,
        )
        if result.returncode != 0:
            pytest.skip("not a git repository")
        names = [n for n in result.stdout.split("\0") if n]
        assert names, "git ls-files returned no Markdown file"
        found = []
        for name in names:
            path = REPO_ROOT / name
            if name == "CHANGELOG.md" or not path.is_file():
                continue
            lines = path.read_text(encoding="utf-8").splitlines()
            for number, line in enumerate(lines, 1):
                if re.search(r"(?<![\w-])context/", line):
                    found.append(f"{name}:{number}")
        assert not found, f"Files point to the removed context/ folder: {found}"


class TestModuleCrossLinks:
    """Module files must reference the next module correctly."""

    @pytest.mark.parametrize("project", PROJECTS)
    def test_module1_links_to_module2(self, project):
        """Module 1 should mention Module 2 / 02-blueprint.md."""
        path = REPO_ROOT / "projects" / project / "modules" / "01-setup.md"
        content = path.read_text(encoding="utf-8")
        assert "02-blueprint" in content or "Module 2" in content, \
            f"{project}/01-setup.md must reference Module 2"


class TestSkillToProjectMapping:
    """SKILL.md project names and directories must match actual project dirs."""

    @pytest.mark.parametrize("project,dirname", [
        ("Canvas", "canvas-site"),
        ("Forge", "forge-toolkit"),
        ("Nexus", "nexus-gateway"),
        ("Sentinel", "sentinel"),
    ])
    def test_skill_suggests_correct_directory(self, project, dirname):
        content = (REPO_ROOT / ".claude" / "skills" / "start" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        assert dirname in content, \
            f"SKILL.md must suggest workspace/{dirname} for {project}"
