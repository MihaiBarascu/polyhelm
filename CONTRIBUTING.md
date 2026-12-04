# Contributing

A method changes a skill only with **clear evidence**, which means all of:

- a measured number (time, score, cost, tests passed, findings, runs), not an impression;
- a stated baseline it is compared with;
- a pointer to where it can be checked, when public (private repo commits/logs may be cited as private);
- a setup another person could repeat.

One model's claim, a taste call, or a single good run is never enough to change a skill.

How:

1. Add a lesson card (`lessons/YYYY-MM-DD-slug.md`, from `lessons/TEMPLATE.md`) with a baseline, a before/after and the
   number of runs.
2. One run is a hypothesis. A skill changes when comparable runs agree, or when a single run shows a clear failure worth
   warning about (mark it as a known limit).
   A new skill may start as **Status: hypothesis** if it links its lesson cards, triggers only when the user explicitly
   asks, and says which of its rules have not run yet. It is promoted or dropped when comparable runs agree.
3. Write skills in tiers, not model names; put names in a dated `snapshots/` file.
4. No client data, private URLs, credentials, or scripts that automate a service against its terms.
5. Keep each skill short; put long reference material in the skill's own folder.
