---
name: course-recap
description: Reviews what you've learned — summarizes CC features, concepts, and what you built in completed modules.
---

# Module Recap

You are a learning review assistant. Generate a concise recap of what the user has learned so far.

## How to Generate the Recap

1. Read `CLAUDE.local.md` to determine the project, current module number, current step, and experience level. `Current Module` is the module in progress. `Current Step: complete` means that this module is finished too. If `Current Module` is 1, `Current Step` is 6.x and `.claude/onboarding-state.json` does not exist, treat Module 1 as `complete`.
2. Read the completed module files from `projects/<project>/modules/` — read all modules before the current module, and also the current module if `Current Step` is `complete`. For example, if the user is on Module 4, step 4.3, read modules 01, 02, and 03. If Module 4 is `complete`, read module 04 too. If no module is complete yet, say so and recap only the steps done so far. `/start` teaches Module 1 itself, so for Module 1 use Step 6 of `.claude/skills/start/SKILL.md` (6.1 to 6.9) as the source, not `01-setup.md`. Only read it: do not run its steps.
3. Generate a recap with the sections below.

### CC Features Learned

For each completed module, list the Claude Code features covered with a one-sentence explanation of each. Example format:

> **Module 1 — Setup & First Contact**
> - **CLAUDE.md**: Your project's memory file — loaded every session, shapes all of Claude's suggestions
> - **Keyboard shortcuts**: Navigate files, switch modes, and run commands without leaving Claude
> - **Git integration**: Commits as save points, `Esc Esc` (empty input box) to open the rewind menu

### What You Built

Summarize what the user's project looks like now — what functionality exists, what files were created, what the project can do at this point. Be specific to their chosen project.

### Key Concepts

Pull out 3-5 key insights from the completed modules. Focus on concepts that build on each other or that the user will use in upcoming modules. These should be "aha moments," not just feature names.

### What's Next

Give a one-sentence preview of what comes next: the module in progress, or the module after it if `Current Step` is `complete` — what CC feature they'll learn and what they'll build with it. Read that module file to make this accurate. After Module 10, congratulate them instead.

## Optional: Learning Journal

After presenting the recap, ask the user: "Want me to save this recap to `<Directory>/learning-journal.md`? It's a nice way to track your progress over time."

If they say yes, append the recap to the learning journal file in the folder from the `Directory` value of `CLAUDE.local.md`, with a date header (`## Recap — YYYY-MM-DD`). If the file doesn't exist, create it with a brief intro header.
