---
name: free-models
description: Find and use free AI models for real work - free models inside coding CLIs (OpenCode, Cline and similar), free tiers of chat apps, and included quotas (Copilot, Antigravity) - with the jobs they do well, the jobs they fail, and the guardrails that make them safe to use. Use when bounded work could run at no cost, or when the paid quota is running out.
license: MIT
---

# Free models that do real work

Free models are good enough for a lot of bounded work, and in a coding CLI they can also run your tests. They fail at
open-ended judgement. Use them on purpose, with guardrails, and have someone stronger check the result.

## Where to find them

- **Coding CLIs with free models:** OpenCode and Cline list free models in their model pickers (often tagged "free").
  The list rotates, so re-check it before each batch instead of trusting a saved name.
- **Included quotas you may already have:** Copilot CLI (a monthly allowance), Antigravity (a weekly allowance across
  several models), the free plans of chat apps.
- **Router free tiers:** some API routers offer a free model pool that picks among currently free models.

## What they do well (seen on real work)

- A bounded fix with a test, in its own workspace: change, add the test, run it and the type check, report.
- Mechanical changes across many files: removing dead exports a hunt has found, renaming, updating strings (mechanical edits, not new wording).
- Repo-wide hunts with search (dead code, missed callers) when the tool can run commands. Then: the lead spot-checks
  a sample of the findings, and a free coder deletes the confirmed ones and runs the checks.

## What they fail at

- **Reviews:** empty answers, loops, or wandering off to the web instead of reading the diff.
- Design decisions, hard logic, and translations that need tone (a chat app does those better).
- Deleting things carefully: a free model may delete a test that guarded a rule along with the dead code.
- Writing copy from data: in one bulk run, 15 of 64 generated headings added plausible claims their source record contradicted or never made, and all tests passed. New wording needs a fact check against the source.

## Guardrails

0. Pass the free model explicitly: with no paid credit, a CLI's paid default model just fails. Some CLIs run
   in an auto-approve mode, so give them their own workspace.
1. A time limit on every run (for example 10 minutes) and low CPU priority; an empty answer is a failure, not a pass.
2. Say "answer from the repo only, no web" and put every input inside the workspace.
3. One workspace per batch; workers never commit; the lead reads every diff, hardest at deleted tests.
4. Free tiers may train on prompts: no secrets, credentials, or client data.
5. A model from another provider reviews the combined diff before merge (see the Polyhelm skill `free-workers-paid-review`).
