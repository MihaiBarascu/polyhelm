# 2026-11-24 A visual model misreads what a component is
- Task: live visual critique of a public page from screenshots
- Setup: a long-context visual model scored screenshots and listed blockers
- Baseline: the page's DOM and source
- Evidence: in two reviews the model called a card with a single link "a second form" and asked to remove it; the DOM showed no form. runs: 2 reviews, same model and page
- Source: private run log, 24 Nov 2026
- Failure / limit: the blocker would have become a wrong rule if not checked in the DOM
- Status: hypothesis; recorded as a known limit in `skills/visual-rescore/SKILL.md`
