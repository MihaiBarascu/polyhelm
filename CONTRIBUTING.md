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

Different install types pick up releases in different ways (see below). In Claude Code, `claude plugin update`
compares the manifests' `version` field rather than commits, so commits pushed without a version bump never reach a
Claude Code plugin install: on 6 Dec 2026 such an install was 22 commits behind while reporting "already at the latest
version (0.2.0)". Gemini CLI `github-release` installs look for a published GitHub Release, not just commits.

When a change should reach users (a skill or its files changed, not only a lesson card or a snapshot):

1. Bump `version` in all five manifests, to the same value: `.claude-plugin/plugin.json`,
   `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, `.antigravity-plugin/plugin.json`,
   `gemini-extension.json`. `scripts/validate.py` fails if they differ.
2. In `CHANGELOG.md` ([Keep a Changelog](https://keepachangelog.com/en/1.1.0/)), move the `[Unreleased]` entries
   under `## [X.Y.Z] - YYYY-MM-DD`, grouped as Added / Changed / Fixed / Removed, and update the compare links at the
   bottom. `scripts/validate.py` fails if the manifest version has no such section.
3. Choose the number with [Semantic Versioning](https://semver.org/): patch (0.3.0 → 0.3.1) for edits to existing
   skills; minor (0.3.x → 0.4.0) for a new skill or a changed trigger; removing a skill or any change that breaks how
   someone uses a skill is a major bump from 1.0.0 on, and a minor bump while the version is 0.x.
4. Commit as `Release X.Y.Z`, then tag and publish a GitHub Release (required, not optional — Gemini CLI checks
   releases):
   `git tag -a vX.Y.Z -m "Polyhelm X.Y.Z" && git push origin main vX.Y.Z`, and
   `gh release create vX.Y.Z --title "Polyhelm X.Y.Z" --notes "<that version's CHANGELOG section>"`.

Every change between releases goes under `[Unreleased]` in `CHANGELOG.md`, in the same commit.

How each install picks up a release (verified on 6 Dec 2026):

- **Claude Code plugin**: compares the `version` field. Run `claude plugin marketplace update polyhelm`, then
  `claude plugin update polyhelm@polyhelm`. If the version did not change, only uninstall + install
  (`claude plugin uninstall polyhelm@polyhelm` then `claude plugin install polyhelm@polyhelm`) gets the new commits.
- **Gemini CLI extension** (checked in `@google/gemini-cli` 0.72.0 source): an install of type `github-release` checks
  the latest GitHub Release `tag_name`, so a release must be published with `gh release create`; an install of type
  `git` checks the remote HEAD commit with `git ls-remote`. Update with `gemini extensions update polyhelm`.
- **Antigravity (`agy`)**: the plugin is a git clone in `~/.gemini/config/plugins/polyhelm`, and `agy plugin` has no
  update command (`list`, `import`, `install`, `uninstall`, `enable`, `disable`, `validate`, `link`). Update with
  `git -C ~/.gemini/config/plugins/polyhelm pull --ff-only`, then check `agy plugin list`. On 6 Dec 2026 this clone
  had last been pulled on 2 Dec and showed 0.2.0 until pulled by hand.
- **A clone linked with `share-skills-across-agents`**: `git pull`.
