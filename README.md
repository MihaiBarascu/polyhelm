# Polyhelm

Skills that help you get the most out of every AI model you already have, paid or free, by giving each part of a task
to the model that is best at it and having a different model check the result.

No harness or server, and nothing to install beyond your agent. Each skill is a `SKILL.md` file in the open Agent Skills format.
Every method in it was tried on a real product first and kept only if it held up (see `lessons/`).

## Skills

| Skill | Use it when |
|---|---|
| [`route-every-task`](skills/route-every-task/SKILL.md) | before any non-trivial task: split it and send each part to the right kind of model |
| [`free-workers-paid-review`](skills/free-workers-paid-review/SKILL.md) | you want code written by free models without trusting it blindly |
| [`second-opinion`](skills/second-opinion/SKILL.md) | a finding, a fact, a patch or a piece of copy matters enough to check |
| [`visual-rescore`](skills/visual-rescore/SKILL.md) | you are improving how a page or app looks and want a number that moves |

## Install

- **Claude Code**: copy a skill folder into `~/.claude/skills/` (all projects) or `.claude/skills/` (one project).
- **Codex, Gemini CLI / Antigravity, OpenCode, Copilot CLI and other agents that read `SKILL.md`**: put the folders where
  your agent loads skills from (see its docs), or point it at the file in your instructions.
- **A chat app (ChatGPT, Gemini, Claude on the web)**: paste the skill's text at the start of the chat, or upload the file
  and say "follow this". Every skill has a *Chat-only* section for the steps that need no terminal.

## How it stays honest

- Tool names change every few weeks. Skills speak in **tiers** (fast free coder, long-context reviewer, sourced
  researcher…). Today's concrete models live in a dated file under `snapshots/`.
- A method changes a skill only with evidence: a lesson card (`lessons/TEMPLATE.md`) with a baseline, a before/after and
  the number of runs. One good run is a hypothesis, not a rule. See `CONTRIBUTING.md`.
- Use services on your own accounts and within their terms. Polyhelm never asks you to share credentials.

## License

MIT
