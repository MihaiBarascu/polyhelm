# 2026-11-30 A repo hunter finds dead code, a free coder deletes it
- Task: remove unused exports from a large TypeScript codebase
- Setup: Copilot CLI (auto model) hunted read-only; the lead spot-checked; a free model in Cline deleted the confirmed ones and ran type check and unit tests
- Baseline: none (first hunt)
- Evidence: about 40 unused exports found in 3.5 minutes; 14 of 14 spot-checked were real; 27 exports in 29 files deleted with checks passing; runs: 1 hunt, 1 deletion
- Failure / limit: the deletion also removed a test-only helper that guarded a design rule, and left blank lines and stray imports; the lead must read deleted tests
- Status: hypothesis (1 run)
