# 2026-11-30 Dual-provider diff review catches a state-mutation bug a single reviewer missed
- Task: small multi-file feature slice (CSS button upgrade + layout/section composer logic + unit tests) built by two free coding CLIs in parallel
- Setup: lead orchestrated; two free coding CLIs edited disjoint files in one worktree ($0); two paid reviewers from different providers (Codex and Claude Opus medium, read-only) reviewed the exact same commit diff in parallel (~51 s and ~71 s)
- Baseline: a single paid diff reviewer on prior comparable slices
- Evidence:
  - Run 1: the first paid reviewer returned "No actionable finding"; the second paid reviewer caught 1 real P2 state-mutation bug (a mutating pool `take()` ran before an early `return null`, discarding a shared resource before the fallback layout ran) plus 2 test gaps (untested draft mode and overridden fixture count); all 3 fixed and verified green before merge.
  - Run 2: the first paid reviewer caught 1 real low-severity shared-helper regression; the second paid reviewer caught the same issue plus 2 real P2 CSS bugs (an `object-position` rule targeting a wrapper `<span>` instead of `<img>`/`<video>`, and a block-level container query splitting a narrow 8/12 rail into cramped columns); all 3 fixed and verified green before merge.
- Failure / limit: running the second CLI reviewer with an unconstrained plan-mode prompt timed out at 300 s; restricting it to read-only tools and pointing directly at the diff file finished in ~71–75 s
- Status: promoted (2 comparable runs -> `skills/free-workers-paid-review/SKILL.md`)
