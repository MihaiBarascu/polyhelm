# Review dependency changes with a filtered diff

- **Task** — Review a dependency update and two advisory expiry dates.
- **Setup** — A read-only reviewer received a diff that excluded the lockfile. The prompt described it as the exact diff.
- **Baseline** — Check the full list of changed files, run a frozen install and test the pinned scanner with future and past expiry dates.
- **Evidence** — In one review, both findings failed verification. The lockfile was committed and the frozen install passed. The scanner flagged two advisories with past dates and zero with future dates. The suggested replacement key was deprecated.
- **Source** — Private run log.
- **Limit** — No second run measured the impact of providing the file list.
- **Status** — Hypothesis. Include the full changed file list, explicit exclusions and scanner version in the next dependency review.
