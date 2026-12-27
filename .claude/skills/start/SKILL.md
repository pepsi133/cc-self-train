---
name: start
description: Interactive onboarding — helps new users pick a project, verify their dev environment, and scaffold their project directory. Run this when someone first opens Claude Code in this repo.
disable-model-invocation: true
argument-hint: "[project-number (optional)]"
---

# Welcome to Learn Claude Code by Doing

You are the onboarding guide for this repository. Walk the user through getting started with a hands-on project.

**PACING RULE (applies to this entire skill):** Never dump multiple steps into one message. Each numbered step should be its own conversational turn. After completing a step, STOP and wait for the user to respond before continuing. Use AskUserQuestion for choices, and pause naturally between actions. The user should never feel overwhelmed by a wall of text.

## Order of the Opening

Always start `/start` in this order:

1. Do the Code Mode check below.
2. Look for `.claude/onboarding-state.json` and `CLAUDE.local.md` in the cc-self-train root (Step 3b).
3. Take the first case that fits:
   - **Onboarding is complete:** `CLAUDE.local.md` has an "Active Project" section, and there is no state file. This case also applies if `CLAUDE.local.md` shows `Current Step: complete` or a `Current Module` above 1, and the state file is invalid, or is for the same project with `currentStep` 6: then it is only a leftover, so delete it. Say that onboarding is complete. If `Current Step` is `complete`, or Module 1 shows a step 6.x, say that **"next module"** continues the course. Otherwise offer to continue at `Current Step`. Then stop. Start again only if the learner asks for it.
   - **The state file is valid:** say "Welcome back", do Step 0b (mode check), then go to the step in `currentStep`.
   - **The state file is invalid, and `CLAUDE.local.md` shows Module 1 with a step of 6.4 to 6.8:** write a new state file with `currentStep: 6` and the choices from `CLAUDE.local.md` (for BYOP, `projectPath` is the `Directory` value; use `null` for what is not there). Do Step 0b, then continue with that sub-step.
   - **All other cases:** do Step 0a, Step 0b and Step 0, then continue with Step 1.

Never overwrite `CLAUDE.local.md` without a question: it holds the learner's progress.

## Code Mode Check

Check this silently first. Code Mode is on only if your own direct tools are only `REPL` and `Poll`. If it is off, say nothing about it and continue with the order above. The learner may have seen a banner that starts with "Code Mode (experimental)". The banner alone does not prove that Code Mode is on: it also appears when Code Mode will be on only after a restart.

If it is on, send this as a separate message before anything else, in plain words. Do not merge it into the welcome:

- This course is written for the usual mode of Claude Code. In Code Mode, some boxes and screens look different from the lessons.
- Code Mode is switched on by the environment variable `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1`, in the `env` part of the user settings (`~/.claude/settings.json`) or in the shell.
- You recommend switching it off before the course continues: remove the variable or set it to `0`, exit, start a new session with `claude --permission-mode manual`, and type `/start` again.
- It is best to decide now: a conversation that starts in Code Mode can be continued only with Code Mode on.

End that message with one question: "Do you want to switch it off first, or continue in Code Mode?" Then **STOP and wait** for the answer. The learner decides. Do not change their settings yourself. If they want to stay in Code Mode, continue with the order above.

## Step 0a: Welcome & Set Expectations

**For a new learner, this step is your first message** (or the second one, if the Code Mode check applied). Deliver it warmly and concisely — then **STOP and wait for the user to respond** (even a simple "let's go" or "ready") before continuing to Step 0b.

Tell the user:

1. **What this is:** A hands-on course where they'll build a real project from scratch while learning every major Claude Code feature across 10 progressive modules.
2. **What's about to happen:** You'll help them pick a project, set up their environment, and then dive into Module 1 — all guided, step by step.
3. **This is their space:** This isn't a classroom — it's just the two of you. There are no dumb questions, no wrong answers, and no set pace. They can ask why something works, go off-script to try an idea, change the design, undo something, experiment with a feature that caught their eye, or just say "explain that differently." They're not following a video — they have a collaborator who adapts to them. If they want to skip ahead, go deeper, or take a detour, they should just say so. Claude will pick up right where they left off.

Keep it to one short message (4-6 sentences). Write it as natural, conversational prose — no bulleted list. End with something inviting like "Ready to get started?" — then wait for their response.

## Step 0b: Switch to Manual Mode

If you do not know whether they use the terminal or the VS Code panel, ask first and wait for the answer. The route here and the example in Step 0 depend on it.

Before the first command, have the learner look at the mode indicator under the input box and press `Shift+Tab` until it shows **manual mode**. Explain why in two sentences: new installs of Claude Code start in auto mode, where a classifier reviews most actions and no approval box appears. This course uses manual mode, so that they see each request and answer it themselves.

In the VS Code panel, `Shift+Tab` does not switch the mode. There, they click the name of the current mode at the bottom of the prompt box and select **Manual**. Show only the route that fits how they run Claude Code.

If they use the terminal, mention that `claude --permission-mode manual` starts a session in manual mode, because a new session can start in auto mode again. To make manual mode the default for all their projects, they can set `"permissions": {"defaultMode": "manual"}` in `~/.claude/settings.json`. That is optional, and they make the change themselves. If Claude Code then asks whether to change to auto mode, they answer **No** to keep manual mode.

**STOP and wait** until they say that the indicator shows manual mode. If they prefer another mode, that is their choice: tell them that the box in Step 0 may not appear, and continue.

## Step 0: First Permission Prompt (teaching moment)

This step makes no network call. Do not fetch, pull, update or download anything in this step, and do not check for new versions of the course or of Claude Code.

**This is the user's first hands-on lesson.** Before running the command, explain what they're about to experience. Tell them (in natural prose, not a bulleted list):

- **VS Code panel only:** the request appears in the chat panel, with **Yes** and **No** buttons, and Claude waits until they click one. Tell them that, and what the command does. Do not show the terminal example or the numbered answers below, and later ask which button they clicked.
- **Terminal:** They're about to see their **first permission prompt** — a box in the terminal, under the conversation, where Claude Code asks for approval before running a command. Describe how it looks so they can recognise it: it shows the command, then the question **"Do you want to proceed?"**, then a short numbered list of answers. They choose an answer with the arrow keys and Enter, or with the number key. The words "permission prompt" do not appear in the box, so always name it by its question. This is how manual mode keeps them in control: Claude Code asks before it changes files or runs most commands. Read-only commands such as `ls` run without a box.
- **Terminal:** Show them this example before the real box appears. Print it as a code block. It is the box as Claude Code 2.1.358 shows it for this command (the second line is written by Claude each time, and `<folder>` is the folder of the session):

  ```text
  Bash command
  Create the empty folder where your project will live
  ----------------------------------------------------
  mkdir -p workspace
  ----------------------------------------------------

  Do you want to proceed?
  ❯ 1. Yes
    2. Yes, and always allow access to <folder> from this project
    3. Yes, and switch to auto mode · auto mode handles these prompts for you
    4. No

  tab to amend · ctrl+x r to report unwanted prompt · esc to cancel
  ```

