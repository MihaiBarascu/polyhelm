# 2026-12-26 Review stateful code after the tests pass, then review the fixes
- Task: pre-launch repair of stateful server code in a web platform: (A) team membership and notification jobs, (B) shop orders and carts, (C) a new subscription feature.
- Setup: lead=strong model; three authors=strong model at high effort, one worktree each, a failing-first test per fix; reviewer=a strong model from another provider, read-only, given the exact diff and a list of what tests cannot see (races, crashes, old records, isolation between customers).
- Baseline: the authors' own checks on the same diffs: new and neighbouring tests, type check and lint, all green.
- Evidence: the reviewer reported 6 (A), 6 (B) and 8 (C) findings; all 20 were judged real by reading the code; those that were fixed got a test where one was possible, 15 were fixed at once and 5 recorded as open. A second review of only the fixes for B and C reported 5 more: 3 were reproduced by tests that failed first and were fixed, 2 were recorded (they matter only in a mode that is switched off, or during a long outage). Two of the 5 came from a library routine the fix had copied. Runs: 3 first reviews, 1 follow-up review.
- Source: private run log
- Cost: each reviewer run took 3 to 5 minutes and 84,000 to 136,000 tokens.
- Failure / limit: one project and one reviewer model, so the counts will differ elsewhere. "Real" means confirmed in code or by a test, not seen by a user. The follow-up review was a single run. No comparison with a reviewer from the authors' own provider was made.
- Status: confirmed for the first review (3 comparable runs); hypothesis for the follow-up review (1 run)
