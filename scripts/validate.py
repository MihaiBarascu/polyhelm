"""Check every skill: frontmatter present, name matches its folder, description within the spec's limits, links resolve."""
import pathlib, re, sys, json

root = pathlib.Path(__file__).resolve().parent.parent
errors = []
for skill in sorted((root / "skills").glob("*/SKILL.md")):
    text = skill.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{skill}: missing frontmatter"); continue
    fields = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
    name = fields.get("name", "").strip()
    desc = fields.get("description", "").strip()
    if name != skill.parent.name:
        errors.append(f"{skill}: name '{name}' does not match folder '{skill.parent.name}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"{skill}: name must be lowercase letters, digits and hyphens, max 64")
    if not desc or len(desc) > 1024:
        errors.append(f"{skill}: description must be 1-1024 characters")
for md in list(root.glob("*.md")) + list(root.glob("skills/*/SKILL.md")) + list(root.glob("lessons/*.md")):
    for target in re.findall(r"\]\(([^)#]+)\)", md.read_text(encoding="utf-8")):
        if not target.startswith("http") and not (md.parent / target).exists():
            errors.append(f"{md}: broken link {target}")
versions = {}
for manifest in [".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", ".codex-plugin/plugin.json",
                 ".antigravity-plugin/plugin.json", "gemini-extension.json"]:
    try:
        data = json.loads((root / manifest).read_text(encoding="utf-8"))
    except Exception as e:
        errors.append(f"{manifest}: {e}"); continue
    if manifest.endswith("marketplace.json"):
        data = next((p for p in data.get("plugins", []) if p.get("name") == "polyhelm"), {})
    versions[manifest] = data.get("version")
semver = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-[0-9A-Za-z.-]+)?(\+[0-9A-Za-z.-]+)?")
for manifest, v in versions.items():
    if not isinstance(v, str) or not semver.fullmatch(v):
        errors.append(f"{manifest}: version {v!r} is not a Semantic Versioning string like 1.2.3")
if len(set(map(str, versions.values()))) > 1:
    errors.append("manifest versions differ (bump all five together, see CONTRIBUTING.md 'Releasing'): "
                  + ", ".join(f"{m}={v}" for m, v in versions.items()))
elif versions:
    version = next(iter(versions.values()))
    if not re.search(rf"^## \[{re.escape(str(version))}\] - \d{{4}}-\d{{2}}-\d{{2}}$",
                     (root / "CHANGELOG.md").read_text(encoding="utf-8"), re.M):
        errors.append(f"CHANGELOG.md: no '## [{version}] - YYYY-MM-DD' section for the manifest version")
print("\n".join(errors) or "all skills valid")
sys.exit(1 if errors else 0)
