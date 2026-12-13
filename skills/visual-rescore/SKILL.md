---
name: visual-rescore
description: Improve how a site or app looks in measured rounds - capture screenshots at phone and desktop width, have a long-context visual model score them against a fixed rubric, fix the top problems surgically, release, capture again and rescore. Use for design passes where taste alone would loop forever.
license: MIT
---

# Visual rescore loop

Taste arguments never end; a number that moves does. Keep the reviewer, the rubric and the page set fixed between
rounds so the score means something.

## Steps

1. **Fix the benchmark:** a small set of pages that represent the product (we used 9), each at phone (390 px) and desktop
   (1440 px), light and dark theme if both exist. Put them on contact sheets so one upload covers many pages.
2. **Fix the rubric:** e.g. first impression, hierarchy, trust, clarity of the next action, phone usability, each 0-10,
   plus "top 3 blockers". Save the prompt and reuse it word for word.
3. **Score (round 0)** with the long-context visual model. Ask it to cite the page and region for every blocker.
4. **Check the blockers:** facts behind them (e.g. "users want review dates") go to a sourced researcher; keep the ones a
   second model also names.
5. **Fix surgically:** the smallest change that removes each blocker, in the shared component rather than page by page.
6. **Release, capture again, rescore** with the same model, rubric and pages. Record the average and the per-page scores.
7. Stop when the score plateaus over two rounds; the remaining blockers are usually taste.

## Known limits

- A full-page screenshot can leave lazy images blank. Keep the first view for timing, scroll through the page, check visible images have loaded and capture again before reporting a broken image (see `lessons/2026-12-13-scroll-before-review.md`).

- Visual models praise and punish layout well but miss root causes in code; do not let them write the fix unchecked.
- A visual model can misread what a component is (twice it called a card with one link "a second form"): confirm a
  blocker in the DOM or the code before turning it into a rule (`lessons/2026-11-24-visual-misread-component.md`).
- Large uploads can fail on capacity: split the sheets and ask the model to name the last page it saw.
