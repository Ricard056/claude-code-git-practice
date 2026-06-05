# Git Reference Guide — VSCode Edition
**Folder:** `0525_practice_pre_Course`
**Purpose:** Refresh Git fundamentals before Claude Code courses. Theory + step-by-step commands. Keep this open in a split pane while you practice.

---

## Table of Contents
1. [Mental Model — What IS Git?](#1-mental-model--what-is-git)
2. [The Three Areas You Must Know](#2-the-three-areas-you-must-know)
3. [Setup & First-Time Config](#3-setup--first-time-config)
4. [Core Workflow (The Daily Loop)](#4-core-workflow-the-daily-loop)
5. [Branches — The Heart of Git](#5-branches--the-heart-of-git)
6. [Working with GitHub (Remote)](#6-working-with-github-remote)
7. [Undoing Things](#7-undoing-things)
8. [Viewing History & Diffs](#8-viewing-history--diffs)
9. [Git in VSCode — The UI Way](#9-git-in-vscode--the-ui-way)
10. [`.gitignore` — What NOT to Track](#10-gitignore--what-not-to-track)
11. [Practice Exercises](#11-practice-exercises)
12. [Quick Reference Cheatsheet](#12-quick-reference-cheatsheet)

---

## 1. Mental Model — What IS Git?

Git is a **snapshot machine**. Every time you commit, Git takes a snapshot of ALL your tracked files at that moment. It doesn't save "what changed" — it saves "how everything looked."

Think of it like this:
```
Timeline:  A ──► B ──► C ──► D
           │     │     │     │
           snap  snap  snap  snap
           shot  shot  shot  shot
```

Each snapshot (commit) has:
- A unique ID (a hash like `a3f9c2b`)
- A message describing what changed
- A pointer to the previous snapshot (its "parent")
- The author and timestamp

**Why this matters for Claude Code:** Claude Code reads your Git history to understand *context*. A clean, meaningful commit history = Claude Code has better context about your project's intent.

---

## 2. The Three Areas You Must Know

This is the most important concept in Git. Files live in one of three places:

```
┌─────────────────┐   git add    ┌─────────────────┐   git commit   ┌─────────────────┐
│  WORKING TREE   │ ──────────► │  STAGING AREA   │ ─────────────► │   REPOSITORY    │
│  (your files    │             │  (the Index)    │                │  (.git folder)  │
│   on disk)      │             │  "what will go  │                │  "permanent     │
│                 │ ◄────────── │   in next commit│                │   history"      │
└─────────────────┘  git restore└─────────────────┘                └─────────────────┘
```

- **Working Tree** = the actual files you see and edit in VSCode
- **Staging Area** (Index) = a "holding room" — you choose EXACTLY what goes into the next commit
- **Repository** = the `.git` folder — the permanent record, never loses data

**Why the staging area exists:** It lets you make 5 changes but only commit 2 of them. Example: you fixed a bug AND added a new feature. Commit them separately so history is clean.

---

## 3. Setup & First-Time Config

Run these once per machine (already done if VSCode+GitHub is connected):

```bash
# Your identity — appears in every commit
git config --global user.name "Your Name"
git config --global user.email "your@email.com"

# Make 'main' the default branch name (modern standard)
git config --global init.defaultBranch main

# Check your config
git config --list
```

### Initialize a new repo in this folder

```bash
# Navigate to your practice folder first (in terminal)
cd "D:\Users\USER\Downloads\Proj\VSC\20260000_Practice\0525_practice_pre_Course"

# Initialize Git (creates the hidden .git folder)
git init

# Verify it worked
git status
```

---

## 4. Core Workflow (The Daily Loop)

This is what you do every single day:

```
edit files → stage changes → commit → (push to GitHub)
```

### Step-by-step commands

```bash
# 1. See what changed
git status

# 2. See the actual differences (line by line)
git diff                    # unstaged changes
git diff --staged           # staged changes (what will commit)

# 3. Stage files
git add filename.txt        # stage ONE specific file
git add folder/             # stage an entire folder
git add .                   # stage EVERYTHING changed (use carefully)
git add -p                  # interactive: pick WHICH lines to stage (powerful!)

# 4. Commit
git commit -m "Short description of what and why"

# Good commit message format:
# "Fix: corrected voltage formula in P08 worksheet"
# "Add: initial three-phase simulation for P13"
# "Refactor: split helper functions into utils.py"
```

### What makes a good commit message?

| ❌ Bad | ✅ Good |
|--------|---------|
| "fixed stuff" | "Fix: off-by-one error in loop counter" |
| "update" | "Add: input validation for negative voltages" |
| "asdfgh" | "Docs: add step-by-step for P08 AC power section" |
| "wip" | "WIP: partial resonance circuit — saving before refactor" |

**Rule of thumb:** Future-you should be able to read the message and know what changed WITHOUT opening the commit.

---

## 5. Branches — The Heart of Git

A branch is just a **moveable pointer** to a commit. That's it. Lightweight, instant to create.

```
main:     A ──► B ──► C
                       │
feature:               └──► D ──► E  ← (you are here)
```

### Why branches?

- Experiment without breaking `main`
- Work on feature A and bug fix B simultaneously
- Claude Code often creates branches automatically — you need to understand them

### Core branch commands

```bash
# See all branches (* = current)
git branch

# Create a new branch
git branch feature-name

# Switch to a branch
git switch feature-name           # modern syntax (preferred)
git checkout feature-name         # older syntax (still works)

# Create AND switch in one command
git switch -c new-feature         # ← use this one, most common

# Merge a branch INTO your current branch
git switch main                   # first go to main
git merge feature-name            # bring in the feature

# Delete a branch (after merging)
git branch -d feature-name        # safe delete (warns if unmerged)
git branch -D feature-name        # force delete

# See a visual graph of branches
git log --oneline --graph --all
```

### Merge vs Rebase (simplified)

```
MERGE (safe, preserves history):
main:    A──B──C──────M     ← M is the merge commit
              \      /
feature:       D──E──

REBASE (clean, rewrites history):
main:    A──B──C──D'──E'    ← D and E are "replayed" on top of C
```

**Recommendation for now:** Use `merge`. Learn rebase later — it rewrites history, which can cause problems with shared repos.

---

## 6. Working with GitHub (Remote)

Your local repo ↔ GitHub repo. The remote is typically called `origin`.

```bash
# See your remotes
git remote -v

# Connect an existing local repo to GitHub
git remote add origin https://github.com/yourusername/repo-name.git

# Download changes from GitHub (doesn't merge yet)
git fetch origin

# Download AND merge (most common)
git pull origin main

# Upload your commits to GitHub
git push origin main

# Push a new branch to GitHub for the first time
git push -u origin feature-name
# The -u sets "upstream" — after this, just use: git push
```

### Clone an existing GitHub repo

```bash
git clone https://github.com/username/repo-name.git
# This creates a folder, downloads everything, sets up 'origin' automatically
```

### The typical push flow

```bash
git status                    # check what changed
git add .                     # stage
git commit -m "Your message"  # commit locally
git push                      # send to GitHub
```

---

## 7. Undoing Things

Git almost never truly deletes anything. You can almost always recover.

```bash
# Undo changes to a file (BEFORE staging — restore to last commit)
git restore filename.txt

# Unstage a file (keep the changes, just remove from staging)
git restore --staged filename.txt

# Amend the last commit (fix message or add forgotten file)
git add forgotten-file.txt
git commit --amend -m "Corrected message"
# ⚠️ Only do this BEFORE pushing to GitHub

# Undo the last commit BUT keep the changes in working tree
git reset HEAD~1

# Undo the last commit AND discard all changes (nuclear option)
git reset --hard HEAD~1
# ⚠️ This permanently destroys uncommitted work

# Create a new commit that reverses a previous one (safe for shared repos)
git revert abc1234            # abc1234 = the commit hash to undo
```

### Summary table

| Situation | Command |
|-----------|---------|
| Undo unsaved file edit | `git restore filename` |
| Unstage (but keep edit) | `git restore --staged filename` |
| Undo last commit (keep files) | `git reset HEAD~1` |
| Fix last commit message | `git commit --amend` |
| Safely undo a pushed commit | `git revert <hash>` |

---

## 8. Viewing History & Diffs

```bash
# Full log
git log

# Compact one-line log
git log --oneline

# Visual graph (great for seeing branches)
git log --oneline --graph --all

# Show what changed in a specific commit
git show abc1234

# Compare two branches
git diff main..feature-branch

# See who changed each line of a file (blame)
git blame filename.txt
```

---

## 9. Git in VSCode — The UI Way

VSCode has excellent Git integration. You rarely need the terminal for basic operations.

### Source Control Panel (Ctrl+Shift+G)

| UI Element | What it is |
|------------|-----------|
| **Changes** section | Unstaged files (your Working Tree changes) |
| **Staged Changes** section | Files you've added to staging |
| **Message box** | Your commit message — type here then Ctrl+Enter |
| **+** icon next to file | `git add` that file |
| **−** icon next to staged file | `git restore --staged` (unstage) |
| **↩** icon next to file | `git restore` (discard changes) |

### Useful VSCode Git features

- **Inline diff**: Click any changed file → see red/green line diffs
- **Gutter indicators**: Blue/green/red bars on the left margin of the editor
- **GitLens extension**: Shows blame info, commit history per line (highly recommended)
- **Git Graph extension**: Visual branch graph inside VSCode
- **Timeline panel**: Bottom-left, shows file history

### The integrated terminal shortcut

```
Ctrl + `  (backtick) → opens terminal inside VSCode
```

You can mix UI and terminal freely — they're both just talking to the same `.git` folder.

---

## 10. `.gitignore` — What NOT to Track

Create a file named `.gitignore` in your project root. Git will completely ignore those files.

### Example `.gitignore` for Python projects

```gitignore
# Python cache
__pycache__/
*.pyc
*.pyo
.pytest_cache/

# Virtual environments
venv/
.env/
env/

# VS Code settings (optional — some teams commit this)
.vscode/

# Environment variables and secrets — NEVER commit these
.env
*.env
secrets.json
config_local.py

# OS junk
.DS_Store       # macOS
Thumbs.db       # Windows
desktop.ini

# Build outputs
dist/
build/
*.egg-info/

# Jupyter notebooks checkpoints
.ipynb_checkpoints/
```

### Key rule: NEVER commit secrets (API keys, passwords, tokens)
Once something is in Git history, it's very hard to fully remove. Use `.env` files for secrets, and add `.env` to `.gitignore` immediately when you create the project.

---

## 11. Practice Exercises

Work through these in order. Each builds on the previous.

### Exercise 1 — Init and first commit
```bash
# 1. Create a new subfolder inside 0525_practice_pre_Course
mkdir ex01_init
cd ex01_init
git init

# 2. Create a file
echo "# My first repo" > README.md

# 3. Check status (should show README.md as untracked)
git status

# 4. Stage and commit
git add README.md
git commit -m "Init: add README"

# 5. Check log
git log --oneline
```
**Expected:** You see one commit with your message.

---

### Exercise 2 — The three-area workflow
```bash
# 1. Edit README.md — add a line
# 2. Create a second file
echo "x = 5" > script.py

# 3. git status — notice both files show as modified/untracked
git status

# 4. Stage ONLY README.md
git add README.md

# 5. git status again — see the difference between staged and unstaged
git status

# 6. Commit only README (script.py stays unstaged)
git commit -m "Docs: update README with description"

# 7. Now stage and commit script.py separately
git add script.py
git commit -m "Add: initial Python script"

# 8. View log
git log --oneline
```
**Goal:** Understand why the staging area lets you make atomic, focused commits.

---

### Exercise 3 — Branches
```bash
# 1. Start fresh or continue from ex01
git switch -c feature-calculator

# 2. Create a file on this branch
echo "def add(a, b): return a + b" > calculator.py
git add calculator.py
git commit -m "Add: basic calculator function"

# 3. Switch back to main — notice calculator.py DISAPPEARS
git switch main
ls

# 4. Switch back to feature — it's back
git switch feature-calculator
ls

# 5. Merge back to main
git switch main
git merge feature-calculator

# 6. View the graph
git log --oneline --graph --all
```
**Goal:** Viscerally feel that branches are just pointers — the files appear/disappear.

---

### Exercise 4 — Undo practice
```bash
# 1. Edit a file, then decide you don't want the change
echo "bad code!!!" >> calculator.py
git restore calculator.py   # ← should undo the edit

# 2. Stage a file, then unstage it
echo "more stuff" >> calculator.py
git add calculator.py
git restore --staged calculator.py   # ← back to unstaged

# 3. Commit something, then amend the message
git add calculator.py
git commit -m "typo in mesage"
git commit --amend -m "Fix: correct typo in commit message"

# 4. Verify
git log --oneline
```

---

### Exercise 5 — Push to GitHub
```bash
# 1. Create a new repo on github.com (don't initialize with README)
# 2. Connect and push
git remote add origin https://github.com/YOUR_USER/ex01_practice.git
git push -u origin main

# 3. Make a change, commit, push
echo "updated" >> README.md
git add .
git commit -m "Docs: update README"
git push

# 4. Verify on GitHub in browser
```

---

## 12. Quick Reference Cheatsheet

```bash
# ── SETUP ─────────────────────────────────────────────────────
git init                          # Start new repo
git clone <url>                   # Copy existing repo

# ── DAILY LOOP ────────────────────────────────────────────────
git status                        # What changed?
git diff                          # Show line-level changes
git add <file>                    # Stage a file
git add .                         # Stage everything
git commit -m "message"           # Commit staged

# ── BRANCHES ──────────────────────────────────────────────────
git branch                        # List branches
git switch -c <name>              # Create + switch
git switch <name>                 # Switch
git merge <branch>                # Merge into current
git branch -d <name>              # Delete

# ── REMOTE (GITHUB) ───────────────────────────────────────────
git remote -v                     # List remotes
git push origin main              # Upload
git pull origin main              # Download + merge
git fetch origin                  # Download only

# ── UNDO ──────────────────────────────────────────────────────
git restore <file>                # Discard working tree changes
git restore --staged <file>       # Unstage
git reset HEAD~1                  # Undo last commit (keep files)
git revert <hash>                 # Safe undo (creates new commit)

# ── HISTORY ───────────────────────────────────────────────────
git log --oneline                 # Compact log
git log --oneline --graph --all   # Visual branch graph
git show <hash>                   # Details of a commit
git diff main..feature            # Compare branches
```

---

*Last updated: 2026-05-26 | For questions: ask Claude*
