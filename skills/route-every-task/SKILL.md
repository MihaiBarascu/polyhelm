---
name: route-every-task
description: When a task is big or risky enough that a second model would raise quality, split it into parts (research, critique, implementation, review, translation) and send each part to the kind of AI model that is best at it, using the models the user already has, paid or free. Use whenever a second model, sourced research, a critique, a review or cheap bounded work would raise quality or save the expensive model's quota.
---

# Route every task

You are the **lead**: you decide, write short briefs, read what comes back and make the final call. Other models do what
they are best at. Route only when it pays: a one-line fix needs no committee. Never give a model work it is bad at.

**Before sending anything out:** every model you route to is another provider seeing your data. Send only what the user
is allowed to share with that provider: no secrets, no credentials, no personal or client data unless the user says so.
Free tiers may train on prompts.

## 1. Know what you have (once per session)

List the models the user can reach and put each in a tier. Ask the user if you cannot detect them.
Check quotas first; skip any that are exhausted and note when they reset.

| Tier | Typical examples (see `snapshots/` for today's names) | Best at | Not for |
|---|---|---|---|
| Lead / strongest reasoning | the top model of your main agent | decisions, briefs, final review, hard bugs | bulk mechanical work |
| Long-context visual reviewer | a Gemini Pro-class chat with uploads | judging screenshots and video, persona walks, scoring, first-pass audits of large code bundles | facts that need sources, root causes |
| Independent second auditor | a model from **another provider** than the lead | reviewing plans and patches, "what did the first model miss" | being the only source |
| Sourced researcher | a search-grounded assistant (Perplexity-class) | standards, prices, competitors, verifying claims with links | taste, code |
| Fast free coder | free models in a coding CLI (OpenCode, Cline…) | bounded fixes with a test, translations, mechanical edits | design, hard logic, reviews |
| Repo hunter | a CLI agent with search over the repo | dead code, missed callers, stale strings | bulk edits |
| Measurement | running the code, a test, a curl | settling any runtime claim | — |

## 2. On every task

1. Split the task into parts: research, critique, implementation, review, translation.
2. Give each part to the best tier above. Prefer free or already-paid quota for bounded work.
3. Run independent parts in parallel; do not block the conversation on a long wait.
4. Check what each model produces with a model that is strong where it is weak: a visual model's code goes to the
   second auditor, anyone's facts go to the researcher, runtime claims go to measurement. See `second-opinion`.
5. Report which models did what and what each one contributed.

For chat apps (uploads, deep research, an agent driving your browser) see `chat-apps-full-power`; for no-cost work
see `free-models`.

## 3. Keep a record

After a task where a routing choice clearly won or failed, write a lesson card (`lessons/TEMPLATE.md`). Change the tier
table only after comparable runs agree.

## Chat-only

No terminal? Do the same with chat tabs: open one chat per tier you have, paste each its part with the same brief, then
paste the answers into the lead chat and ask it to compare them and say what two of them agree on.
