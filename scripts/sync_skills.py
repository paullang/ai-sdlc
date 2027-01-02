"""Copy the skills in skills/ to the folders where AI tools look for them.

Usage:
    python scripts/sync_skills.py                    this repo
    python scripts/sync_skills.py --target ../app    another repo
    python scripts/sync_skills.py --user             your user account (~/.claude/skills)

In a repo, skills go to .claude/skills (Claude Code) and .agents/skills (Codex
and similar tools). With --user, they go to ~/.claude/skills, so every Claude
Code session on this machine gets them.

The script records what it installed in a small manifest file. It updates and
removes only those skills, and it never changes a skill that came from
somewhere else. Always edit skills/, because the next sync overwrites the copies.

Exit codes:
    0  the skills were copied
    1  nothing was copied, and the message explains why
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent / "skills"
MANIFEST = ".ai-sdlc-skills.json"
REPO_DESTINATIONS = (Path(".claude") / "skills", Path(".agents") / "skills")
SKILL_NAME = re.compile(r"[a-z0-9][a-z0-9-]{0,63}")


class SyncError(Exception):
    """A problem that must be fixed before anything is copied."""


def find_skills() -> list[str]:
    folders = sorted(path for path in SOURCE.iterdir() if path.is_dir()) if SOURCE.is_dir() else []
    if not folders:
        raise SyncError(f"No skills found in {SOURCE}.")
    for folder in folders:
        if not SKILL_NAME.fullmatch(folder.name):
            raise SyncError(f"{folder} needs a name made of lowercase letters, numbers and hyphens.")
        if not (folder / "SKILL.md").is_file():
            raise SyncError(f"{folder} has no SKILL.md file.")
    return [folder.name for folder in folders]


def read_manifest(destination: Path) -> set[str]:
    """Return the names of the skills that an earlier sync installed here."""
    path = destination / MANIFEST
    if not path.exists():
        return set()
    try:
        names = json.loads(path.read_text(encoding="utf-8"))["skills"]
        # These names decide which folders get deleted, so accept only plain skill names.
        if not isinstance(names, list) or not all(SKILL_NAME.fullmatch(name) for name in names):
            raise ValueError("unexpected skill names")
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise SyncError(f"Cannot use {path}: {error}. Fix or delete the file, then try again.") from error
    return set(names)


def write_manifest(destination: Path, names: set[str]) -> None:
    content = {"installed_by": "ai-sdlc scripts/sync_skills.py", "skills": sorted(names)}
    # The same line endings on every system, so that git does not report a change on Windows.
    (destination / MANIFEST).write_text(
        json.dumps(content, indent=2) + "\n", encoding="utf-8", newline="\n"
    )


def check_destination(destination: Path, skills: list[str], installed: set[str], force: bool) -> None:
    for name in sorted(installed.union(skills)):
        folder = destination / name
        if folder.is_symlink():
            raise SyncError(f"{folder} is a symlink. Remove it, then try again.")
        if name not in installed and folder.exists() and not force:
            raise SyncError(
                f"{folder} already exists and was not installed by this script. "
                "Rename or remove it, or use --force to replace it."
            )


def sync(destination: Path, skills: list[str], installed: set[str]) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    # List old and new skills first, so an interrupted sync can simply be run again.
    write_manifest(destination, installed.union(skills))
    for name in sorted(installed.union(skills)):
        folder = destination / name
        if folder.exists():
            shutil.rmtree(folder)
        if name in skills:
            shutil.copytree(
                SOURCE / name, folder, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store")
            )
    write_manifest(destination, set(skills))


def main() -> int:
    parser = argparse.ArgumentParser(description="Copy skills/ to the folders AI tools read.")
    place = parser.add_mutually_exclusive_group()
    place.add_argument(
        "--target", type=Path, default=SOURCE.parent, help="repo to copy into (default: this repo)"
    )
    place.add_argument("--user", action="store_true", help="install for your user account")
    parser.add_argument("--dry-run", action="store_true", help="show the changes without making them")
    parser.add_argument(
        "--force", action="store_true", help="replace same-named skills from another source"
    )
    args = parser.parse_args()

    try:
        if args.user:
            destinations = [Path.home() / ".claude" / "skills"]
        elif args.target.is_dir():
            destinations = [args.target.resolve() / path for path in REPO_DESTINATIONS]
        else:
            raise SyncError(f"{args.target} is not a folder.")

        skills = find_skills()
        # Check every destination before changing any of them.
        plans = [(destination, read_manifest(destination)) for destination in destinations]
        for destination, installed in plans:
            check_destination(destination, skills, installed, args.force)
        for destination, installed in plans:
            if not args.dry_run:
                sync(destination, skills, installed)
            verb = "Would copy" if args.dry_run else "Copied"
            print(f"{verb} {len(skills)} skills to {destination}")
            removed = sorted(installed.difference(skills))
            if removed:
                verb = "Would remove" if args.dry_run else "Removed"
                print(f"{verb} skills that are no longer in skills/: {', '.join(removed)}")
    except (SyncError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
