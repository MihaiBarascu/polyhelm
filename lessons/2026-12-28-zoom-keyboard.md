# 2026-12-28 Test the same key at two zoom levels
- Task: Review keyboard access in a picture gallery with zoom.
- Setup: Two independent code reviewers read the change after a visual review. One browser driver tested the interaction at two widths.
- Baseline: The existing test confirmed that the enlarged picture was wider than the window and that Escape restored focus. It missed an arrow key that changed pictures while zoomed.
- Evidence: Both reviewers identified the same conflict. After the fix, a browser test at 390 and 1440 pixels verified that the right arrow scrolled a zoomed picture, then changed pictures at normal size while keeping focus. Runs: 1.
- Source: private run log
- Failure / limit: One gallery in one browser engine. A still screenshot cannot show which element consumed a key.
- Status: hypothesis
