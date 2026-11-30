---
name: share-skills-across-agents
description: Keep one git repository of your own skills and link every skill into each coding agent's discovery folder (Claude Code, Codex, Antigravity and any other folder you name), so an edit made once is seen by every agent on the machine. Use when the user runs more than one coding agent, when skills drift between agents, or when setting up a new machine.
license: MIT
---

# Share skills across agents

If you use several coding agents, copies of the same skill drift apart. Keep **one source**: a git repository with
one folder per skill (each holding a `SKILL.md`), and link those folders into every agent's skill folder. Edit once,
commit once, and every agent reads the same file on its next start.

## Set it up

1. Make (or clone) a repository with your skills at its root: `my-skills/<skill-name>/SKILL.md`.
2. Copy this skill's `scripts/install.py` into `my-skills/scripts/` (and `tests/test_install.py` into `my-skills/tests/`
   if you want its tests).
3. From the repository, preview, then link:

   ```
   python3 scripts/install.py --dry-run
   python3 scripts/install.py
   ```

   By default it links into the folders these agents read for user-wide skills:

   | Agent | Folder |
   |---|---|
   | Claude Code | `~/.claude/skills/` |
   | Codex | `~/.agents/skills/` |
   | Antigravity (agy) | `~/.gemini/config/skills/` |

   Use `--agent claude` (or `codex`, `agy`) for one agent, and `--target <folder>` (repeatable) for any other agent's
   folder; check that agent's docs for the path.
4. Restart each agent; it picks the skills up on the next session.

## What the script guarantees

- It only creates symlinks. It never copies instructions and never edits an agent's settings.
- It checks every destination before changing anything, so a conflict does not leave a half-installed set.
- It never overwrites an existing skill folder or a link to another source; it stops and names it. Inspect it, then
  re-run with `--backup`, which moves the old entry to a `skill-backups/` folder outside skill discovery.
- Running it again changes nothing that is already linked correctly. `--skill <name>` limits it to one skill.

## Habits that keep it working

- Commit and push the skills repository like code; a new machine is one clone plus one install.
- Write skills for every agent: plain Markdown, no tool names that only one agent has, or say which agent each step is for.
- Keep private skills (accounts, paths, clients) in a private repository and public ones in a public one; the same
  script links both.
- When a skill also ships as a plugin (as Polyhelm does), install it one way only, so an agent does not load two copies.
