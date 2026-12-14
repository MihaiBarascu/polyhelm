# 2026-12-14 Typecheck a free worker's branch: its new test can pass on undefined
- Task: bounded fix by a free coding model (theme option inheritance) with a unit test, merged by a lead.
- Setup: lead=paid frontier model, worker=free CLI model in its own worktree, asked to run the unit tests and the typechecker; the lead re-ran only the unit tests before merging.
- Baseline: three other free-worker branches the same day, merged after the lead's typecheck passed.
- Evidence: the merged code read a property that does not exist on the type (8 typecheck errors). The worker's new test compared that property on two objects, so `undefined === undefined` passed and the fix did nothing. Another agent's typecheck on an unrelated branch caught it; the fix moved the value to where consumers read it. Runs: 1.
- Source: private run log
- Failure / limit: unit runners that strip types do not catch it; a test that never reads a real value proves nothing.
- Status: hypothesis
