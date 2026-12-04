# 2026-11-24 A scripted merge gate in front of every worker branch
- Task: merging worker branches into the main branch of one web product
- Setup: one script per branch: commit, merge main in, stop on conflict, type check, whole unit suite (one retry for load-flaky tests on a 2-core host), integration specs of the touched areas, then merge; a scheduled full run on main every night
- Baseline: before the gate, only the unit tests of the touched folders ran
- Evidence: about 120 merges went through the gate in ten days (adoption, not a comparison). On 24 Nov a change in one folder broke a test in another folder that the touched-only run skipped, which is why the whole fast suite now always runs. runs: 1 setup
- Source: private run log, 23 Nov - 2 Dec 2026
- Failure / limit: an independent review (Codex, 4 Dec) found the gate decided pass or fail by parsing test summary lines, so a crash or timeout with no summary could pass; gates must use exit status (the skill `worker-queues` proposes this correction). The corrected gate passed 8 sandbox scenarios with a fake test runner (green, crash with no summary, crash after a named failure, flaky retry passing and failing, conflict with the merge aborted, committed markers, main moved) and went live on 4 Dec; not yet run on real branches
- Status: hypothesis; the cross-folder failure is recorded as a known limit
