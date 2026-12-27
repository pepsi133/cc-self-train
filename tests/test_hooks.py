"""Tests for hook scripts and settings configuration."""

import json
import re
import subprocess
import sys
import pytest
from conftest import REPO_ROOT


class TestSettingsJson:
    """Verify .claude/settings.json is valid and properly configured."""

    def test_settings_is_valid_json(self):
        path = REPO_ROOT / ".claude" / "settings.json"
        content = path.read_text(encoding="utf-8")
        data = json.loads(content)  # raises on invalid JSON
        assert isinstance(data, dict)

    def test_settings_has_hooks(self):
        path = REPO_ROOT / ".claude" / "settings.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert "hooks" in data, "settings.json must have a 'hooks' key"

    def test_session_start_hooks_configured(self):
        path = REPO_ROOT / ".claude" / "settings.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert "SessionStart" in data["hooks"], \
            "settings.json must have SessionStart hooks"

    def test_one_session_start_hook(self):
        path = REPO_ROOT / ".claude" / "settings.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        hooks = data["hooks"]["SessionStart"]
        assert len(hooks) == 1, \
            f"Expected 1 SessionStart hook, got {len(hooks)}"
        assert list(data["hooks"].keys()) == ["SessionStart"], \
            "Only SessionStart hooks are expected on this branch"

    def test_hook_scripts_referenced_exist(self):
        """Every script referenced in settings.json must exist.

        Commands use the documented `"$CLAUDE_PROJECT_DIR"/.claude/...` pattern,
        so we strip surrounding quotes and resolve the env var to REPO_ROOT
        before checking the file exists.
        """
        path = REPO_ROOT / ".claude" / "settings.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for event_hooks in data["hooks"].values():
            for matcher_block in event_hooks:
                for hook in matcher_block.get("hooks", []):
                    cmd = hook.get("command", "")
                    parts = cmd.split()
                    if len(parts) < 2:
                        continue
                    script_path = parts[-1].strip('"').strip("'")
                    script_path = script_path.replace(
                        "$CLAUDE_PROJECT_DIR/", ""
                    ).replace("${CLAUDE_PROJECT_DIR}/", "")
                    assert (REPO_ROOT / script_path).is_file(), (
                        f"Hook script not found: {script_path} "
                        f"(from command: {cmd})"
                    )

    def test_hook_commands_use_claude_project_dir(self):
        """All hook script commands must use the "$CLAUDE_PROJECT_DIR" pattern.

        Bare relative paths work only when cwd is the project root, which
        is brittle on Windows and fails when CC is launched from a
        subdirectory. See CC hooks docs: "Use absolute paths — Specify
        full paths for scripts (use '$CLAUDE_PROJECT_DIR' for the project
        path)".
        """
        path = REPO_ROOT / ".claude" / "settings.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for event_hooks in data["hooks"].values():
            for matcher_block in event_hooks:
                for hook in matcher_block.get("hooks", []):
                    cmd = hook.get("command", "")
                    if ".claude/scripts/" in cmd or ".claude\\scripts\\" in cmd:
                        assert "$CLAUDE_PROJECT_DIR" in cmd, (
                            f"Hook command must reference "
                            f'"$CLAUDE_PROJECT_DIR" for cwd-independence: '
                            f"{cmd}"
                        )


class TestWelcomeScript:
    """Verify welcome.js script works correctly."""

    def test_welcome_script_is_valid_js(self):
        """welcome.js should parse without errors."""
        script = REPO_ROOT / ".claude" / "scripts" / "welcome.js"
        result = subprocess.run(
            ["node", "--check", str(script)],
            capture_output=True, text=True, timeout=10,
        )
        assert result.returncode == 0, \
            f"welcome.js has syntax errors: {result.stderr}"

    def test_welcome_script_outputs_json(self):
        """welcome.js should output valid JSON with a systemMessage."""
        script = REPO_ROOT / ".claude" / "scripts" / "welcome.js"
        result = subprocess.run(
            ["node", str(script)],
            capture_output=True, text=True, timeout=10,
        )
        assert result.returncode == 0, f"welcome.js failed: {result.stderr}"
        data = json.loads(result.stdout)
        assert "systemMessage" in data, \
            "welcome.js must output a systemMessage"

    def test_welcome_mentions_start_command(self):
        """The welcome banner must tell users to type /start."""
        script = REPO_ROOT / ".claude" / "scripts" / "welcome.js"
        result = subprocess.run(
            ["node", str(script)],
            capture_output=True, text=True, timeout=10,
        )
        data = json.loads(result.stdout)
        assert "/start" in data["systemMessage"], \
            "Welcome banner must mention /start"

