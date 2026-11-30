---
name: second-opinion
description: Check important findings, facts, patches and copy with a second, independent model before acting on them; facts go to a sourced researcher, code to a reviewer from another provider, runtime claims to measurement. Use when a decision costs real time or money, or when one model sounds sure.
license: MIT
---

# Second opinion

Turn into work only what two independent sources agree on. A finding that one model names is a lead to verify, not a task.
Models are often right about *where* to look and wrong about *why*.

## Who checks whom

| Produced by | Checked by |
|---|---|
| any model's facts, numbers, "the standard says" | a sourced researcher, with links |
| a visual / long-context model's code or patch | a reviewer from another provider, given the exact diff |
| any claim about how code behaves at runtime | measurement: a test, a log, a request |
| copy (headlines, buttons, emails) | the three-way vote below |

## Patterns

- **Patch pipeline:** model A writes a minimal diff plus a test → model B (other provider) reviews the pasted diff → the
  lead applies it, runs the checks and merges. Never apply a model's diff unread.
- **Three-way copy vote:** a blunt critic reviews the live page → two other models each mark every line keep / take /
  rewrite, looking at screenshots of the real page (judging copy without the layout misses tone) → the critic picks the most human
  finalist → apply what two of three agree on.
- **Name check:** before adopting a name, a product or a claim about the market, have one model propose and another
  look for collisions, then verify the survivors yourself (package registry, code host, a web search).

## Chat-only

Paste the same question with the same context into two chats from different providers, then paste both answers into a
third and ask: "where do they agree, where do they disagree, and what would settle each disagreement?"
