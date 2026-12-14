# 2026-12-14 Score a product clip with two models from different vendors, and send only the fixes both name
- Task: a 10–12 s silent product loop for a landing-page hero, showing three editor actions.
- Setup:
  - A worker agent recut the loop. Each round it rendered contact sheets (1 fps, desktop and phone at 340 px) and two page screenshots.
  - Two vision models from different vendors scored the same brief in parallel, on six axes with timestamps: an OpenAI model through the Codex CLI with image inputs, and Gemini through Antigravity.
  - The lead sent the worker only the fixes both scorers named, plus defects the lead saw on the sheets.
- Baseline: round 1 scored 7.3 and about 5.5.
- Evidence: scores by round (scorer A / scorer B):

  | Round | Scorer A | Scorer B | Change in that round |
  |---|---|---|---|
  | 2 | 7.7 | 6.8 | |
  | 3 | 8.3 | 7.3 | |
  | 4 | 8.6 | 8.0 | |
  | 5 | 9.0 | 8.3 | |
  | 6 | 9.1 | 8.7 | |
  | 7 | 9.1 | 8.0 | the scorers asked for opposite zooms |

  - One geometric fix (a selection outline) was reported as done twice before it was checked on an extracted frame. Both scorers kept flagging it until then.
- Failure / limit:
  - One run, one clip.
  - Contact sheets hide motion. Each scorer extracted frames itself to see the seam ghosting.
  - Once the scorers' asks contradict each other, more rounds trade one axis for another.
- Status: hypothesis (one run). Ship when one scorer calls it release quality and the other's remaining asks contradict it. Make the worker verify geometric fixes on an extracted frame before reporting them.
