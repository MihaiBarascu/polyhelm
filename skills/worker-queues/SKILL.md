---
name: worker-queues
description: Set up or operate a persistent file queue that feeds coding CLI workers unattended for hours or days (task files, a watchdog, resumes, a merge gate that fails closed), with the lead agent deciding, reviewing and merging. Use only when the user explicitly asks to set up or operate such a queue; for a one-off parallel batch use free-workers-paid-review.
license: MIT
---

# Worker queues

When there is more bounded work than one session can supervise, put it in a queue that headless coding CLIs drain while
the lead does the work only it can do. The queue is plain folders and shell.
Status: **hypothesis**, from one setup without a measured baseline. On one private project, 66 queued tasks started over
ten days, 64 ended done, 1 failed, 1 is unaccounted for (`lessons/2026-11-24-file-queue-workers.md`); about 120 merges
went through its gate (`lessons/2026-11-24-scripted-merge-gate.md`). That setup judged its gate by summary lines and
searched earlier output for the completion line. The exit-status gate, the per-attempt completion check, the worktree
lock, staged publishing and the tested-commit merge below are corrections from reviews. On 4 Dec they went live in
that setup; replaying the new completion check on its 64 done tasks found 2 that had not finished. They have not yet
run on new tasks.

## Layout

- `queue/{pending,running,done,failed,hold,out}/` and one `log`. A task is one file with a unique name (`NN-slug.md`;
  name order is priority): header lines (`WORKTREE=`, optional `MODEL=`), then the brief.
- Publish a task by writing it in a staging folder on the **same file system**, then `mv` it into `pending/`. A worker
  claims it with `mv` to `running/` and runs it only if that rename succeeded.
- Two locks: one per worker slot, one per worktree, both held until cleanup ends. Start each worker in its own process
  group (`setsid`). Let the model process inherit the slot lock, so the slot stays busy while it can still write, even
  if the worker loop was killed; close it (`9>&-`) for helpers such as `sleep`, so a leftover one cannot hold it.
- Each worker takes its own slot lock without waiting (`flock -n`) and exits if it is held, so two copies never run
  one slot. A watchdog (cron, every few minutes) starts workers for slots that look free and logs a task whose output has been silent
  longer than your stall limit. A task in `running/` is stale only when its worker and all its children are gone:
  check that under the worktree lock, then move it back to `pending/` or to `failed/` and log it.
- Choose the limits for your machine: concurrency, a load limit for starting a task, `nice`, time per attempt, stall
  time. A budget guard moves `pending/` to `hold/` when the plan's quota is spent; quota waits are bounded separately
  from tries.

## The brief

- Outcome: one line a user would notice.
- Decision: the decision or field names the lead already chose. The worker implements it; it does not choose.
- Owns: the files or module it may change. Two parallel tasks never own the same module.
- Reuse: exact files and symbols. Out of scope: what not to touch. Depends on: tasks that must merge first.
- Done when: observable behaviour. Checks: the commands to run, and which it may skip.
- Keep slices small. A slice that grows past the brief belongs in two tasks.

## Running a task

1. **Fixed rules first, task last.** The prompt starts with a rules block that is byte-identical for every task:
   workspace only, no git writes, check the feature does not exist yet, prove a bug with a failing test, never weaken
   an assertion, write the report, end with the completion line. The worktree and the brief come last. On providers
   with prefix caching this lets the fixed part be reused. In the setup above, about 98% of input tokens were cache
   reads in aggregate; how much of that came from the fixed prefix was not measured.
2. **An attempt is done only when** its process exited successfully, its own output ends with the exact final line
   (e.g. `TASK COMPLETE`), and it wrote its report during this attempt. The report lists what changed, the checks run
   and the checks skipped. The runner archives it out of the worktree. Never search earlier attempts' output for the line.
3. **Retries** (the policy used above): one warm resume in the same session; after that, a fresh session told to start
   from `git status` and `git diff`, keep what is right and finish the rest. A long resumed session looped once. After
   a fixed number of tries, `failed/`. A rate limit (HTTP 429) waits and resumes; it is not a try.
4. Stop a timed-out worker by killing its process group, then check that nothing from that group is left. Never
   `pkill -f` a pattern that also appears in your own shell's command line: it kills that shell.

## The lead

1. **Before queuing, search** code, tests and decision records: is it already built? Name what to reuse.
2. Keep the workers fed, but never invent work to fill a slot. Wait on files (`done/`, `failed/`), not on `pgrep`.
3. Read the report and the risky parts of the diff yourself: access, money, time, concurrency, deleted behaviour.
4. Gate, then have a model from another provider review the exact commit that passed (`free-workers-paid-review`),
   then fast-forward to that commit.
5. Record what landed, what was rejected and why.

## The merge gate (a script that fails closed)

1. Run one merge at a time, manual ones included: take a lock, or refuse to merge when the base moved since the checks
   and run them again.
2. Commit the worker's changes in its branch and merge the main branch in. On a conflict, `git merge --abort`, report
   the files and stop.
3. Scan the result for committed conflict markers (`git grep -n '^<<<<<<< '`: exit 1 means none, above 1 is an error,
   which also stops the gate).
4. Type check. Then the **whole** fast test suite: a change in one folder can break a test in another. Retry only tests
   known to be flaky, once, and keep the first log.
5. The slow tests of every touched area.
6. Pass only if every step's **exit status** was zero and every required step actually ran. Never judge by parsing a
   summary line: a crash or a timeout prints no summary.
7. Put exactly the tested commit on the main branch: fast-forward, or a merge commit made only when the main branch is
   still an ancestor of the tested commit (`git merge-base --is-ancestor`), so its tree is the tested tree. Otherwise
   the main branch moved: run the gate again.

A scheduled full run of every test on the main branch catches what the per-branch gate skipped.

## Known limits

- A worktree isolates git, not the file system: restrict the CLI itself, and give reviewers really read-only access.
- Some worker sandboxes cannot write a worktree's git metadata, so a "merge main" fix-up is the lead's job.
- A branch brought from another machine can carry committed conflict markers; the scan in step 3 catches them.
- Tests can miss behaviour that depends on production settings; see `second-opinion`.