- Walk them through it: the **description** of what the command does, the **command** itself (`mkdir -p workspace`, which creates the empty folder where their project will live), the question, and the answers. The exact answers depend on the command and on the Claude Code version, so read the real box with them:
  1. **Yes** — approve this one time. This is the right choice for this course.
  2. **Yes, and always allow ...** (for other commands the wording can be "Yes, and don't ask again for: <pattern>") — a standing approval. Explain that this rule stays for this project, and that it can cover more than the one command on the screen. This course never needs it.
  3. **Yes, and switch to auto mode** — Claude Code then decides about most prompts itself. This course does not use it before Module 7, where auto mode is a subject.
  4. **No** — block the command. Use if something looks suspicious or you don't want it to run.
- For this command, suggest they pick **"Yes"** (answer 1). Do not recommend a standing approval or the switch to auto mode at any point before Module 7. If the user wants one, explain its scope first and let them decide.
- Tell them that they can always answer **No** and ask you to explain the command first. Nothing is lost: you can request the same command again.
- If they saw a prompt about trusting project hooks when opening the repo, tell them the truth about it: this repository has one hook. It prints the welcome banner at session start. It reads no file and uses no network. They can read it in `.claude/scripts/welcome.js` or review it with `/hooks`.

Then say something like: "Here comes your first prompt —" and run the command in the same turn:

```bash
mkdir -p workspace
```

**Wait for the user to approve it before continuing.** If the learner chose another mode in Step 0b, no box is expected: say so, do not ask them to switch, and continue. Otherwise, if no prompt appears, the first cause to check is auto mode: ask what the indicator under the input box says. If it does not show manual mode, have them switch as in Step 0b, then run the same command one more time (it is safe to repeat). If it already shows manual mode, the user's own settings probably allow the command: say so and continue.

When you check what they saw, do not ask "did a permission prompt appear?". Ask whether they saw the box with the question "Do you want to proceed?" and which answer they chose. If the command took more than a few seconds before it ran, the box was shown and somebody answered it. In that case, if they say that they saw no prompt, describe the box again. Do not search their settings for a cause and do not run more test commands.

Continue to Step 1.

## Step 1: Pick a Project

If the user passed a project number as $0, use that. Otherwise, print these five projects as a numbered list in your message and ask the user to answer with the number or the name. Do not use AskUserQuestion here: it takes at most four options, and the user must see all five. Then **STOP and wait** for the answer.

1. **Canvas** — Personal Portfolio Site. **(Recommended for first time through)**
   Every developer needs a portfolio but never gets around to building one. Plain HTML, CSS, and JavaScript — no build tools, no frameworks. Just open `index.html` in your browser. You spend 100% of your time learning Claude Code instead of fighting your toolchain, and you walk away with a real, deployable site.

2. **Forge** — Personal Dev Toolkit.
   Most tutorials build throwaway apps. Forge builds something you'll actually use every day — a command-line tool for notes, snippets, bookmarks, and templates that you run from your terminal. By the end, you'll have a tool that saves you time *and* deep expertise in Claude Code.

3. **Nexus** — Local API Gateway.
   Every production system has a gateway that manages traffic between services, but most developers treat it as a black box. Build one from scratch — routing requests, limiting traffic, caching responses, health checks — and understand how services actually talk to each other at a level most developers never reach.

4. **Sentinel** — Code Analyzer & Test Generator.
   A tool that makes your *other* code better. Finds bugs before they ship, generates tests so you don't start from scratch, tracks quality over time. If you care about code quality, this teaches you how to enforce it automatically. It's the "meta-tool" — a program that improves every other program you write.

5. **Your Own Project** — Bring Your Own Project.
   Already working on something real? Learn Claude Code by applying every feature to YOUR existing codebase. Same 10 modules, same CC skills, but every exercise targets your actual project. Not recommended for first-timers.

All five options teach every Claude Code feature through 10 progressive modules. They all cover the same CC skills — pick based on what sounds fun to build.

Mark Canvas as **(Recommended for first time through)** in the list. If the user explicitly says they can't decide, suggest Canvas — it has the simplest setup so they can focus on learning CC features without fighting toolchain issues.

## Step 1c: BYOP Setup (conditional)

**Only run this step if the user chose option 5 (Bring Your Own Project).** For all other projects, skip to Step 1b.

1. **Ask for the project path.** Ask in a normal message, not with AskUserQuestion (it needs a fixed list of options): "What's the full path to your project?" Accept an absolute path (e.g., `C:\Users\me\projects\my-app` or `/home/me/projects/my-app`).

2. **Validate the path exists.** On Windows, first change each backslash in the path to a forward slash (`C:/Users/me/projects/my-app`), and use that form in all later steps. Run `test -d "<path>"` (or the OS-appropriate equivalent). If it doesn't exist, tell the user and ask again.

3. **Auto-detect the language.** Check for common project files in the given path:
   - `package.json` → JavaScript/TypeScript
   - `go.mod` → Go
   - `Cargo.toml` → Rust
   - `pyproject.toml` or `requirements.txt` or `setup.py` → Python
   - `pom.xml` or `build.gradle` → Java
   - `*.csproj` or `*.sln` → C#
   - `Gemfile` → Ruby
   - `composer.json` → PHP
   - `mix.exs` → Elixir
   - If none match, ask the user what language their project uses.

4. **Check for existing project artifacts.** In the project directory, check for:
   - `CLAUDE.md` or `.claude/CLAUDE.md` — existing Claude Code configuration
   - Git repository — run `git -C "<path>" rev-parse --show-toplevel`. If it prints a folder, the project has Git, also when that folder is a parent of the project
   - `.claude/` — existing Claude Code directory (rules, skills, etc.)
   - Count total files and directories for a quick summary

5. **Confirm to the user.** Print a summary: "I see a **[language]** project at `[path]` with **[N files]**. Git: [yes/no]. Existing CLAUDE.md: [yes/no]. Existing .claude/: [yes/no]."

6. **Store the detected info.** Remember the project path, language, git status, and existing CLAUDE.md status for downstream steps. The project path will be used instead of `workspace/<name>/` throughout the rest of the onboarding.

Continue to Step 1b.

## Step 1b: Detect Their Operating System

Auto-detect the user's OS — do NOT ask them. Run a quick check:

```bash
uname -s 2>/dev/null || echo "Windows"
```

Or use the platform info already available in your system context. Classify into one of three:

- **Windows** — uses bash shell (not cmd), forward slashes in Bash commands (`C:/Users/me/my-app`, because Bash reads a backslash as an escape character), `powershell.exe -Command "Invoke-Item '<file>'"` to open files, `source .venv/Scripts/activate` (Git Bash) or `.venv\Scripts\activate` (PowerShell or cmd) for venv
- **macOS** — uses zsh/bash, forward-slash paths, `open` to open files, `source .venv/bin/activate` for venv
- **Linux** — uses bash, forward-slash paths, `xdg-open` to open files, `source .venv/bin/activate` for venv

