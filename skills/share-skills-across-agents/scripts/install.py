#!/usr/bin/env python3
"""Link this checkout's skills into agent discovery folders without losing files."""

import argparse
from datetime import datetime, timezone
from pathlib import Path
import sys
import uuid


def install(repo, targets, names=(), backup=False, dry_run=False):
    repo = Path(repo).resolve()
    available = {p.name: p for p in sorted(repo.iterdir())
                 if p.is_dir() and (p / "SKILL.md").is_file()}
    missing = set(names) - available.keys()
    if missing:
        raise ValueError("Unknown skills: " + ", ".join(sorted(missing)))
    selected = {name: available[name] for name in names} if names else available
    if not selected:
        raise ValueError("No skills found in checkout")

    # Preflight all destinations so a conflict does not leave a half-installed set.
    plan = []
    destinations = set()
    for target in targets:
        target = Path(target).expanduser().resolve()
        if target.exists() and not target.is_dir():
            raise ValueError(f"Not a directory: {target}")
        for name, source in selected.items():
            destination = target / name
            if destination in destinations:
                continue
            destinations.add(destination)
            if destination.is_symlink() and destination.resolve() == source:
                continue
            if destination == source or source in destination.parents:
                raise ValueError(f"Destination overlaps source skill: {destination}")
            exists = destination.exists() or destination.is_symlink()
            if exists and not backup:
                raise ValueError(f"Preserving existing {destination}; inspect it, then use --backup if intended")
            plan.append((source, destination, exists))

    for source, destination, exists in plan:
        if dry_run:
            print(f"{'BACKUP + LINK' if exists else 'LINK'} {destination} -> {source}")
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        saved = None
        if exists:
            stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            # Backups live outside skill discovery, so old instructions do not load.
            saved = destination.parent.parent / "skill-backups" / f"{destination.name}-{stamp}-{uuid.uuid4().hex[:8]}"
            saved.parent.mkdir(parents=True, exist_ok=True)
            destination.rename(saved)
            print(f"BACKUP {saved}")
        try:
            destination.symlink_to(source, target_is_directory=True)
        except OSError:
            if saved is not None:
                saved.rename(destination)
            raise
        print(f"LINK {destination} -> {source}")
    if not plan:
        print("All selected skills already linked")
    return len(plan)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=("all", "codex", "claude", "agy"), default="all")
    parser.add_argument("--target", action="append", type=Path,
                        help="Custom skill discovery directory; repeatable, replaces --agent targets")
    parser.add_argument("--skill", action="append", default=[], help="Install only this skill; repeatable")
    parser.add_argument("--backup", action="store_true", help="Back up conflicting entries before linking")
    parser.add_argument("--dry-run", action="store_true", help="Show changes without writing files")
    args = parser.parse_args()
    targets = args.target or [Path.home() / folder for agent, folder in
                             (("codex", ".agents/skills"), ("claude", ".claude/skills"),
                              ("agy", ".gemini/config/skills"))
                             if args.agent in ("all", agent)]
    try:
        install(Path(__file__).resolve().parents[1], targets, args.skill, args.backup, args.dry_run)
    except (OSError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
