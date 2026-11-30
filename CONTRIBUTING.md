# Contributing

A method changes a skill only with **clear evidence**, which means all of:

- a measured number (time, score, cost, tests passed, findings, runs), not an impression;
- a stated baseline it is compared with;
- a pointer to where it can be checked (a commit, a CI run, a log or report; it may stay private, but must exist);
- a setup another person could repeat.

One model's claim, a taste call, or a single good run is never enough to change a skill.

How:

1. Add a lesson card (`lessons/YYYY-MM-DD-slug.md`, from `lessons/TEMPLATE.md`) with a baseline, a before/after and the
   number of runs.
2. One run is a hypothesis. A skill changes when comparable runs agree, or when a single run shows a clear failure worth
   warning about (mark it as a known limit).
3. Write skills in tiers, not model names; put names in a dated `snapshots/` file.
4. No client data, private URLs, credentials, or scripts that automate a service against its terms.
5. Keep each skill short enough to paste into a chat, and keep its *Chat-only* section working.
