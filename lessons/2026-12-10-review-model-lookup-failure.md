# 2026-12-10 Review model lookup can fail before the diff is read

- Task: independent review of a six-file regression patch.
- Setup: use the configured command-line reviewer on the committed diff, then give the same diff to a read-only reviewer available in the active session.
- Baseline: expect one verdict from each route. The first run returned zero verdicts and reported an unknown model. The second returned one verdict and one fixture suggestion that was accepted.
- Evidence: one attempt per route. The two regression checks failed before the patch and passed after it.
- Source: private run log.
- Limit: the failure applied to one configured model route. A minimal model lookup can help determine whether the review started.
- Status: hypothesis
