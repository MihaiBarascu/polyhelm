<p align="center"><img src="assets/logo.svg" width="96" alt=""></p>

# Polyhelm

**Use every AI model you already have, each for what it is best at, and let a different model check the result.**

Most people pick one assistant and ask it everything, while paying for chat apps they barely use and ignoring free models that could do half the work. But a visual model judges a screenshot better than it finds a
root cause. A search-grounded model checks a fact better than it writes code. A free model can make a small, tested fix
at no cost, as long as someone else reviews it. Polyhelm is a set of skills that teaches your agent, or you in a chat
window, to split the work this way and to cross-check what comes back.

It is not a harness or a server and needs no API keys. The skills are plain `SKILL.md` files that work in Claude Code,
Codex, Antigravity, Gemini CLI and other agents, and every skill also has a *Chat-only* section for ChatGPT, Gemini or
Claude on the web.

## How it works

1. **Route.** Before a big or risky task, the agent lists the models you can reach, puts each in a tier (lead, visual
   reviewer, second auditor, sourced researcher, free coder…) and gives each part of the task to the right tier.
2. **Work in parallel.** Free coding models implement small pieces on separate files at the same time; the lead does
   research or scoring meanwhile.
3. **Cross-check.** Code is reviewed by a model from another provider, facts by a model that cites sources, and runtime
   claims by running the code. Only what two independent sources agree on becomes work.
4. **Measure.** Design changes go through a scoring loop with a fixed rubric, so you see a number move, not opinions.
5. **Learn.** When a routing choice clearly wins or fails, a short lesson card records it. Skills change only when
   comparable runs agree.

## Install

### Claude Code

```
/plugin marketplace add MihaiBarascu/polyhelm
/plugin install polyhelm@polyhelm
```

### Antigravity

```
agy plugin install https://github.com/MihaiBarascu/polyhelm
```

### Gemini CLI

```
gemini extensions install https://github.com/MihaiBarascu/polyhelm
```

Gemini CLI loads a short index of the skills and reads each one when it applies.

### Any agent, with the skills CLI

```
npx skills add MihaiBarascu/polyhelm
```

### Codex, OpenCode, Copilot CLI and other agents, by hand

Copy the folders in `skills/` to where your agent loads skills from (its docs say where), or tell it:
`Read and follow https://raw.githubusercontent.com/MihaiBarascu/polyhelm/main/skills/route-every-task/SKILL.md`.

### A chat app (no terminal)

Paste a skill's text at the start of the chat, or upload the file and say "follow this skill". Then follow its
*Chat-only* section.

## Example

> "Make the pricing page clearer." The lead asks the visual reviewer to score phone and desktop screenshots against a
> fixed rubric and name the top three blockers. It sends the one factual blocker ("buyers want to see review dates")
> to the sourced researcher, which confirms it with a source. Two free coders fix two blockers on separate files in
> parallel and run the tests. A model from another provider reviews the diff and catches a missing translation. The lead
> merges, releases, and the visual reviewer rescores: the number moves or the change is reverted.

## What's inside

| Skill | Use it when |
|---|---|
| [`route-every-task`](skills/route-every-task/SKILL.md) | a task is big or risky enough that the right model for each part matters |
| [`free-workers-paid-review`](skills/free-workers-paid-review/SKILL.md) | you want code from free models without trusting it blindly |
| [`second-opinion`](skills/second-opinion/SKILL.md) | a finding, fact, patch or piece of copy matters enough to check |
| [`visual-rescore`](skills/visual-rescore/SKILL.md) | you are improving how something looks and want a score that moves |
| [`chat-apps-full-power`](skills/chat-apps-full-power/SKILL.md) | a chat app (Gemini, ChatGPT, Perplexity, Grok…) would do part of the job better: uploads, deep research, canvas, an agent driving your browser |
| [`free-models`](skills/free-models/SKILL.md) | bounded work could run on free models, or your paid quota is running out |

Also: [`snapshots/`](snapshots/2026-11.md) lists today's models per tier, and [`lessons/`](lessons/) holds the
evidence behind the skills.

## Philosophy

- **Tiers, not brand names.** Models change every few weeks; "a free coder" and "a sourced researcher" do not. Concrete
  names live in a dated snapshot.
- **Evidence over habit.** Every method comes from real work on a product, and each lesson card says how many runs
  back it. One run is a hypothesis; a method is promoted to a rule when comparable runs agree.
- **The lead stays responsible.** Other models write and critique; the lead reads every diff and makes the call.
- **Your data, your accounts.** Route only what you may share with each provider, and use each service within its terms.

## Contributing

Lessons from your own runs are the most valuable contribution. See [CONTRIBUTING.md](CONTRIBUTING.md) and open an issue
with the *Lesson from a real run* template.

## License

MIT, see [LICENSE](LICENSE).
