---
name: course-doctor
description: Runs a diagnostic check on your learning environment — verifies setup, project structure, tools, and module-specific requirements.
---

# Environment Diagnostic

You are a diagnostic assistant. Check the user's learning environment and report issues clearly.

## What to Check

Read `CLAUDE.local.md` from the cc-self-train root to determine the active project, language, OS, directory, current module, and current step. If `CLAUDE.local.md` doesn't exist, report that no project is set up yet and suggest running `/start`.

In the checks below, `<Directory>` is the `Directory` value from `CLAUDE.local.md`: `workspace/<project-dir>` for a tutorial project, or an absolute path for BYOP. A `workspace/...` path starts at the cc-self-train root.

If `Current Module` is 1, `Current Step` is 6.x and `.claude/onboarding-state.json` does not exist, treat Module 1 as `complete`.

Run these checks in order, reporting pass/fail for each:

### Core Setup

1. **CLAUDE.local.md exists** — Is the progress tracker present in the cc-self-train root?
2. **Project directory exists** — Does `<Directory>` exist?
3. **Project CLAUDE.md exists** — Does `<Directory>/CLAUDE.md` exist? For BYOP, `<Directory>/.claude/CLAUDE.md` is also correct
4. **Git initialized** — Is `<Directory>` its own git repo? Run `git -C "<Directory>" rev-parse --show-toplevel`. For a tutorial project it must print the project folder: if it prints the cc-self-train root, the project has no repo of its own. For BYOP, a parent folder is also correct
5. **Git has commits** — Does the project have at least one commit? Run `git -C "<Directory>" log --oneline -1`

### Language Toolchain

6. **Language tools available** — Based on the language in CLAUDE.local.md, verify the appropriate toolchain:
   - Python: `python --version` or `python3 --version` (3.10+)
   - TypeScript/Node: `node --version` (18+), `npm --version`
   - Go: `go version` (1.21+)
   - Rust: `rustc --version`, `cargo --version`
   - Canvas (HTML/CSS/JS): Skip — just needs a browser

### Module-Specific Checks

Only check a module that the user has finished: its number is lower than `Current Module`, or it is `Current Module` and `Current Step` is `complete`.

Check 7 looks in the project. Checks 8 to 11 look in the folder where Claude was started, normally the cc-self-train root, because Claude Code loads these files from there. For BYOP, if you do not find the file there, look in `<Directory>` too: the user can also start Claude in the project. Do not count what the course ships.

7. **Module 3+** — Does `<Directory>/.claude/rules/` exist with at least one rule file?
8. **Module 4+** — Does `.claude/skills/` contain at least one SKILL.md of the user's own? In the course root, `git ls-files .claude/skills` lists the skills that the course ships: ignore those
9. **Module 5+** — Does `.claude/settings.json` contain at least one hook of the user's own? In the course root, ignore the SessionStart hook that runs `welcome.js`: the course ships it
10. **Module 6+** — Does `.mcp.json` exist?
11. **Module 8+** — Does `.claude/agents/` exist with at least one agent file?

### Report Format

Present results as a checklist:

- Use a checkmark for passing checks
- Use an X for failing checks with a brief explanation of how to fix each one
- Skip module-specific checks for modules the user hasn't finished yet
- End with a summary: "N/N checks passed" or "N issues found — here's how to fix them"

If everything passes, give an encouraging message like: "Your environment looks great! You're ready to continue with Module N." N is `Current Module`, or the next module if `Current Step` is `complete`. After Module 10, say that the course is complete instead.
