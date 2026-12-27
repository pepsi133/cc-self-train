"""Tests for the /course-doctor, /course-recap and /course-security-review skills."""

import json
import re
import pytest
from conftest import REPO_ROOT


class TestDoctorSkill:
    """Verify /course-doctor skill structure."""

    def test_doctor_has_frontmatter(self):
        content = (REPO_ROOT / ".claude" / "skills" / "course-doctor" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        assert content.startswith("---"), "/course-doctor SKILL.md must start with frontmatter"
        assert "name: course-doctor" in content

    def test_doctor_checks_claudelocal(self):
        content = (REPO_ROOT / ".claude" / "skills" / "course-doctor" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        assert "CLAUDE.local.md" in content, \
            "/course-doctor must check for CLAUDE.local.md"

    def test_doctor_checks_workspace(self):
        content = (REPO_ROOT / ".claude" / "skills" / "course-doctor" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        assert "workspace" in content.lower(), \
            "/course-doctor must check workspace directory"

    def test_doctor_checks_git(self):
        content = (REPO_ROOT / ".claude" / "skills" / "course-doctor" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        assert "git" in content.lower(), "/course-doctor must check git status"


class TestRecapSkill:
    """Verify /course-recap skill structure."""

    def test_recap_has_frontmatter(self):
        content = (REPO_ROOT / ".claude" / "skills" / "course-recap" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        assert content.startswith("---"), "/course-recap SKILL.md must start with frontmatter"
        assert "name: course-recap" in content

    def test_recap_reads_modules(self):
        content = (REPO_ROOT / ".claude" / "skills" / "course-recap" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        assert "modules" in content.lower(), \
            "/course-recap must read completed module files"

    def test_recap_reads_claudelocal(self):
        content = (REPO_ROOT / ".claude" / "skills" / "course-recap" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        assert "CLAUDE.local.md" in content, \
            "/course-recap must read CLAUDE.local.md for progress"


class TestSecurityReviewSkill:
    """Verify /course-security-review skill structure."""

    def test_security_review_has_frontmatter(self):
        content = (
            REPO_ROOT / ".claude" / "skills" / "course-security-review" / "SKILL.md"
        ).read_text(encoding="utf-8")
        assert content.startswith("---"), \
            "/course-security-review SKILL.md must start with frontmatter"
        assert "name: course-security-review" in content


class TestBuiltInCommandNames:
    """The three renamed skills must not come back under the old names."""

    @pytest.mark.parametrize("name", ["doctor", "recap", "security-review"])
    def test_no_skill_with_built_in_name(self, name):
        assert not (REPO_ROOT / ".claude" / "skills" / name).exists(), \
            f"Skill folder {name} replaces the Claude Code command /{name}"


class TestSyncSkill:
    """/sync reads the covered Claude Code version from config/curriculum.json."""

    def test_curriculum_has_claude_code_version(self):
        config = json.loads(
            (REPO_ROOT / "config" / "curriculum.json").read_text(encoding="utf-8")
        )
        assert re.fullmatch(r"\d+\.\d+\.\d+", config["claudeCodeVersion"])

    def test_sync_reads_the_version_key(self):
        content = (REPO_ROOT / ".claude" / "skills" / "sync" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        assert "claudeCodeVersion" in content
        assert "allowed-tools" not in content, \
            "/sync must not pre-approve tools"
