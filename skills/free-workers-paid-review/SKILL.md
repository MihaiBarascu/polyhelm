---
name: free-workers-paid-review
description: Have free coding models implement bounded changes in parallel on disjoint files, then have a stronger model from a different provider review the diff before anything is merged. Use when a change splits into independent pieces and you want low cost without trusting free output blindly.
license: MIT
---

# Free workers, paid review

Free models are good at bounded work that has a test, and they can run commands in the repo at no cost. They are bad at
design decisions, hard logic and reviews. So they write and someone else checks.

## Steps

1. **Split** the change into pieces that touch **strictly different files**. If two pieces need the same file, give
   them to one worker.
2. **One separate workspace** (a git worktree) for the batch, so the work is easy to review and throw away.
   It is not a sandbox: a CLI agent can still read your home folder unless its tool restricts it. Workers do not
   commit; the lead does.
3. **Brief each worker** with: the files it owns, the behaviour wanted, the test to add or update, the check command to
   run, and "answer from the repo only, no web". Wrap each run in a time limit (e.g. 10 minutes) and low CPU priority.
4. **Run workers in parallel.** While they run, the lead does something else (research, scoring).
5. **Lead reads every diff and `git status`.** Look hardest at deleted tests, deleted helpers, and untracked scratch files
   left behind when a worker hits its time limit: a free model may remove a test that guarded a rule or leave broken debug
   files in the tree.
6. **Run the checks** yourself: type check, lint, the whole fast test suite (a change in one folder can break a test in
   another), the slow tests of the touched areas. Optionally, a script runs them in order and stops on the first
   failure, judged by exit status (see the Polyhelm skill `worker-queues`). Before release, the full suite and the build.
7. **Cross-provider review** of the combined diff by a model from a different provider than the workers. On stateful logic,
   CSS layout interactions, copy generated from data, or security-sensitive diffs, run **two independent paid reviewers from different providers** in
   parallel (each restricted to read-only tools pointing at the diff file): in four comparable runs, the second reviewer
   caught 12 real P2 bugs the first missed, at least one in every run (state mutation before an early return, wrong CSS selector
   targets, a cramped container query, CSS specificity clashes, wrong mobile order, dead attributes). Fix real findings, then merge.

## Running CLIs unattended

- CLIs that keep their state in your home folder ask for permission on every run from another folder. Point their
  state variable (`HOME` for some, `CODEX_HOME` for Codex) at a folder inside the workspace seeded with only the
  auth file and settings, and keep that folder out of git.
- Read only the tail of a worker's output; verbose logs fill the lead's context for nothing.
- Cancelling a run from a non-interactive shell does not prove the worker stopped. Record its process IDs, stop that
  process tree, and check it is gone before retrying in the same workspace. Never run two writers in one workspace.

## Known limits

- Free models rotate and may train on your prompts; do not send secrets or private client data.
- Some CLIs refuse to read outside their workspace (and some do not): put every input the worker needs inside the
  workspace, and keep anything private out of it.
- A free model may stall or return nothing: the time limit is not optional, and an empty answer is a failure, not a pass.
- Passing tests do not check facts. In one bulk run a free model wrote 64 short headings from records that each held a positioning line; every test passed, yet 15 headings made claims the record contradicted or never stated ("electric" on a petrol fleet, "emergency care" on routine dentistry, "same-day", "with warranty"). Give the reviewer each generated line beside its source field and ask it to check every claim; in that run only one of the two reviewers caught them.
