"""Shared fixtures for cc-self-train repo tests."""

import pathlib
import pytest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent

PROJECTS = ["canvas", "forge", "nexus", "sentinel", "byop"]

MODULE_FILES = [
    "01-setup.md",
    "02-blueprint.md",
    "03-rules-memory-context.md",
    "04-skills-commands.md",
    "05-hooks.md",
    "06-mcp-servers.md",
    "07-guard-rails.md",
    "08-subagents.md",
    "09-tasks-tdd.md",
    "10-parallel-plugins-eval.md",
]

MODULE_TITLES = {
    "01": "Setup",
    "02": "Blueprint",
    "03": "Rules",
    "04": "Skills",
    "05": "Hooks",
    "06": "MCP",
    "07": "Guard",
    "08": "Subagents",
    "09": "Tasks",
    "10": "Parallel",
}

@pytest.fixture
def repo_root():
    return REPO_ROOT


@pytest.fixture(params=PROJECTS)
def project(request):
    return request.param


@pytest.fixture(params=MODULE_FILES)
def module_file(request):
    return request.param