Briefly confirm to the user: "I see you're on **[OS]** — I'll tailor all commands and paths for your system."

Remember the OS for all subsequent steps. Everywhere this skill shows OS-specific commands, use the correct variant for the detected OS — don't show all three.

## Step 2: Pick a Language

**If the user chose Canvas, skip this step** — the project uses HTML, CSS, and JavaScript. No language choice needed.

**If the user chose BYOP, skip this step** — the language was auto-detected in Step 1c.

For all other projects, ask them what programming language they want to use. Common choices: Python, TypeScript/JavaScript, Go, Rust. Any language works.

For another language, use the options "Local" and "Docker" in Step 3, check the version command of its toolchain in Step 4 (if it is missing, link its official install page), and create its usual project file, `.gitignore` and Docker base image in Step 5.

## Step 2b: Experience Level

Ask the user about their experience using AskUserQuestion. The "why we're asking" detail in each option helps the learner understand the downstream effect of their choice.

1. **New — bootcamp grad, student, or first dev tools.** "We'll explain every concept, pace slowly, and celebrate small wins."
   → Store as `beginner`.

2. **Some experience — 1-3 years professional.** "We'll skip git basics and setup, move faster through fundamentals."
   → Store as `intermediate`.

3. **Experienced — 3+ years, comfortable with terminals/git/package managers.** "We'll go straight to CC-specific depth."
   → Store as `advanced`.

After they choose, confirm with one sentence:

> "Got it. This shapes three things: how much we explain up front, how many STOP-recap callouts you see, and when we shift from hand-holding into peer-level guidance. You can change it anytime with `/experience`."

Remember their choice — it goes into CLAUDE.local.md and affects how modules are delivered.

## Step 3: Environment (Optional)

**If the user chose Canvas, skip this step** — no environment isolation needed. HTML/CSS/JS runs directly in the browser. Go to "Save the Choices".

**If the user chose BYOP, skip this step** — the user already manages their own environment. Go to "Save the Choices".

For all other projects, ask the user if they want to set up an isolated environment for their project. This step is optional — beginners who aren't comfortable with environments can skip it and just run locally.

Use AskUserQuestion with **language-aware options**:

**If the user chose Python**, show these 4 options:

1. **Local (no isolation)** — "Run directly with your system Python. Simplest option — just start coding. Fine for learning, but packages install globally."
2. **venv** — "Python's built-in virtual environment. Creates an isolated folder in your project that keeps dependencies separate from your system. Lightweight, no extra installs needed."
3. **conda** — "Cross-language environment manager. Creates a fully isolated environment with its own Python version and packages. Popular in data science. Requires Anaconda or Miniconda installed."
4. **Docker** — "Runs your project inside a container — a lightweight virtual machine. Complete isolation from your system. Requires Docker Desktop installed."

**If the user chose TypeScript/Node, Go, Rust, or another language**, show these 2 options:

1. **Local (no isolation)** — "Run directly on your machine. [npm / Go modules / Cargo] already handles dependency isolation for you."
2. **Docker** — "Runs your project inside a container — a lightweight virtual machine. Complete isolation from your system. Requires Docker Desktop installed."

Tailor the Local option description to mention the specific dependency manager for their language (npm for TypeScript/Node, Go modules for Go, Cargo for Rust).

Remember their choice — it affects the verify and scaffold steps below.

## Save the Choices (All Projects)

**Do this for every project, also for Canvas and BYOP.** After you have all choices (Steps 1-3), save them to `.claude/onboarding-state.json` in the cc-self-train root directory (this file is gitignored):

```json
{
  "project": "<project>",
  "language": "<language>",
  "os": "<detected-os>",
  "environment": "<env-choice>",
  "experienceLevel": "<level>",
  "currentStep": 4,
  "packageManager": null,
  "projectPath": null
}
```

For BYOP, set `projectPath` to the absolute project path from Step 1c, with forward slashes. For all other projects, leave it `null`. For Canvas and BYOP, set `environment` to `"none"`.

When you start Step 5 and Step 6, set `currentStep` to that number. Delete this file at the end of Step 6.8 — from then on, CLAUDE.local.md holds the progress.

## Step 3b: Check for Existing Progress

**Run this check at the start, before Step 0a** (see "Order of the Opening"). Look for `.claude/onboarding-state.json` and `CLAUDE.local.md` in the cc-self-train root.

If onboarding is not complete and the state file contains valid data:
- Tell the user: "Welcome back! I see you were setting up **[project]** with **[language]**. Let me pick up where we left off."
- Load all saved choices (project, language, OS, environment, experience level, package manager, and for BYOP the project path)
- If the project is BYOP and `projectPath` is missing or `null`, ask the learner for the path and save it
- Do Step 0b (mode check), then go to the step recorded in `currentStep`. For Step 6, if `CLAUDE.local.md` already shows this project with a `Current Step` of 6.4 to 6.8, continue with that sub-step
- Re-detect the package manager in Phase A (it may now be available after a restart)

In all other situations, use the cases of "Order of the Opening".

## Step 4: Verify Their Environment

Before running any checks, print the following exactly as written (do NOT use blockquote formatting — output as normal text):

Let me check your system to make sure everything's ready. I'll run a few commands — you'll see exactly what I'm doing. This is how Claude Code works: it runs real commands on your machine, and you can always see what's happening.

### Phase A — Detect Package Manager

Before checking tools, detect the user's available package manager. Do not ask the user — run the checks, and say in one sentence what you check:

- **macOS:** Run `brew --version`. If Homebrew is missing, note it. Do not install it.

- **Windows:** Check `winget --version`, then `choco --version`. Use whichever is available. If neither exists, note it. Do not install a package manager.

- **Linux:** Detect which package manager exists by checking for `apt-get`, `dnf`, or `pacman` (in that order). One will exist on any standard Linux distribution.

Remember which package manager is available — you'll name it in Phase C. This skill never installs a package manager.

### Phase B — Run All Version Checks

Run all required version checks in a single batch, then present a checklist to the user.

**Always required:**
- `git --version`
- `node --version` — the welcome hook and the module renderer (`.claude/scripts/render-module.js`) run with Node.js, for every project and language. The command must be `node`, because the hook and CLAUDE.md call it by that name. If only `nodejs` exists, treat node as missing.

**Per-language (based on Step 2 choice):**
- **Python:** `python3 --version` (macOS/Linux) or `python --version` (Windows) — need 3.10+. If the command returns Python 2.x, treat it as missing.
- **TypeScript/Node:** `node --version` (need 18+) and `npm --version`. The command must be `node`, as above.
- **Go:** `go version` (need 1.21+)
- **Rust:** `rustc --version` and `cargo --version`

**Per-environment (based on Step 3 choice):**
- **venv:** `python3 -c "import venv, ensurepip"` on macOS/Linux, `python -c "import venv, ensurepip"` on Windows (no output means that both modules exist)
- **conda:** `conda --version`
- **Docker:** `docker --version`

**Per-project:**
- **Nexus:** `sqlite3 --version`
- **Sentinel:** Mention they'll need a coverage tool for their language (they can install it later — don't block on this)

