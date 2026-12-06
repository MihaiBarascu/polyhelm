# Working on Polyhelm

Read `CONTRIBUTING.md` before changing a skill: it says what evidence a change needs and how to release it.

The rule agents miss most: **a skill change that should reach users needs a full release** — a version bump in all five
manifests, a pushed tag, and a GitHub Release. Each install type updates differently (Claude Code checks the manifest
version, Gemini CLI checks GitHub Releases or the latest commit, Antigravity needs a `git pull` in its clone); see "Releasing" in `CONTRIBUTING.md`. Run
`python3 scripts/validate.py` before committing; it fails if a manifest version is not valid SemVer, if the five
manifest versions differ, or if `CHANGELOG.md` has no section for that version.
