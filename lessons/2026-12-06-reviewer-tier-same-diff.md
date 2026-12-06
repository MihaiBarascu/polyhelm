# 2026-12-06 The reviewer's model tier decides what a review finds
- Task: diff review before merge (a framework security upgrade plus a new ~70-line link-checking crawler).
- Setup: lead = top model of the main agent; reviewers = one coding CLI with three models of the same provider on the **same prompt and diff**: its small/fast tier, its strong tier (effort high), then its newest strong tier (effort high) on the fixed version.
- Baseline: the small tier, which a stale "only this model works on this account" note had kept pinned for a week.
- Evidence: small tier "No finding." → strong tier 3 real bugs in the crawler (silent success on unreachable sites, an exemption hiding a broken skip link, query strings dropped) → after fixing those, the newest strong tier found 8 more (redirects and `<base>` ignored, a malformed link aborts the run, non-HTML targets reported broken, a page cap hiding unchecked pages behind exit 0) and ran mocked HTTP tests on its own. The fixed crawler then found 12 broken links on a site the first version called clean. Tokens: 12.5k → 37.8k → 48k. runs: 1 per model.
- Source: private run log.
- Failure / limit: model availability on an account changes; a written "X is rejected" goes stale. Smoke-test model IDs with a one-line prompt at the start of each session and pick the strongest that answers.
- Status: hypothesis