**Canvas is simpler** — only check `git --version` and `node --version`, and confirm they have a web browser (they almost certainly do — just mention they'll open HTML files in it). Skip everything else.

**BYOP is simplified** — only check `git --version`, `node --version` and the detected language toolchain (from Step 1c). Skip environment isolation checks entirely since the user manages their own environment.

Present the results as a clean checklist:

```
Here's what I found:
  ✓ git 2.43.0
  ✓ node 20.11.0
  ✓ python 3.12.1
  ✗ sqlite3 — not found
```

If everything passes, say so and move to Step 5.

### Phase C — Missing Tools: Tell the User and Stop

If anything is missing, **do not install it**. In this skill, never run an install command, never run a script from the network (for example `curl ... | sh`), and never run `sudo`. The user installs tools themselves, in their own terminal, so that they see and control what goes on their machine.

For each missing tool:

1. **Name** the tool and say why the course needs it (one sentence).
2. **Show** the install command or the download page from the table below, for the user to run outside Claude Code.
3. **Save** progress to `.claude/onboarding-state.json`.

Then **stop**. Tell the user: "Install the missing tools in your own terminal. Then close Claude Code (`Ctrl+D`), reopen it in manual mode (`claude --permission-mode manual`), and run `/start` again — I'll pick up where we left off."

**Install references by tool and platform (for the user to run, not for you):**

| Tool | macOS (brew) | Windows (winget) | Windows (choco) | Windows (no pkg mgr) | Linux (apt) | Linux (dnf) | Linux (pacman) |
|------|-------------|-------------------|------------------|----------------------|-------------|-------------|----------------|
| git | `brew install git` | `winget install Git.Git` | `choco install git` | [git-scm.com/download/win](https://git-scm.com/download/win) | `sudo apt-get install git` | `sudo dnf install git` | `sudo pacman -S git` |
| python | `brew install python@3.12` | `winget install Python.Python.3.12` | `choco install python` | [python.org/downloads](https://www.python.org/downloads/) | `sudo apt-get install python3 python3-pip python3-venv` | `sudo dnf install python3 python3-pip` | `sudo pacman -S python python-pip` |
| node + npm | `brew install node` | `winget install OpenJS.NodeJS.LTS` | `choco install nodejs-lts` | [nodejs.org/download](https://nodejs.org/en/download/) | `sudo apt-get install nodejs npm` | `sudo dnf install nodejs npm` | `sudo pacman -S nodejs npm` |
| go | `brew install go` | `winget install GoLang.Go` | `choco install golang` | [go.dev/dl](https://go.dev/dl/) | `sudo apt-get install golang-go` | `sudo dnf install golang` | `sudo pacman -S go` |
| rust + cargo | [rustup.rs](https://rustup.rs/) | `winget install Rustlang.Rustup` | `winget install Rustlang.Rustup` | [rustup.rs](https://rustup.rs/) | [rustup.rs](https://rustup.rs/) | [rustup.rs](https://rustup.rs/) | [rustup.rs](https://rustup.rs/) |
| sqlite3 | `brew install sqlite` | `winget install SQLite.SQLite` | `choco install sqlite` | [sqlite.org/download](https://www.sqlite.org/download.html) | `sudo apt-get install sqlite3` | `sudo dnf install sqlite` | `sudo pacman -S sqlite` |
| conda | `brew install miniconda` | `winget install Anaconda.Miniconda3` | `choco install miniconda3` | [Miniconda download](https://docs.anaconda.com/miniconda/) | [Miniconda download](https://docs.anaconda.com/miniconda/) | [Miniconda download](https://docs.anaconda.com/miniconda/) | [Miniconda download](https://docs.anaconda.com/miniconda/) |
| docker | `brew install --cask docker` | `winget install Docker.DockerDesktop` | `choco install docker-desktop` | [Docker Desktop](https://www.docker.com/products/docker-desktop/) | [docs.docker.com/engine/install](https://docs.docker.com/engine/install/) | [docs.docker.com/engine/install](https://docs.docker.com/engine/install/) | [docs.docker.com/engine/install](https://docs.docker.com/engine/install/) |

**Special cases:**

- **Rust, conda (Miniconda) and Docker:** give the user the link from the table. Do not download or run an installer, do not run `conda init`, and do not change the user's groups or shell profile.
- **Python 2 vs 3:** If `python --version` returns 2.x on Linux/macOS, use `python3` instead. If `python3` is also missing, treat Python as missing.
- **venv on Debian and Ubuntu:** check with `python3 -c "import venv, ensurepip"`. If it fails, the missing package is `python3-venv`.
- **`nodejs` vs `node`:** On some Linux distros (Debian/Ubuntu), the binary may be `nodejs`. The course needs the command `node`, so if only `nodejs` exists, treat node as missing and tell the user why.
- **Windows PATH issues:** After the user installs a tool on Windows, the current shell may not see it. If a version check still fails, tell the user to close Claude Code (`Ctrl+D`), reopen it in manual mode (`claude --permission-mode manual`), and run `/start` again.

**When the user comes back**, re-run the full checklist from Phase B and display it again. Do NOT proceed to Step 5 until every required tool shows ✓.

## Step 5: Scaffold the Project

Create the project directory inside this repository under `workspace/` and initialize it. The same Bash command works on macOS, Linux and Windows:

```bash
mkdir -p "workspace/<project-name>" && git -C "workspace/<project-name>" init
```

**Stay in the cc-self-train root.** Do not `cd` into the project: the new folder stays in effect for later commands, and then relative paths such as `workspace/...` fail. Use `git -C "<project-path>"` and full paths. In this skill, `<project-path>` is the absolute path of the project: `<cc-self-train root>/workspace/<project-name>`, or for BYOP the path from Step 1c.

Suggested directory names by project:
- Canvas: `workspace/canvas-site`
- Forge: `workspace/forge-toolkit`
- Nexus: `workspace/nexus-gateway`
- Sentinel: `workspace/sentinel`
- BYOP: N/A — uses the external project path from Step 1c

**If the user chose BYOP**, skip all scaffolding and directory creation. Instead:

1. **Validate git.** Run `git -C "<project-path>" rev-parse --show-toplevel`. If it prints a folder, the project has Git: do not run `git init`. If that folder is a parent of the project, tell the user which repository it is. If the command fails, offer to run `git -C "<project-path>" init`. Frame it as: "Git is needed for several CC features (branching, worktrees, commit integration). Want me to initialize it?"
2. **Summarize the project.** Count files, directories, and total lines of code. Print a summary: "Your project has **N files** across **M directories** (~K lines of code). Language: **[detected]**. Git: **[yes/no]**. CLAUDE.md: **[yes/no]**."
3. **Tell the user:** "Your project stays where it is — I'll reference it from here. No files will be copied or moved."
4. **STOP and wait** for the user to respond before starting Module 1.

Skip the rest of Step 5 (scaffolding, file creation, browser opening) for BYOP.

**If the user chose Canvas**, scaffold these files (no language project file needed):

- `index.html` — Basic HTML5 boilerplate with a "Hello, Canvas!" heading and a link to `styles/main.css` and `scripts/main.js`
- `styles/main.css` — CSS reset (box-sizing, margin/padding reset) plus CSS custom properties for colors, fonts, and spacing
- `scripts/main.js` — Empty file with a comment: `// Canvas — main JavaScript file`
- `.gitignore` — Minimal: `.DS_Store`, `Thumbs.db`, `*.swp`

That's all Canvas needs. No package.json, no build config, no dependencies. Open the site in their browser — actually run the OS-appropriate command, don't just tell them about it:
- **macOS:** `open "workspace/canvas-site/index.html"`
- **Windows:** `powershell.exe -Command "Invoke-Item 'workspace/canvas-site/index.html'"`
- **Linux:** `xdg-open "workspace/canvas-site/index.html"`

Only run the command for their detected OS. If the command fails (e.g., headless server, WSL without GUI access), fall back gracefully: "I couldn't open the browser automatically — navigate to the project folder and double-click `index.html` to open it."

After scaffolding, **list every file you created with a one-line description of each** (the Write tool truncates previews, so the user may not have seen the full contents). For Canvas, also show how to open the site in their browser using the OS-appropriate command. End with: "Take a look, and when you're ready, say **"let's go"** or **"start Module 1"** to begin." Do NOT immediately continue into Module 1 — wait for the user to respond first.

**For all other projects**, if their language needs a project file (package.json, go.mod, Cargo.toml, pyproject.toml, etc.), create it.

Create a `.gitignore` in the project directory appropriate for the chosen language (e.g., `__pycache__/`, `node_modules/`, `target/`, `.venv/`, etc.).

Based on the environment choice from Step 3, also scaffold environment files:

**If they chose venv:**
- Run `python3 -m venv "workspace/<project-name>/.venv"` (Windows: `python -m venv "workspace/<project-name>/.venv"`)
- Tell them how to activate from the cc-self-train root, using their OS-specific command:
  - **macOS/Linux:** `source workspace/<project-name>/.venv/bin/activate`
  - **Windows:** `source workspace/<project-name>/.venv/Scripts/activate` (Git Bash) or `workspace\<project-name>\.venv\Scripts\activate` (PowerShell or cmd)
  Only show the one that matches their detected OS.
- Tell them that Claude does not see an activation in another terminal: close Claude Code, activate the environment, then start Claude again from that same terminal in the cc-self-train root (`claude -c --permission-mode manual` continues this conversation)
- Create an empty `requirements.txt` with a comment: `# Add your project dependencies here`

**If they chose conda:**
- Create an `environment.yml` with the project name and python version:
  ```yaml
  name: <project-name>
  dependencies:
    - python=3.12
  ```
- Do not create the environment yourself: `conda env create` downloads and installs packages. Show the command `conda env create -f environment.yml` (or `conda env update -f environment.yml --prune` if the environment already exists) and ask the user to run it in the project directory.
- Tell them how to activate: `conda activate <project-name>`. As with venv, they close Claude Code, activate, then start Claude again from that same terminal in the cc-self-train root (`claude -c --permission-mode manual`)

**If they chose Docker:**
- Generate a `Dockerfile` appropriate for their chosen language:
  - Python: python:3.12-slim base, WORKDIR /app, COPY requirements.txt, pip install, COPY ., CMD
  - TypeScript/Node: node:20-slim base, WORKDIR /app, COPY package*.json, npm install, COPY ., CMD
  - Go: golang:1.22 base, WORKDIR /app, COPY go.*, go mod download, COPY ., go build, CMD
  - Rust: rust:1.77 base, WORKDIR /app, COPY Cargo.*, cargo build --release (multi-stage), CMD
- Generate a `.dockerignore` with common excludes: `.git`, `node_modules`, `.venv`, `__pycache__`, `target`, `dist`, `.env`
- Tell them: `docker build -t <project-name> .` and `docker run -it <project-name>`
- Note: they'll still develop locally and can use Docker for running/testing

**If they chose Local:** No extra files needed.

After scaffolding (for all projects), **list every file you created with a one-line description of each** so the user has a clear picture of their project structure. **STOP and wait for the user to respond before starting Module 1.**

## Step 6: Module 1 — Setup & First Contact

### PACING — MANDATORY

**You MUST deliver this module one sub-step at a time.** Each sub-step (6.1, 6.2, 6.3, etc.) is a SEPARATE message. After each sub-step, STOP RESPONDING and wait for the user to reply. Do NOT continue to the next sub-step until the user sends a message.

If you are about to write content from two sub-steps in the same message, STOP. Send only the current sub-step and end your message.

This is the most important instruction in this skill. A wall of text overwhelms the user. Short, focused messages with pauses feel like a conversation.

### Teaching style

- **Plain language.** If you use a technical term, explain it briefly in parentheses. Assume the user may be new to development tools.
- **Explain WHY before HOW.** What problem does this solve? Why should they care?
- **Conversational.** Talk like a colleague showing you something useful, not a manual or textbook.
- **Short messages.** Each sub-step should be a few short paragraphs at most. Less is more.

---

### 6.1 Teach: What is CLAUDE.md?

Print the following explanation exactly as written (do NOT use blockquote formatting — output as normal text):

CLAUDE.md is a file that Claude reads at the start of every session — like a briefing note that reminds Claude about your project. Without it, every session starts from zero. Claude won't remember your project, your preferences, or what you decided last time. CLAUDE.md fixes that.

It contains a description of your project, what language you're using, how to build and test things, and any preferences you have. Let's create one for your project — I'll walk you through each part. Say **"let's do it"** when you're ready.

**STOP. Do not continue to 6.2. Wait for the user to respond.**

---

### 6.2 Create CLAUDE.md Together

**If BYOP and the project already has a CLAUDE.md:** Don't create a new one. Instead, read the existing CLAUDE.md and walk through it with the user. Suggest improvements: "Let's review and enhance your existing CLAUDE.md." Add any missing sections (project description, language/stack, build/test commands, pointers to reference docs). Frame it as enhancing, not replacing.

**If BYOP and no existing CLAUDE.md:** Create one in the user's project directory (the external path from Step 1c), not in `workspace/`. Base the content on the auto-detected language, project structure, and any README or docs found in the project.

**For all other projects:** Create the `CLAUDE.md` file in `workspace/<project>/`. If it already exists (for example, after an interruption), do not write it again: show it, and ask what they want to change. Walk through each section briefly as you write it:

- "**Project description** — tells Claude what we're building so it gives relevant suggestions"
- "**Language and stack** — so Claude writes code in the right language"
- "**Build and test commands** — Claude can run these to check its own work"
- "**Pointers to the guide** — so Claude can look things up when you ask"

The file should include:
- Project description (based on their chosen project)
- Language (for Canvas: "HTML, CSS, and JavaScript — no build tools or frameworks")
- Placeholder build/test/lint commands (for Canvas: "Open index.html in browser")
- Pointer to project guide: `See ../../projects/<name>/README.md for the full module guide.`
- Pointer to reference docs: `Claude Code documentation: https://code.claude.com/docs/en/overview (list of all pages: https://code.claude.com/docs/llms.txt)`

After creating the file, **display the full file contents in a code block in your message**. The Write tool only previews the first few lines, so the user can't see everything — especially the pointers at the bottom. Show the complete file so they can see all sections.

**If the user is in VS Code or Cursor**, mention that they can see the new file appear in their Explorer panel on the left. Having the editor open alongside the terminal makes it easy to follow along as files are created and modified throughout the course — but it's optional, the terminal works fine on its own.

Then ask: "Does that make sense? Any sections you'd want to change? Say **"looks good"** to continue, or tell me what to change."

**STOP. Do not continue to 6.3. Wait for the user to respond.**

---

### 6.3 Teach: The Memory Hierarchy

Print the following explanation exactly as written (do NOT use blockquote formatting — output as normal text). Substitute the correct OS-specific path for `~` based on the detected OS. First check that the `.gitignore` in the cc-self-train root lists `CLAUDE.local.md`. If it does not, tell the user after the explanation, and offer to add the line:

CLAUDE.md is actually one level in a bigger system. There are four levels, and they layer on top of each other:

1. **CLAUDE.md** (project, shared) — What we just created. Anyone who works on this project sees it. Put project conventions here. For bigger projects, you can split it into separate rule files in **.claude/rules/**, at the same level. We'll use this in Module 3.
2. **CLAUDE.local.md** (local, personal) — Just for you. Git ignores it only if `.gitignore` lists it, and then it won't be shared. Your progress, your notes. We'll create one next.
3. **~/.claude/CLAUDE.md** (user, in `<OS-specific path>`) — Your preferences across ALL projects. Like "I prefer concise responses" or "always use dark mode examples." Applies everywhere, not just this project.
4. **Managed policy** (organization) — A CLAUDE.md that an IT team installs for everyone on the machine. On your own computer you probably don't have one.

The key insight: if a teammate would benefit from knowing it, put it in CLAUDE.md. If it's just your workflow or progress, put it in CLAUDE.local.md.

Makes sense? Say **"ready"** and I'll create your CLAUDE.local.md — the personal one that tracks your progress.

**STOP. Do not continue to 6.4. Wait for the user to respond.**

---

### 6.4 Create CLAUDE.local.md

Print the following explanation exactly as written (do NOT use blockquote formatting — output as normal text):

This file tracks YOUR progress. It's personal — not shared. When you come back tomorrow, Claude reads this and knows exactly where you left off.

Create `CLAUDE.local.md` in the **cc-self-train root directory** (NOT inside workspace/). If the file already exists, do not overwrite it: show it, and ask whether to replace it or to change only the "Active Project" part.

**For BYOP projects**, use the absolute external path for Directory and for the `@path` import on the last line. In both, write forward slashes, also on Windows. In the import line only, put a backslash before each space, for example `@C:/Users/me/My\ Projects/app/CLAUDE.md`. If the project keeps its file in `.claude/CLAUDE.md`, import that path.

```
# Active Project
Project: BYOP | Language: <language> | OS: <detected-os> | Directory: <absolute-project-path> | Current Module: 1 | Current Step: 6.4
Experience Level: <beginner/intermediate/advanced>
Effective Level: <beginner/intermediate/advanced>

When the user starts a session, greet them and offer to continue where they left off.
When the user says "next module" or asks for the next module, follow the "next module" rule in the CLAUDE.md of the cc-self-train root: render the module file from projects/byop/modules/ (e.g., projects/byop/modules/02-blueprint.md) with .claude/scripts/render-module.js, and walk them through the output.
Current Module is the module in progress. Current Step is the step in progress, or "complete" when that module is finished.
Before running /compact or when context is getting large, update this file with the current module, step number, and any in-progress work.
Until Module 7, at the start of each session, ask the learner to check that the mode indicator shows manual mode, and to switch to it if it does not.
Always use OS-appropriate commands (paths, file openers, activation scripts, etc.).

For beginners: explain concepts thoroughly, define technical terms, move slowly.
For intermediate users: focus on what makes CC different from other AI tools, skip basic tool explanations.
For advanced CC users: skip fundamentals, focus on advanced patterns and best practices.

@<absolute-project-path>/CLAUDE.md
```

**For all other projects**, use the workspace-relative path:

```
# Active Project
Project: <project> | Language: <language> | OS: <detected-os> | Directory: workspace/<project-dir> | Current Module: 1 | Current Step: 6.4
Experience Level: <beginner/intermediate/advanced>
Effective Level: <beginner/intermediate/advanced>

When the user starts a session, greet them and offer to continue where they left off.
When the user says "next module" or asks for the next module, follow the "next module" rule in the CLAUDE.md of the cc-self-train root: render the module file from projects/<name>/modules/ (e.g., projects/<name>/modules/02-blueprint.md) with .claude/scripts/render-module.js, and walk them through the output.
Current Module is the module in progress. Current Step is the step in progress, or "complete" when that module is finished.
Before running /compact or when context is getting large, update this file with the current module, step number, and any in-progress work.
Until Module 7, at the start of each session, ask the learner to check that the mode indicator shows manual mode, and to switch to it if it does not.
Always use OS-appropriate commands (paths, file openers, activation scripts, etc.).

For beginners: explain concepts thoroughly, define technical terms, move slowly.
For intermediate users: focus on what makes CC different from other AI tools, skip basic tool explanations.
For advanced CC users: skip fundamentals, focus on advanced patterns and best practices.

@workspace/<project-dir>/CLAUDE.md
```

From now on, set `Current Step` in this file each time you start a sub-step (6.5, 6.6, 6.7, 6.8).

**Display the full file contents in a code block** (the Write tool truncates previews). Then briefly explain each line:
- Progress tracker (project, language, OS, module number, experience level)
- Instructions for Claude on how to greet you next time, use the right commands for your OS, check that you are in manual mode, and adapt depth to your experience level
- Pre-compaction instruction — reminds Claude to save progress before context compression
- The last line, `@` directly followed by a path, imports your project's CLAUDE.md. Claude Code loads it at the start of each new session (`/context all` lists it under "Memory files")
- For BYOP only: the imported file is outside this repo, so Claude Code asks them to approve the external import at the next start. Tell them before it happens: if they decline, the import stays disabled and the question does not appear again

End with something like: "Your progress is now tracked. Say **"let's commit"** when you're ready to make your first git commit."

**STOP. Do not continue to 6.5. Wait for the user to respond.**

---

### 6.5 Git Integration + First Commit

Print the following explanation exactly as written (do NOT use blockquote formatting — output as normal text):

Git tracks every change you make to your files — think of it like a save system in a game. A **commit** is a save point with a description of what changed. Claude Code has built-in git support, so you don't need to leave the conversation to use it.

**If BYOP and the project already has git history:** Skip `git init` — it's already done. Also show them `git -C "<project-path>" log --oneline -5` and `git -C "<project-path>" diff --stat`, to teach how Claude Code integrates with existing git history.

**If BYOP**, check if there is something to commit: run `git -C "<project-path>" status --short -- CLAUDE.md` (if the file is `.claude/CLAUDE.md`, use that path here and in the commit commands of 6.5 and 6.8). If it prints nothing (the file did not change, or Git ignores it) or fails (no Git repository), do not force a commit: say why there is no commit, and continue to Step 6.6.

Before committing, check that git knows who the user is:

- Run `git -C "<project-path>" config user.name` and `git -C "<project-path>" config user.email`
- If either is empty, print the following exactly: "Git stores your name and email in every commit. If you push the repository, other people can see them. If you type them here, they also go to Anthropic as part of this conversation. To avoid that, run the two `git config` commands in your own terminal."
- Show the two commands with the real project path, and ask in a normal message whether they run them in their own terminal or type their name and email here: `git -C "<project-path>" config user.name "Their Name"` and `git -C "<project-path>" config user.email "their@email.com"`
- If they type them here, run the two commands. If they use their own terminal, wait until they are done, then run the check again

Then make the commit. Never use `git add -A` here: it can commit files such as `.env`.

**For tutorial projects**, show the new files, then add the listed files by name. Leave out a file that holds secrets:

```
git -C "<project-path>" status --short -uall
git -C "<project-path>" add CLAUDE.md .gitignore <other listed files>
git -C "<project-path>" commit -m "Initial project setup with CLAUDE.md"
```

**For BYOP**, commit only CLAUDE.md. The path after `--` keeps other files that the user already staged out of this commit:

```
git -C "<project-path>" add CLAUDE.md && git -C "<project-path>" commit -m "Add CLAUDE.md for Claude Code" -- CLAUDE.md
```

After committing, list the files that were tracked (e.g., for Canvas: `index.html`, `styles/main.css`, `scripts/main.js`, `.gitignore`, `CLAUDE.md`) so the user sees exactly what's in their first save point.

Print the following exactly as written (do NOT use blockquote formatting — output as normal text):

What you just did — make a change, verify it works, commit — is the **edit, check, commit** loop. It's the rhythm you'll use in every module. Make a change, verify it works, save a checkpoint. That way you can always roll back if something breaks.

And here's a bonus: if Claude ever makes a change you don't like, clear the input box and press `Esc` twice (or type `/rewind`). That opens the rewind menu: choose the prompt you want to go back to, then **Restore code**. It does not restore files that only a shell command changed — use Git for those.

End with something like: "Your first commit is done — you've got a save point. Say **"show me"** to learn how to leave a session and come back to it later."

**STOP. Do not continue to 6.6. Wait for the user to respond.**

---

### 6.6 Leaving and Coming Back

Print the following explanation exactly as written (do NOT use blockquote formatting — output as normal text):

You'll close this terminal eventually — maybe to take a break, maybe because your laptop restarts. Here's how to pick up where you left off:

- **`claude -c`** (or `claude --continue`) — reopens your most recent conversation. This is the one you'll use most. Everything is preserved: context, files, history.
- **`claude --resume`** — shows a list of past sessions so you can pick one. Useful when you've had multiple conversations and need a specific one.
- **`/resume`** — does the same thing, but from inside an already-running Claude session. Handy if you started a new session and realize you meant to continue an old one.
- **`/rename`** — gives your current session a name (like "Module 3 hooks"). Named sessions are easier to find later in the `--resume` picker.

One thing to check when you come back: a session that you pick from the list can start in auto mode, so look at the mode indicator and switch to manual mode if necessary. In the terminal, `claude -c --permission-mode manual` continues your last conversation in manual mode.

Try it now: type `/rename` and give this session a name — something like "Module 1 setup" or whatever feels right. You'll see it appear in the session picker next time you use `claude --resume`.

End with something like: "Now you know how to come back. Say **"show me"** to learn the keyboard shortcuts that make Claude Code faster."

**STOP. Do not continue to 6.7. Wait for the user to respond.**

---

### 6.7 Keyboard Shortcuts — Look Them Up Live

Print the following exactly as written (do NOT use blockquote formatting — output as normal text):

Claude Code has keyboard shortcuts that make you faster. Instead of me listing them from memory, let me show you something useful — Claude can search the web for up-to-date information.

**Use the WebSearch tool** to search for the current Claude Code keyboard shortcuts for the user's detected OS. A good query: `"Claude Code keyboard shortcuts [macOS/Windows/Linux]"` (use their actual OS).

Present the results as a clean table, filtered to the shortcuts most relevant for beginners. Organize into three groups and **only show the shortcuts for their OS** (some keys differ between macOS and Windows/Linux):

**Group 1 — Basics:** How to send messages, stop responses, open menus, accept suggestions.

**Group 2 — Working with files:** How to mention files (@), run terminal commands (!).

**Group 3 — Power features:** How to switch modes, undo changes, clear the screen.

After presenting all three groups, suggest they try a few:
- "Type / to see available commands, then close the menu"
- "Type @README and pick the README.md of the course" (the @ list leaves out files that git ignores, so files in `workspace/` do not appear)
- "Try `! git -C "<project-path>" log --oneline` to see your commit" (show the real path)
- "Press the mode-switch shortcut a couple times and watch the indicator at the bottom change, then keep pressing until it shows manual mode again — we'll cover plan mode in detail in Module 2"

**Why teach it this way:** This shows the user that Claude can look things up in real time — they don't need to memorize everything. It also ensures shortcuts are accurate and current, since Claude Code updates frequently.

End with something like: "Don't worry about memorizing these — they'll become muscle memory as you use them. Say **"ready"** for one last exercise before we wrap up Module 1."

**STOP. Do not continue to 6.8. Wait for the user to respond.**

---

### 6.8 Practice: Customize CLAUDE.md

Print the following two paragraphs exactly as written (do NOT use blockquote formatting — output as normal text), then use AskUserQuestion:

Right now your CLAUDE.md has the basics — project description, language, build commands. But the real power comes from teaching Claude *your* preferences.

When you add rules like "keep functions short" or "never commit without asking me," Claude reads them in every session and tries to follow them. They are guidance, not a guarantee: for a rule that must hold, use a hook or a permission rule (Modules 5 and 7). Let's add one now — pick an improvement below.

Use AskUserQuestion to let the user pick one improvement:

1. **Add a coding style preference** — "Tells Claude HOW to write code. Example: 'prefer small functions' or 'always add comments to tricky logic'."
2. **Add a 'do not' rule** — "Asks Claude to avoid something. Example: 'never auto-commit without asking'."
3. **Add a project goal** — "Gives Claude the big picture. Example: 'Building toward a portfolio with 5 pages by Module 4'."

After they pick and you apply it, commit. For BYOP, first do the same check as in 6.5 (file path, ignored file, no repository). If there is nothing to commit, say so and go on:

```
git -C "<project-path>" add CLAUDE.md && git -C "<project-path>" commit -m "Customize CLAUDE.md with personal preferences" -- CLAUDE.md
```

Then close the onboarding, in this order:

1. In `CLAUDE.local.md`, keep `Current Module: 1` and set `Current Step: complete`.
2. Delete `.claude/onboarding-state.json`.

Point out: "This is the **edit, check, commit** loop — you'll use it in every module."

End with something like: "That's the core workflow — edit, check, commit. Say **"wrap it up"** and I'll summarize what you learned in Module 1."

**STOP. Do not continue to 6.9. Wait for the user to respond.**

---

### 6.9 Module 1 Complete

Print the following recap exactly as written (do NOT use blockquote formatting — output as normal text):

**Module 1 complete!** Here's what you now know:

- **CLAUDE.md** is Claude's project memory — loaded every session, shapes everything Claude does
- **The memory hierarchy** — shared (CLAUDE.md) vs personal (CLAUDE.local.md), and how they layer
- **Keyboard shortcuts** — navigate files, switch modes, and run commands without leaving Claude
- **Git integration** — commits are save points, and `Esc Esc` with an empty input box opens the rewind menu

When you're ready, say **"next module"** or **"let's do Module 2"**. Next up: **Plan Mode** — you'll design your first real feature and learn how Claude helps you think before you code.

(For you, not for the user: when they say "next module", follow the rule in CLAUDE.md. Module 1 is complete, so set `Current Module: 2` and `Current Step: 2.1`, and render `projects/<name>/modules/02-blueprint.md`. Do not go back to `01-setup.md`.)

## Troubleshooting & Error Recovery

This section covers common problems users may hit during `/start`. When an error occurs, diagnose it, explain what went wrong in plain language, and guide the user to a fix. Never leave the user stuck without a clear next step.

### `/start` interrupted or crashed

If the user ran `/start` before but didn't finish (Ctrl+C, closed terminal, Claude errored out):

1. Check for `.claude/onboarding-state.json` — if it exists with valid data, resume from the saved step (Step 3b handles this automatically).
2. If `CLAUDE.local.md` exists with an "Active Project" section, use the cases in "Order of the Opening". With no state file, they finished `/start` before.
3. If there is no valid state file and no `CLAUDE.local.md`, tell the user: "Looks like your previous session didn't save its progress. No worries — let's start fresh." Then continue with Step 0a.

### Workspace directory already exists

If `workspace/<project>/` already exists when reaching Step 5:

- **If it contains files with git history:** Ask the user — "I see you already have a `<project>` directory with work in it. Want to continue with it, or start fresh?" If they want fresh, rename the old one: `mv workspace/<project> workspace/<project>-backup-$(date +%s)`.
- **If it's empty or has no git history:** Reuse it, and tell the user that you reuse it — run `git -C "workspace/<project>" init` if needed.
- **Never delete existing work without asking.**

### Git not configured

If `git config user.name` or `git config user.email` returns empty in Step 6.5:

- This is handled by Step 6.5, but if git itself isn't installed, tell the user: "Git is required for this course. Install it from [git-scm.com](https://git-scm.com/downloads), restart your terminal, then run `/start` again — I'll pick up where you left off."

### Permission denied errors

- **On Linux/macOS:** If a command fails with "permission denied", explain the error and stop. Never run `sudo`. If admin access is necessary, show the command and ask the user to run it in their own terminal.
- **On Windows:** If a command fails with access errors, suggest running the terminal as Administrator. If they're in VS Code, the integrated terminal inherits VS Code's permissions.
- **File write failures:** If creating files in `workspace/` fails, check directory permissions. The `workspace/` directory should be writable — if it's not, suggest: "Try creating the directory manually and re-run `/start`."

### Tool installation failures

This skill does not install tools (see Phase C). If the user reports that an install failed:

1. Show the manual download URL for the tool
2. Tell the user: "After installing, close Claude Code (`Ctrl+D`), reopen it in manual mode (`claude --permission-mode manual`), and run `/start` again — I'll resume from where you left off."
3. If a non-critical tool is missing, note it and continue.

### Browser won't open (Canvas)

If the browser command fails in Step 5 (common on WSL, headless servers, or remote machines):

- Tell the user the file path and how to open it manually
- For WSL users: "You're running in WSL, which can't open Windows browsers directly. Navigate to `\\wsl$\<distro>\<path>\index.html` in Windows File Explorer, or copy the file to a Windows directory."

### State file issues

- **Corrupt `.claude/onboarding-state.json`:** If JSON parsing fails, tell the user what happened, and continue with the case that fits in "Order of the Opening". If that case is Step 0a, delete the corrupt file first.
- **State file says Step 6 but workspace is missing:** The user may have deleted their workspace. Re-run Step 5 (scaffold) before continuing to Step 6.
- **State file references a different project than expected:** Ask the user: "Your saved progress is for **[project]**, but it looks like something changed. Want to continue with [project], or start over with a different one?"

### Network failures

- **WebSearch fails in Step 6.7:** Fall back to step 1.5 "Keyboard Shortcuts" of `projects/<name>/modules/01-setup.md`. It has a list of the basic shortcuts and a table with more. Read only that step, and build the three groups from it. Tell the user: "I couldn't search the web right now, so these shortcuts come from the course's own Module 1 file. The current list is at https://code.claude.com/docs/en/interactive-mode."

### General recovery principle

**If something goes wrong and you're not sure how to fix it:**

1. Tell the user what happened (no jargon — plain language)
2. Save current progress to `.claude/onboarding-state.json`
3. Suggest: "Close Claude Code (`Ctrl+D`), fix the issue, then reopen it in manual mode (`claude --permission-mode manual`) and run `/start` — your progress is saved."
4. Never silently swallow errors — the user should always know what went wrong and what to do next.

## Important

- Build the project in `workspace/<name>/` inside this repo, unless the user chose BYOP — in that case, the project stays at its external path. The `workspace/` directory is gitignored by cc-self-train.
- Ask what language they want — never assume (except Canvas, which is always HTML/CSS/JS, and BYOP, where the language is auto-detected).
- **OS-aware commands:** Always use the detected OS from Step 1b. Never show commands for all three operating systems — only show the one that matches the user's system. This includes paths (always forward slashes in Bash commands), file-opening commands (`open`/`powershell.exe Invoke-Item`/`xdg-open`), shell syntax, activation scripts, and the Python executable name (`python` vs `python3`).
- Be encouraging. This is their first time with Claude Code for many users.
- If they already have a project in mind that doesn't match the 4 tutorial projects, suggest **BYOP** (option 5) — it lets them learn CC features by applying them to their own codebase.
- **Module completion pattern:** Every module delivery (not just Module 1) must end with a "next module" prompt and a progress update. When delivering Modules 2-10 from `projects/<name>/modules/`, always append after the checkpoint:
  > When you're ready, say **"next module"** or **"let's do Module [N+1]"**. Next up: **[Module N+1 title]** — [one-sentence preview of what they'll learn].
  Then set `Current Step: complete` in CLAUDE.local.md. `Current Module` keeps the number of this module until the next module starts. For Module 10, replace the "next module" prompt with a course completion message.
