# Working on Polyhelm

Read `CONTRIBUTING.md` before changing a skill: it says what evidence a change needs and how to release it.

The rule agents miss most: **a skill change that should reach users needs a version bump** in all five manifests
(see "Releasing" in `CONTRIBUTING.md`). Plugin installs update by version, not by commit, so without the bump they
keep the old skills. Run `python scripts/validate.py` before committing; it fails if the manifest versions differ or `CHANGELOG.md` has no section for that version.
