<p align="center"><img src="assets/logo.svg" width="96" alt=""></p>

# Polyhelm

**Use every AI model you already have, each for what it is best at, and let a different model check the result.**

Most people pick one assistant and ask it everything, while paying for chat apps they barely use and ignoring free models that could do half the work. But a visual model judges a screenshot better than it finds a
root cause. A search-grounded model checks a fact better than it writes code. A free model can make a small, tested fix
at no cost, as long as someone else reviews it. Polyhelm is a set of skills that teaches your agent to split the work this way and to cross-check what comes back.

It is not a harness or a server and needs no API keys. The skills are plain `SKILL.md` files that work in Claude Code,
Codex, Antigravity, Gemini CLI and other agents.

## How it works

1. **Route.** Before a big or risky task, the agent lists the models you can reach, puts each in a tier (lead, visual
   reviewer, second auditor, sourced researcher, free coder…) and gives each part of the task to the right tier.
2. **Work in parallel.** Free coding models implement small pieces on separate files at the same time; the lead does
   research or scoring meanwhile.
3. **Cross-check.** Code is reviewed by a model from another provider (two independent reviewers on risky logic, layout CSS, generated copy, or security-sensitive code), facts by a model that cites sources, and runtime
   claims by running the code. A finding from one model is a lead; it becomes work once a second source confirms it — another model, a cited source, or a test.
4. **Measure.** Design changes go through a scoring loop with a fixed rubric, so progress is a score against a fixed rubric, not an argument repeated every round.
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

### OpenCode, Copilot CLI and other agents, by hand

Copy the folders in `skills/` to where your agent loads skills from (its docs say where), or tell it:
`Read and follow https://raw.githubusercontent.com/MihaiBarascu/polyhelm/main/skills/route-every-task/SKILL.md`.
(Codex also has a plugin manifest at `.codex-plugin/plugin.json`.)

## Use the chat apps you already pay for, from your agent

Your agent can ask Gemini, ChatGPT, Perplexity or Grok directly in **your own signed-in browser**. That way you get
features its own model lacks: uploads (Gemini takes up to 1M tokens), deep research with sources, canvas, and a second model
from another provider. We do it with the DevTools MCP server, which attaches to the Chrome you are already using.

1. In Chrome, open `chrome://inspect/#remote-debugging` and switch remote debugging on.
2. Add the server to your agent, then restart the agent:

   **Claude Code**
   ```
   claude mcp add -s user chrome-devtools -- npx -y chrome-devtools-mcp@latest --autoConnect
   ```

   **Antigravity (agy)**: in `~/.gemini/config/mcp_config.json`
   ```json
   { "mcpServers": { "chrome-devtools": { "command": "npx", "args": ["-y", "chrome-devtools-mcp@latest", "--autoConnect"] } } }
   ```

   **Codex**: in `~/.codex/config.toml`
   ```toml
   [mcp_servers.chrome-devtools]
   command = "npx"
   args = ["-y", "chrome-devtools-mcp@latest", "--autoConnect"]
   ```
3. Ask, for example: *"Upload these screenshots to Gemini with the strongest model and thinking on, score them against
   this rubric, and bring back the top three blockers. Then check its factual claims in Perplexity."*

Rules we learned the hard way:
- **One agent drives the browser at a time.** Agents on the same browser fight over tabs.
- Text fields are filled in one step; rich-text boxes that ignore it are clicked and typed into. Uploads must come from
  inside the agent's workspace.
- A browser extension for your agent (such as Claude in Chrome) is the fallback. It types key by key and can drop
  characters, so fill long text in one step and read it back.
- You sign in, never the agent. **Check each service's terms first**: many forbid automated access, so use this only
  on your own account, where allowed, never at scale. Otherwise submit and copy by hand.

What each app is best at, and which features to switch on: [`chat-apps-full-power`](skills/chat-apps-full-power/SKILL.md).

## Put free models to work

Free models in coding CLIs can make small, tested changes at no cost; a stronger model from another provider reviews
them. Current free model names rotate, so pick one from the tool's own list:

```
opencode models | grep free       # free models end in -free
opencode run -m opencode/<free-model> "Fix X in src/y.ts, add a test, run it. Answer from the repo only, no web."
cline --json -m <free-model> "…"   # pass a free model explicitly: with no credit, the paid default fails
copilot --model auto -p "Find unused exports in this repo; list file:line and the search you ran."
```

Always use a time limit, a separate worktree, and a review before merge — and remember that passing tests check structure, not facts, so generated copy still needs a factual check against its source:
[`free-models`](skills/free-models/SKILL.md), [`free-workers-paid-review`](skills/free-workers-paid-review/SKILL.md).

## Example

> "Make the pricing page clearer." The lead asks the visual reviewer to score phone and desktop screenshots against a
> fixed rubric and name the top three blockers. It sends the one factual blocker ("buyers want to see review dates")
> to the sourced researcher, which confirms it with a source. Two free coders fix two blockers on separate files in
> parallel and run the tests. A model from another provider reviews the diff and catches a missing translation. The lead
> the visual reviewer rescores with the same rubric to see whether the number moved.

## What's inside

| Skill | Use it when |
|---|---|
| [`route-every-task`](skills/route-every-task/SKILL.md) | a task is big or risky enough that the right model for each part matters |
| [`free-workers-paid-review`](skills/free-workers-paid-review/SKILL.md) | you want code from free models without trusting it blindly |
| [`second-opinion`](skills/second-opinion/SKILL.md) | a finding, fact, patch or piece of copy matters enough to check |
| [`visual-rescore`](skills/visual-rescore/SKILL.md) | you are improving how something looks and want a score that moves |
| [`chat-apps-full-power`](skills/chat-apps-full-power/SKILL.md) | a chat app (Gemini, ChatGPT, Perplexity, Grok…) would do part of the job better: uploads, deep research, canvas, an agent driving your browser |
| [`free-models`](skills/free-models/SKILL.md) | bounded work could run on free models, or your paid quota is running out |
| [`worker-queues`](skills/worker-queues/SKILL.md) | you want coding workers to drain a queue unattended, with a scripted merge gate (hypothesis, opt-in) |
| [`share-skills-across-agents`](skills/share-skills-across-agents/SKILL.md) | you run several coding agents and want one copy of your own skills for all of them |

Also: [`snapshots/`](snapshots/) lists dated model names per tier, and [`lessons/`](lessons/) holds the
evidence for the measured claims (other observations are marked as single observations).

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
