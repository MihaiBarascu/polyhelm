# Changelog

## Unreleased

- Add hypothesis card `lessons/2026-12-04-reviewer-agreement-and-rendered-options.md` (three reviewers on the same sheets, a change made only where two agree; when they disagree, both options are rendered first; a diff review caught 4 P2 bugs the tests missed), and note in `snapshots/2026-12.md` that `gpt-6-astra` works on a ChatGPT-plan Codex as of 4 Dec and that the Gemini 4 CLI quota can run out for days.
- `worker-queues`: the model process keeps the slot lock (closing it would let a second worker take a task the first still writes); the gate may merge with a merge commit when its tree is the tested tree. Cards: replaying the per-attempt completion check found 2 false "done"s in 64; the corrected gate passed 8 sandbox scenarios.
- New skill `worker-queues`: coding workers drain a file queue unattended (atomic claims, a watchdog, one warm resume then a fresh session from the diff, a fixed prompt prefix for caching), and a merge gate that fails closed on exit status. Hypothesis cards `lessons/2026-11-24-file-queue-workers.md` (66 started, 64 done, 1 failed) and `lessons/2026-11-24-scripted-merge-gate.md`.
- `route-every-task`: what the lead keeps, and search before delegating (known limit from `lessons/2026-11-24-search-before-delegating.md`).
- `free-workers-paid-review` step 6: run the whole fast suite, judged by exit status. `second-opinion`: production-only behaviour passes tests. `visual-rescore`: a visual model can misread a component. Cards for both.
- CONTRIBUTING: a new skill may start as a hypothesis when it links its cards, triggers only on request and lists the rules that have not run.
- Add Run 3 round 2 to `lessons/2026-12-02-pre-deploy-security-review.md`: an independent post-deploy verification found 0 regressions; two apparent regressions were a pre-existing bug (reproduced in the old image with the network off) and a test artifact (credentials in the URL made the browser load the UI framework twice).
- `second-opinion` Known limits: a measurement can be wrong too (silent fallbacks, shared cache/lock in side-by-side runs), seen in runs 1 and 3 of `lessons/2026-12-02-pre-deploy-security-review.md`; run 1 round 2 recorded in that card.
- Add Run 3 to `lessons/2026-12-02-pre-deploy-security-review.md`: a whole-stack A/B harness caught 2 regressions, two parallel reviewers (same provider with repo access, other provider with an isolated bundle) found plan and config issues, and measuring a reviewer's "suspected" item found a silent 14x SFTP slowdown.
- Add Run 2 to `lessons/2026-12-02-pre-deploy-security-review.md` (with an A/B harness in place, the reviewers found 3/17 and 0/4 confirmed issues, all of them outside the tests), and note in `snapshots/2026-12.md` that `agy --mode plan -p` returns no review and that `gpt-6-luna` works on a ChatGPT-plan Codex.
- Add hypothesis card `lessons/2026-12-02-pre-deploy-security-review.md` (second provider found 7 real issues, 2 of them security bypasses, after the first found 1 new), a `Known limits` section in `second-opinion` (smoke-test reviewer CLIs; send untracked files; reproduce runtime claims), and `snapshots/2026-12.md` with working Codex/Antigravity review commands.
- Add Runs 7 and 8 (26 total P2/P3 bugs across 8 comparable runs) to `lessons/2026-11-30-dual-provider-diff-review.md`.
- Add Run 6 (19 total P2/P3 bugs across 6 comparable runs) to `lessons/2026-11-30-dual-provider-diff-review.md`.
- Add Run 5 (6 P2/P3 bugs caught) to `lessons/2026-11-30-dual-provider-diff-review.md`, add hypothesis card `lessons/2026-12-01-ultrawide-bleed-and-sheet-scale.md`, and document lightbox-on-upload and downscaled-sheet blind spots in `chat-apps-full-power`.
- Add bulk-copy factual fabrication limit to `free-workers-paid-review` and `free-models` (plus hypothesis card `2026-12-01-bulk-copy-fabrication.md`), and update `free-workers-paid-review` Step 7 to 4 comparable runs (12 P2 bugs caught by second reviewer).
- Promote dual-provider paid diff review and untracked-file checks into `free-workers-paid-review` after 2 comparable runs caught 3 P2 bugs missed by a single reviewer.
- README shows how to connect an agent to your browser's chat apps and how to run free models.

## 0.2.0 (2026-11-30)

- New skill `share-skills-across-agents`, with a tested install script that links one skills repository into every agent.
- Add hypothesis lesson card on dual-provider diff review catching a state-mutation bug missed by a single reviewer.
- CONTRIBUTING defines clear evidence.
- Removed the untested sections for using the skills inside chat apps; the chat-app knowledge stays in `chat-apps-full-power`.

## 0.1.0 (2026-11-30)

- First release: `route-every-task`, `free-workers-paid-review`, `second-opinion`, `visual-rescore`, `chat-apps-full-power`, `free-models`.
- Plugin manifests for Claude Code, Codex, Antigravity and Gemini CLI.
- Eight lesson cards from November 2026 runs, each with its number of runs.
- Install with `npx skills add`, plus a worked example in the README.
