# Review URL-origin comparisons with non-HTTP inputs

- **Task** — Review a crawler that accepts links from its test proxy and the site's public origin.
- **Setup** — Use one read-only diagnosis to identify a production-like failure, then review the exact fix with a second model and reproduce each finding.
- **Baseline** — The initial regression passed for both HTTP origins, a foreign host, another port and a mail link.
- **Evidence** — In one review, the reviewer identified a missing scheme check. In Node, `new URL('blob:https://example.test/id').origin` is `https://example.test` and its pathname is `https://example.test/id`. The unguarded filter returned one extra path. Restricting the scheme to HTTP or HTTPS made the expanded test pass.
- **Limit** — One diff. The two reviews had different prompts and provide no relative model ranking.
- **Status** — Hypothesis. On a similar diff, give the reviewer the URL acceptance decision and the existing boundary tests.
