"""Check that no approval record in an intake was changed, removed or left out, and that no draft is included.

Usage:
    python engineering-kit/ci-examples/check_approvals.py --base origin/main

The approval record is score_at_approval and rubric_version_at_approval.
scripts/score.py --approve writes it once. This check compares the working copy
with the base branch, to catch changes that someone made by hand.

Drafts can be shared on their own branch, but the main branch holds only what
the team has submitted or decided. So a file in drafts/ that git tracks is a problem.

Exit codes:
    0  every approval record is intact, and there are no drafts
    1  at least one record has a problem
    2  git could not read the base branch
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from score import APPROVAL_FIELDS, normalize, split_intake  # noqa: E402


def git(*arguments: str) -> str:
    result = subprocess.run(
        ["git", *arguments], cwd=ROOT, capture_output=True, check=True, encoding="utf-8"
    )
    return result.stdout


def read_intake(text: str) -> dict:
    return split_intake(text.removeprefix("\ufeff").replace("\r\n", "\n"))[0]


def approval_record(fields: dict) -> tuple:
    return tuple(fields.get(name) for name in APPROVAL_FIELDS)


def approved_at_base(base: str) -> dict[str, tuple]:
    """Return the approval records on the base branch, by intake ID."""
    records = {}
    # -z keeps file names that contain special characters intact.
    for path in git("ls-tree", "-r", "-z", "--name-only", base, "--", "intents").split("\0"):
        if not path.endswith("/intake.md"):
            continue
        try:
            fields = read_intake(git("show", f"{base}:{path}"))
        except ValueError:
            continue  # It is already broken on the base branch, so it has no usable record.
        if any(value is not None for value in approval_record(fields)):
            records[str(fields.get("id"))] = approval_record(fields)
    return records


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the approval records in intakes.")
    parser.add_argument("--base", default="origin/main", help="branch or commit to compare with")
    args = parser.parse_args()

    try:
        before = approved_at_base(args.base)
        drafts = [path for path in git("ls-files", "-z", "--", "drafts").split("\0") if path]
    except subprocess.CalledProcessError as error:
        print(f"git could not read {args.base}: {error.stderr.strip()}", file=sys.stderr)
        return 2

    problems = [f"{path} is a draft. Move it to intents/ or remove it from this branch." for path in drafts]
    after = {}
    for path in sorted((ROOT / "intents").rglob("intake.md")):
        name = path.relative_to(ROOT).as_posix()
        try:
            fields = read_intake(path.read_text(encoding="utf-8"))
        except ValueError as error:
            problems.append(f"{name}: {error}")
            continue
        record = approval_record(fields)
        after[str(fields.get("id"))] = record
        if normalize(fields.get("status")) == "approved" and None in record:
            problems.append(f"{name} is approved but has no complete approval record. Use score.py --approve.")

    # Compare by ID, so that moving a folder is allowed.
    for intake_id, record in before.items():
        if intake_id not in after:
            problems.append(f"{intake_id} was approved, and its intake is now missing or has another ID.")
        elif after[intake_id] != record:
            problems.append(f"{intake_id} has a changed approval record: {record} became {after[intake_id]}.")

    for problem in problems:
        print(problem, file=sys.stderr)
    if problems:
        return 1
    print(f"{len(before)} approval records are unchanged.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
