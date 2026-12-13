# A branch review reads the checkout it starts in

- **Task** — Review a two-line test-runner change: an environment override in a package script.
- **Setup** — A read-only reviewer from another provider received the branch diff but was started in the main checkout, which still held the old files.
- **Baseline** — The test runner's own source sets the environment cap after the one-file-at-a-time option. Timing measured it: the capped run took 120 s for 329 s of test time and had 4 failures. The overridden run took 264 s for 246 s of test time and passed all 861 cases twice.
- **Evidence** — One finding, Low, called the override redundant. It quoted the line as it stood in the starting checkout, not in the branch, and the measurement disproved it.
- **Source** — Private run log.
- **Limit** — One run.
- **Status** — Hypothesis. Start the reviewer in the branch's own worktree, or tell it that the working tree is not the branch under review.
