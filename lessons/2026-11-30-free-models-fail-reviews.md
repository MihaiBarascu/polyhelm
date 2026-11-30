# 2026-11-30 Free models implement well but do not review
- Task: code review of a diff, and bounded fixes with a test
- Setup: OpenCode with a free DeepSeek Flash model; prompts said "answer from the repo only, no web"
- Baseline: Codex and paid models doing the same reviews
- Evidence: reviews: 3 runs, 0 verdicts (empty output, or it wandered into web fetches); bounded fixes: 2 runs, both merged after the lead's review; runs: 5
- Failure / limit: a pure-text question with no repo work timed out after 10 minutes with no answer
- Status: confirmed for "not for reviews" (3 runs); hypothesis for fixes (2 runs)
