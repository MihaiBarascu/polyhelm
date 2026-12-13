# 2026-12-13 Run the second-model code review before the long check suite
- Task: a shared CSS and page-generator change (section background rhythm, a photo behind text, a row of three facts) before a staging release.
- Setup: lead=strong model; reviewer=a strong model from the same family run through a different CLI, read-only, over the filtered diff; in parallel a long-context visual model scored 12 screenshots. Unit tests and local captures had already passed.
- Baseline: the lead's self-review and the passing unit tests on the same diff.
- Evidence: the code reviewer returned 10 findings, 8 judged real and fixed before a 30-minute check suite (link colours too dark over a dark scrim, a full-bleed element without a horizontal clip, a scrim weaker than its comment claimed, a 2+1 wrap in mid-width columns, a layout walk that stopped early: plain-neighbour pairs 23 → 15 of 100 pages). The visual model caught a culturally wrong sign in a generated photo (a green cross reads as a pharmacy in France) that no test could. Runs: 1.
- Source: private run log
- Failure / limit: the visual model also reported capture artefacts (a sticky header over an element screenshot, a focused skip link) and environment artefacts (a local e-mail domain) as defects.
- Status: hypothesis (one run).
