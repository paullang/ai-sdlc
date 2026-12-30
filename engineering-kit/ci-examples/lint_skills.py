"""Check that every skill can be loaded, has an owner, and matches the rubric.

Usage:
    python engineering-kit/ci-examples/lint_skills.py

Exit codes:
    0  every skill is valid
    1  at least one skill has a problem
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
RESERVED_WORDS = ("claude", "anthropic")
MAX_DESCRIPTION = 1024
OWNERSHIP_LINES = ("**Owner:**", "**Source of truth:**", "**Last reviewed:**")


def check_skill(folder: Path) -> list[str]:
    path = folder / "SKILL.md"
    if not path.is_file():
        return ["has no SKILL.md file"]
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return ["must start with frontmatter between two lines of ---"]
    try:
        fields = yaml.safe_load(match.group(1))
    except yaml.YAMLError as error:
        return [f"has frontmatter that is not valid YAML: {error}"]
    if not isinstance(fields, dict):
        return ["has no fields in its frontmatter"]

    problems = []
    name = fields.get("name")
    if name != folder.name:
        problems.append(f"has the name '{name}', which does not match its folder")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", str(name)):
        problems.append("needs a name of up to 64 lowercase letters, numbers or hyphens")
    if any(word in str(name) for word in RESERVED_WORDS):
        problems.append(f"has a reserved word in its name: {' or '.join(RESERVED_WORDS)}")

    description = fields.get("description")
    if not isinstance(description, str) or not description.strip():
        problems.append("needs a description that says when to use it")
    elif len(description) > MAX_DESCRIPTION:
        problems.append(f"has a description longer than {MAX_DESCRIPTION} characters")

    _, _, ownership = text.partition("\n## Ownership\n")
    for line in OWNERSHIP_LINES:
        if line not in ownership:
            problems.append(f"needs a {line} line under the heading '## Ownership'")
    return problems


def missing_reviews(skills: set[str]) -> list[str]:
    """Return the reviews that rubric.yaml refers to but that are not in skills/."""
    rubric = yaml.safe_load((ROOT / "context" / "rubric.yaml").read_text(encoding="utf-8"))
    reviews = set(rubric["always_review"])
    for attribute in rubric["considerations"].values():
        reviews.update(attribute["reviews"])
    return sorted(reviews - skills)


def main() -> int:
    folders = sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir())
    problems = [f"{folder.name} {problem}." for folder in folders for problem in check_skill(folder)]
    for review in missing_reviews({folder.name for folder in folders}):
        problems.append(f"context/rubric.yaml refers to {review}, which is not in skills/.")

    for problem in problems:
        print(problem, file=sys.stderr)
    if problems:
        return 1
    print(f"{len(folders)} skills are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
