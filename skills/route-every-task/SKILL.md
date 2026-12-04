---
name: route-every-task
description: When a task is big or risky enough that a second model would raise quality, split it into parts (research, critique, implementation, review) and send each part to the kind of AI model that is best at it, using the models the user already has, paid or free, then cross-check the results. Use when a second model, sourced research, a critique, a review or cheap bounded work would raise quality or save the expensive model's quota.
license: MIT
---

# Route every task

You are the **lead**: you decide, write short briefs, read what comes back and make the final call. Other models do what
they are best at. Route only when it pays: a one-line fix needs no committee. Never give a model work it is bad at.

**Before sending anything out:** every model you route to is another provider seeing your data. Send only what the user
is allowed to share with that provider: no secrets, no credentials, no personal or client data unless the user says so.
Free tiers may train on prompts.

## 1. Know what you have (once per session)

List the models the user can reach and put each in a tier. Ask the user if you cannot detect them. Check what quota is
left and when it resets; when a tool runs out, note it and move that tier's work to the next tool. Never fall back
silently to a more expensive model. Today's concrete names per tier are in the Polyhelm snapshots (https://github.com/MihaiBarascu/polyhelm/tree/main/snapshots).

| Tier | Typical examples | Best at | Not for |
|---|---|---|---|
| Lead / strongest reasoning | the top model of your main agent | decisions, briefs, final review, hard bugs | bulk mechanical work |
| Long-context visual reviewer | a Gemini-class chat with uploads | judging screenshots and video, persona walks, scoring, first-pass audits of large code bundles | facts that need sources, root causes |
| Independent second auditor | a model from **another provider** than the lead | reviewing plans and patches, "what did the first model miss" | being the only source |
| Sourced researcher | a search-grounded assistant (Perplexity-class) | standards, prices, competitors, verifying claims with links | taste, code |
| Blunt critic | a chat model with a blunt style (Grok-class) | tone checks, "does this read human?", tie-break votes | writing copy that must stay factual |
| Fast free coder | free models in a coding CLI (OpenCode, Cline…) | bounded fixes with a test, mechanical edits across files | design, hard logic, reviews, translations that need tone |
| Repo hunter | a CLI agent with search over the repo | dead code, missed callers, stale strings | bulk edits |
| Cheaper subagents | a smaller model of your own agent, each in its own worktree | parallel implementation slices, focused research | final review |
| Measurement | running the code, a test, a request | settling any runtime claim | — |

## 2. When you route

1. Split the task into parts: research, critique, implementation, review, translation.
2. Give each part to the best tier above. Prefer free or already-paid quota for bounded work.
3. Run independent parts in parallel; do not block the conversation on a long wait.
4. Check what each model produces with a model that is strong where it is weak: a visual model's code goes to the
   second auditor, anyone's facts go to the researcher, runtime claims go to measurement (the Polyhelm skill
   `second-opinion`).
5. Report which models did what and what each one contributed.

**What the lead keeps:** decisions about the data model, security, money and releases, the merge itself, and anything
the user must decide. Other models may research options and implement a decision the lead wrote down; they do not make
it. Before delegating implementation, search the code, tests and decision records for what already exists and name it
in the brief: twice in one day a worker rebuilt or renamed something that existed (lesson card
`2026-11-24-search-before-delegating.md`). To keep workers busy unattended, see the Polyhelm skill `worker-queues`.

For chat apps (uploads, deep research, an agent driving your browser) see the Polyhelm skill `chat-apps-full-power`;
for no-cost work, `free-models`.

## 3. What we saw on real work (November 2026, single observations unless backed by a lesson card)

| Tier | Did well | Did badly | So use it for |
|---|---|---|---|
| Long-context visual reviewer | frame-by-frame video critique with timestamps; judging copy with screenshots attached (caught a headline that narrowed the offer) | root causes (missed a caching bug, proposed a wrong fix); its own patches carried real bugs; a few confident false claims | everything visual and the first audit pass; never the only source for code or facts |
| Independent second auditor | pointed at the right area of a caching bug (wrong mechanism; measurement settled it); found missing safeguards; caught a double-counted limit in another model's patch | long answers dropped on a free plan; once dismissed a real bug | patch review, "what did the other model miss" |
| Sourced researcher | corrected other models with sources (a deprecated option, a schema type wrongly called invalid) | cannot confirm undocumented behaviour | fact checks and standards |
| Blunt critic | "does this read human?" on live pages | proposed copy that broke facts | critique and tie-break votes, always filtered |
| Fast free coder | bounded fixes with a test, merged after review; deleted 27 dead exports and ran the checks itself | 3 review attempts, 0 verdicts; deleted a test helper that guarded a rule | bounded implementation; never reviews |
| Repo hunter | found about 40 unused exports; 14 of 14 spot-checked were real, 3.5 minutes | — | hunts, with deletions handed to a free coder |

## 4. Keep a record

After a task where a routing choice clearly won or failed, write a lesson card (template in the Polyhelm lessons,
https://github.com/MihaiBarascu/polyhelm/tree/main/lessons). Change the tier table only after comparable runs agree.
