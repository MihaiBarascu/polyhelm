# 2026-12-13 Check lazy images before scoring
- Task: compare full-page captures used for visual review.
- Setup: one browser driver, a visual reviewer and two viewport widths on the same page.
- Baseline: take a full-page screenshot 1.7 seconds after the initial document loads.
- Evidence: at 1440 px, six blank cards became six populated cards after scrolling through the page. At 390 px, the fifth card also went from empty to populated. The page code stayed unchanged.
- Source: private run log.
- Failure / limit: the reviewer reported broken images. A second capture after scrolling checks loading but cannot establish how long the first view stayed blank.
- Status: confirmed capture limitation (two widths).
