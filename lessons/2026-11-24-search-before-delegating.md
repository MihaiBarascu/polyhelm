# 2026-11-24 Search before delegating, or a worker rebuilds what exists
- Task: queueing implementation slices to a cheap coding model
- Setup: lead wrote the slice from the plan without searching code, tests or decision records first
- Baseline: slices where the lead searched first and named the code to reuse
- Evidence: 2 of the slices queued that day duplicated existing work: one rebuilt a feature that already existed and removed a waiting list along the way; one renamed an existing switch (rejected at review). runs: 2 incidents, no measured preflight comparison
- Source: private run log, 24 Nov 2026
- Failure / limit: the worker followed the task text; the gap was in the brief
- Status: hypothesis; added as a known limit to `skills/route-every-task/SKILL.md`
