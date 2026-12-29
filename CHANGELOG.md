# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html). Plugin installs update only when the version changes; see
"Releasing" in [CONTRIBUTING.md](CONTRIBUTING.md).

## [Unreleased]

- Record a single-round hypothesis: fix what two critics both name on a page, then rescore the same sheet.

- Record a trial of checking a preview button’s accessible name after typing.

- Record a single-run hypothesis about testing arrow keys before and after zooming.

- Record a single-run hypothesis: score a product clip with two vision models from different vendors and send only the fixes both name.
- Record a single-run hypothesis: typecheck a free worker's branch, since its new test can pass on undefined.
- Record a single-run hypothesis: run the second-model code review before the long check suite.
- Document how to check for lazy images before scoring full-page screenshots.

### Added

- Record a single-run hypothesis about dependency reviews with filtered diffs.
- Record a single-run hypothesis about branch reviews started in the wrong checkout.

- Record a single-run review lesson about URL origin checks for non-HTTP schemes.

- Record a single-run hypothesis about reviewer model lookup failures and read-only review fallback.

- `lessons/2026-12-06-reviewer-tier-same-diff.md` (hypothesis): on the same diff a CLI reviewer's small tier found nothing, its strong tier 3 bugs and its newest strong tier 8; smoke-test model IDs each session instead of trusting a stale "only X works" note.

### Changed

- `second-opinion`: a "review after green tests" pattern for code that changes money, accounts or jobs, and a matching trigger; evidence in
  `lessons/2026-12-26-review-after-green-tests.md`.

- `CONTRIBUTING.md` ("Releasing"): SemVer 0.x vs 1.0.0+ breaking-change rules, GitHub Release marked required for
  Gemini CLI, and verified update steps for Claude Code, Gemini CLI, Antigravity and linked clones.
- `AGENTS.md`: a release needs the version bump in all five manifests plus a pushed tag and GitHub Release, and each
  install type updates differently.

### Fixed

- `scripts/validate.py`: strict SemVer 2.0.0 regex (ASCII digits only), safe handling of malformed manifest JSON
  structures, exact string version comparison without `str()`, and skipping the `CHANGELOG.md` check when any manifest
  version is invalid.

## [0.3.0] - 2026-12-06

### Added

- New skill `worker-queues` (hypothesis, opt-in): coding workers drain a file queue unattended (atomic claims, a
  watchdog, one warm resume then a fresh session from the diff, a fixed prompt prefix for caching, and the model
  process keeping the slot lock), and a merge gate that fails closed on exit status and allows a merge commit when its
  tree is the tested tree. Hypothesis cards `lessons/2026-11-24-file-queue-workers.md` (66 started, 64 done, 1 failed;
  replaying the per-attempt completion check found 2 false "done"s in 64) and
  `lessons/2026-11-24-scripted-merge-gate.md` (corrected gate passed 8 sandbox scenarios).
- `second-opinion`: a `Known limits` section (smoke-test reviewer CLIs; send untracked files; reproduce runtime
  claims; a measurement can be wrong too, through silent fallbacks or a shared cache/lock in side-by-side runs;
  scanner findings are claims too).
- Hypothesis card `lessons/2026-12-02-pre-deploy-security-review.md`, with Runs 1-4: a second provider found 7 real
  issues, 2 of them security bypasses, after the first found 1 new; with an A/B harness in place the reviewers found
  3/17 and 0/4 confirmed issues, all outside the tests; a whole-stack A/B harness caught 2 regressions and measuring a
  reviewer's "suspected" item found a silent 14x SFTP slowdown; an independent post-deploy verification found 0
  regressions; in Run 4 two providers failed to deliver and a rehearsal caught a bug in the fix.
- Hypothesis card `lessons/2026-12-04-reviewer-agreement-and-rendered-options.md`: three reviewers on the same sheets,
  a change made only where two agree; when they disagree, both options are rendered first; a diff review caught 4 P2
  bugs the tests missed.
- Lesson cards `lessons/2026-12-04-cloud-agent-as-outside-user.md` and
  `lessons/2026-12-04-cloud-agent-executor-not-planner.md`: a chat app's cloud agent as the outside user of a demo, good
  as an executor but not as an idea source.
- Hypothesis cards `lessons/2026-12-01-ultrawide-bleed-and-sheet-scale.md` and
  `lessons/2026-12-01-bulk-copy-fabrication.md`.
- Runs 2-8 of `lessons/2026-11-30-dual-provider-diff-review.md` (26 P2/P3 bugs caught across 8 comparable runs).
- Lesson cards `lessons/2026-11-24-production-only-cookie.md` and `lessons/2026-11-24-visual-misread-component.md`,
  backing the `second-opinion` and `visual-rescore` known limits.
- `snapshots/2026-12.md`: working Codex and Antigravity review commands; `gpt-6-luna` and `gpt-6-astra` work on a
  ChatGPT-plan Codex; `agy --mode plan -p` returns no review; the Gemini 4 CLI quota can run out for days.
- README shows how to connect an agent to your browser's chat apps, how to run free models, how free OpenCode models
  are named, and aligns its overview with the dual-review and generated-copy fact-check rules.
- `AGENTS.md` and `CLAUDE.md` for agents working on this repository, and a "Releasing" section in `CONTRIBUTING.md`.
- `scripts/validate.py` fails when a manifest version is not a SemVer string, when the five manifest versions differ,
  or when `CHANGELOG.md` has no section for that version.

### Changed

- `free-workers-paid-review`: dual-provider paid diff review and untracked-file checks promoted into the skill after
  comparable runs caught P2 bugs a single reviewer missed (Step 7 now cites 4 runs, 12 P2 bugs); step 6 runs the whole
  fast suite, judged by exit status; known limit on factual fabrication in bulk copy (also in `free-models`).
- `second-opinion`: behaviour that only appears in production can pass the tests.
- `visual-rescore`: a visual model can misread a component.
- `chat-apps-full-power`: lightbox-on-upload and downscaled-sheet blind spots.
- `route-every-task`: what the lead keeps, and search before delegating (known limit from
  `lessons/2026-11-24-search-before-delegating.md`).
- `CONTRIBUTING.md`: a new skill may start as a hypothesis when it links its cards, triggers only on request and lists
  the rules that have not run.
- The pull request template asks for a version bump when a skill changed.

### Fixed

- Credibility audit findings across the README, skills and lesson cards.

## [0.2.0] - 2026-11-30

### Added

- New skill `share-skills-across-agents`, with a tested install script that links one skills repository into every
  agent.
- Hypothesis lesson card on dual-provider diff review catching a state-mutation bug missed by a single reviewer.
- `CONTRIBUTING.md` defines clear evidence.

### Removed

- The untested sections for using the skills inside chat apps; the chat-app knowledge stays in
  `chat-apps-full-power`.

## [0.1.0] - 2026-11-30

### Added

- First release: `route-every-task`, `free-workers-paid-review`, `second-opinion`, `visual-rescore`,
  `chat-apps-full-power`, `free-models`.
- Plugin manifests for Claude Code, Codex, Antigravity and Gemini CLI.
- Eight lesson cards from November 2026 runs, each with its number of runs.
- Install with `npx skills add`, plus a worked example in the README.

[Unreleased]: https://github.com/MihaiBarascu/polyhelm/compare/v0.3.0...HEAD
[0.3.0]: https://github.com/MihaiBarascu/polyhelm/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/MihaiBarascu/polyhelm/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/MihaiBarascu/polyhelm/releases/tag/v0.1.0
