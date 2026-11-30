# 2026-11-30 Free CLIs implement in parallel, a paid model reviews the diff
- Task: one design slice of a web app (offer rows, form preselection, review source labels, a contact form) plus a bug fix
- Setup: lead=Antigravity (Gemini 4 Neon); workers=Cline free + OpenCode free on disjoint files in one worktree, low CPU priority, no commits by workers; review=Codex
- Baseline: earlier slices implemented by a paid lead or paid fast workers
- Evidence: slice merged in about 35 minutes of lead time with $0 implementation cost; the review found one real issue (labels missing in other languages), fixed before merge; runs: 1
- Failure / limit: only the touched tests ran before merge, not the full suite or the build; every worker diff needed the lead's reading
- Status: hypothesis (1 run)
