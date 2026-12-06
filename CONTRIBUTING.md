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

## Releasing

Plugin installs update only when the version number changes. Because the manifests set `version`,
`claude plugin update` compares that field, not commits, so commits pushed without a version bump never reach anyone
who installed Polyhelm as a Claude Code plugin: on 6 Dec 2026 such an install was 22 commits behind while reporting
"already at the latest version (0.2.0)". This was seen in Claude Code; other agents' plugin managers were not checked.
A clone linked with `share-skills-across-agents` is not affected: it updates with `git pull`.

When a change should reach users (a skill or its files changed, not only a lesson card or a snapshot):

1. Bump `version` in all five manifests, to the same value: `.claude-plugin/plugin.json`,
   `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, `.antigravity-plugin/plugin.json`,
   `gemini-extension.json`. `scripts/validate.py` fails if they differ.
2. In `CHANGELOG.md` ([Keep a Changelog](https://keepachangelog.com/en/1.1.0/)), move the `[Unreleased]` entries
   under `## [X.Y.Z] - YYYY-MM-DD`, grouped as Added / Changed / Fixed / Removed, and update the compare links at the
   bottom. `scripts/validate.py` fails if the manifest version has no such section.
3. Choose the number with [Semantic Versioning](https://semver.org/): patch (0.3.0 → 0.3.1) for edits to existing
   skills, minor (0.3.x → 0.4.0) for a new or removed skill or a changed trigger. While the version is 0.x, a change
   that breaks how someone uses a skill is also a minor bump.
4. Commit as `Release X.Y.Z`, then tag and publish:
   `git tag -a vX.Y.Z -m "Polyhelm X.Y.Z" && git push origin main vX.Y.Z`, and
   `gh release create vX.Y.Z --title "Polyhelm X.Y.Z" --notes "<that version's CHANGELOG section>"`.

Every change between releases goes under `[Unreleased]` in `CHANGELOG.md`, in the same commit.

To pull an update on a machine: `claude plugin marketplace update polyhelm`, then `claude plugin update polyhelm@polyhelm`.
If the version did not change, the only way to get the new commits is `claude plugin uninstall polyhelm@polyhelm` and
`claude plugin install polyhelm@polyhelm`.
