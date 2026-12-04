---
name: second-opinion
description: Check important findings, facts, patches and copy with a second, independent model before acting on them; facts go to a sourced researcher, code to a reviewer from another provider, runtime claims to measurement. Use when a decision costs real time or money, or when one model sounds sure.
license: MIT
---

# Second opinion

A finding from one model is a lead; it becomes work once a second source confirms it — another model, a cited source, or a test.
Models are often right about *where* to look and wrong about *why*.

## Who checks whom

| Produced by | Checked by |
|---|---|
| any model's facts, numbers, "the standard says" | a sourced researcher, with links |
| a visual / long-context model's code or patch | a reviewer from another provider, given the exact diff |
| any claim about how code behaves at runtime | measurement: a test, a log, a request |
| copy (headlines, buttons, emails) | facts: line by line against the source; tone: the three-way vote below |

## Patterns

- **Patch pipeline:** model A writes a minimal diff plus a test → model B (other provider) reviews the pasted diff → the
  lead applies it, runs the checks and merges. Never apply a model's diff unread.
- **Three-way copy vote:** a blunt critic reviews the live page → two other models each mark every line keep / take /
  rewrite, looking at screenshots of the real page (judging copy without the layout misses tone) → the critic picks the most human
  finalist → apply what two of three agree on.
- **Name check:** before adopting a name, a product or a claim about the market, have one model propose and another
  look for collisions, then verify the survivors yourself (package registry, code host, a web search).

## Known limits

- A reviewer CLI can fail before the model ever reads the diff (a default model the plan rejects, a flag swallowed as
  the prompt). Smoke-test each CLI with a one-line prompt and an explicit model first; current commands are in the
  latest `snapshots/` file.
- Send new untracked files too (`git add -N` before `git diff`), and say what is already measured so the reviewer hunts
  for what the tests cannot see. Reproduce each runtime claim on the old code before fixing it.
- A measurement can be wrong too. Silent fallbacks (another backend, a missing optional native module) change
  behaviour without an error, and side-by-side runs that share a cache, lock or port can push one side into one. Before
  trusting an A/B, compare what each side actually loaded (startup logs), and start them one after the other.
- Tests can miss behaviour that depends on production settings (cookie prefixes, headers, environment flags,
  caching): one cookie-name change passed every test and would have broken saved admin settings in production
  (`lessons/2026-11-24-production-only-cookie.md`). For such changes, read the library code they rely on and check under production-like settings.
- A vulnerability scanner is a claim source too. Before changing code or scheduling downtime for a finding, check the
  affected range in the primary advisory (OSV/GHSA) against the installed version, and check that a newer image or
  package actually exists (`pull`, then compare the digest).
