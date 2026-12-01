# 2026-12-01 Ultrawide overhang and downscaled sheet blind spots in visual rescoring
- Task: multi-round visual rescoring of responsive web pages using 390 px and 1440 px contact sheets
- Setup: 1440 px desktop + 390 px phone captures assembled into scaled contact sheets for a long-context visual model, paired with a live-URL critic and human inspection on a 1920 px monitor
- Baseline: 390 px + 1440 px contact sheets only
- Evidence:
  - Downscaled 720 px crops in the contact sheet caused the visual model to report a 14 px fact line as missing on two pages, while the live-URL critic read those exact lines in the rendered HTML.
  - Human inspection at 1920 px caught a ~320 px asymmetric right-edge image bleed overhang against the centered header and product grid that was invisible in 1440 px captures.
- Source: private run logs (Round 8 rescore)
- Failure / limit: 1440 px contact sheets do not test ultrawide container alignment and can obscure small 14 px UI lines
- Status: hypothesis (1 run); add 1920 px spot checks and live-DOM verification before treating missing-element or alignment claims as complete
