"""Score intakes against the prioritization rubric in context/rubric.yaml.

Usage:
    python scripts/score.py                      rank every open intake in backlog.csv,
                                                 and check that no number is used twice
    python scripts/score.py <intake.md>          check and score one intake
    python scripts/score.py --approve <intake.md>
                                                 approve an intake and record its score

Intakes store attribute values, not scores, so every score comes from the
current rubric. The one exception is the score at approval, which is written
once and never changed.

The script refuses to score an intake that has no business case or no
measurable outcome.

Exit codes:
    0  the command finished
    1  nothing was written, because an intake has a problem
    2  the script could not run (missing file, broken rubric, missing package)
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print(
        "PyYAML is not installed. Run: python -m pip install -r requirements.txt",
        file=sys.stderr,
    )
    sys.exit(2)

ROOT = Path(__file__).resolve().parent.parent
RUBRIC = ROOT / "context" / "rubric.yaml"
INTENTS = ROOT / "intents"
BACKLOG = ROOT / "backlog.csv"
BACKLOG_COLUMNS = ("intake_id", "title", "status", "score", "rubric_version", "file_path")

OPEN_STATUSES = ("submitted", "parked")
CLOSED_STATUSES = ("approved", "declined")
APPROVAL_FIELDS = ("score_at_approval", "rubric_version_at_approval")

MAX_POINTS = 10
WORK_ID = re.compile(r"^id:[ \t]*[\"']?(?:INTAKE|INTENT)-([0-9]+)([A-Z]?)\b", re.MULTILINE)
PERIOD = re.compile(r"[1-9][0-9]* (day|week|month)s?")
CONSIDERATION_VALUES = ("yes", "no", "unknown")
PLACEHOLDERS = {"", "tbd", "todo", "tbc", "n/a", "na", "none", "unknown", "?"}


class SetupError(Exception):
    """The script cannot run, for a reason unrelated to the intake's content."""


def normalize(value: object) -> str:
    """Return a YAML value as comparable text. YAML reads a bare yes or no as a boolean."""
    if value is None:
        return ""
    if isinstance(value, bool):
        return "yes" if value else "no"
    return str(value).strip().lower()


def is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def read_text(path: Path) -> str:
    try:
        # utf-8-sig also accepts files that a Windows editor saved with a byte order mark.
        return path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as error:
        raise SetupError(f"Cannot read {path}: {error}") from error


def load_rubric(path: Path) -> dict:
    try:
        rubric = yaml.safe_load(read_text(path))
    except yaml.YAMLError as error:
        raise SetupError(f"{path} is not valid YAML: {error}") from error

    if not isinstance(rubric, dict):
        raise SetupError(f"{path} is empty or is not a rubric.")
    version = rubric.get("version")
    if not isinstance(version, int) or isinstance(version, bool) or version < 1:
        raise SetupError(f"{path} needs a 'version' that is a whole number, starting at 1.")
    for section, kind in (("scoring", dict), ("bands", list), ("considerations", dict)):
        if not isinstance(rubric.get(section), kind) or not rubric[section]:
            raise SetupError(f"{path} needs a '{section}' section.")

    for name, attribute in rubric["scoring"].items():
        if not isinstance(attribute, dict) or not is_number(attribute.get("weight")):
            raise SetupError(f"{path}: '{name}' needs a numeric weight.")
        if attribute["weight"] < 0:
            raise SetupError(f"{path}: the weight of '{name}' cannot be negative.")
        values = attribute.get("values")
        if not isinstance(values, dict) or not values:
            raise SetupError(f"{path}: '{name}' needs a list of allowed values.")
        for value, points in values.items():
            if not is_number(points) or not 0 <= points <= MAX_POINTS:
                raise SetupError(
                    f"{path}: '{name}: {normalize(value)}' needs points from 0 to {MAX_POINTS}."
                )
        attribute["values"] = {normalize(key): points for key, points in values.items()}

    review_lists = {"always_review": rubric.get("always_review")}
    for name, attribute in rubric["considerations"].items():
        review_lists[name] = attribute.get("reviews") if isinstance(attribute, dict) else None
    for name, reviews in review_lists.items():
        if not isinstance(reviews, list) or not all(isinstance(item, str) for item in reviews):
            raise SetupError(f"{path}: '{name}' needs a list of review skills.")

    total = sum(attribute["weight"] for attribute in rubric["scoring"].values())
    if abs(total - 100) > 0.001:
        raise SetupError(f"{path}: the weights add up to {total:g}, but they must add up to 100.")

    for band in rubric["bands"]:
        if not isinstance(band, dict) or not is_number(band.get("min")) or not band.get("label"):
            raise SetupError(f"{path}: every band needs a numeric 'min' and a 'label'.")
    if min(band["min"] for band in rubric["bands"]) > 0:
        raise SetupError(f"{path}: one band must start at 0, so that every score has a band.")
    return rubric


def split_intake(text: str) -> tuple[dict, str]:
    """Return the frontmatter and the body. Raise ValueError if the frontmatter is unusable."""
    match = re.match(r"---[ \t]*\n(.*?)^---[ \t]*(?:\n|\Z)", text, re.DOTALL | re.MULTILINE)
    if not match:
        raise ValueError("The file must start with frontmatter between two lines of ---.")
    try:
        fields = yaml.safe_load(match.group(1))
    except (yaml.YAMLError, ValueError) as error:
        # PyYAML raises a plain ValueError for a date that does not exist, such as February 31.
        raise ValueError(
            "The frontmatter cannot be read. Put quotes around text that contains a colon, "
            f"and check that every date exists.\n    Details: {error}"
        ) from error
    if not isinstance(fields, dict):
        raise ValueError("The frontmatter has no fields.")
    return fields, text[match.end():]


def section_text(body: str, heading: str) -> str:
    """Return what the author wrote under a level 2 heading, without comments or subheadings."""
    body = re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL)
    pattern = rf"^##[ \t]+{re.escape(heading)}[ \t]*$(.*?)(?=^##[ \t]|\Z)"
    match = re.search(pattern, body, re.DOTALL | re.MULTILINE | re.IGNORECASE)
    if not match:
        return ""
    lines = [line.strip() for line in match.group(1).splitlines()]
    return "\n".join(line for line in lines if line and not line.startswith("#"))


def find_status_problems(fields: dict) -> list[str]:
    allowed = OPEN_STATUSES + CLOSED_STATUSES
    if normalize(fields.get("status")) in allowed:
        return []
    return [f"status must be one of: {', '.join(allowed)}."]


def find_problems(fields: dict, body: str, rubric: dict) -> list[str]:
    problems = find_status_problems(fields)

    for name in ("id", "title"):
        if not normalize(fields.get(name)):
            problems.append(f"{name} is missing.")

    if normalize(section_text(body, "Business case")).rstrip(".") in PLACEHOLDERS:
        problems.append("The 'Business case' section is empty. An intake needs one.")

    if normalize(fields.get("outcome_metric")) in PLACEHOLDERS:
        problems.append("outcome_metric is missing. Name the number that should change.")
    for name in ("outcome_baseline", "outcome_target"):
        if not re.search(r"\d", normalize(fields.get(name))):
            problems.append(f"{name} must contain a number, so that the result can be compared.")
    if not PERIOD.fullmatch(normalize(fields.get("outcome_period"))):
        problems.append(
            "outcome_period must be a length of time after launch, such as 90 days, 12 weeks or 6 months."
        )

    allowed_values = {name: tuple(item["values"]) for name, item in rubric["scoring"].items()}
    allowed_values.update({name: CONSIDERATION_VALUES for name in rubric["considerations"]})
    for name, allowed in allowed_values.items():
        value = normalize(fields.get(name))
        if value not in allowed:
            found = f"'{value}' is not allowed" if value else "is missing"
            problems.append(f"{name} {found}. Use one of: {', '.join(allowed)}.")
    return problems


def calculate_score(fields: dict, rubric: dict) -> float:
    total = sum(
        attribute["weight"] * attribute["values"][normalize(fields[name])] / MAX_POINTS
        for name, attribute in rubric["scoring"].items()
    )
    # One decimal everywhere, so the band and the ranking match the number people see.
    return round(total, 1)


def find_reviews(fields: dict, rubric: dict) -> dict[str, list[str]]:
    """Return each review skill that applies, with the reasons it applies."""
    reviews = {name: ["applies to every spec"] for name in rubric["always_review"]}
    for name, attribute in rubric["considerations"].items():
        answer = normalize(fields[name])
        if answer == "no":
            continue
        for review in attribute["reviews"]:
            reviews.setdefault(review, []).append(f"{name}: {answer}")
    return reviews


def print_score(fields: dict, rubric: dict) -> None:
    print(f"{fields['id']}: {fields['title']}")
    print(f"Rubric version {rubric['version']}\n")

    print(f"{'Attribute':<22}{'Value':<18}{'Points':>8}{'Weight':>8}{'Adds':>8}")
    for name, attribute in rubric["scoring"].items():
        value = normalize(fields[name])
        points = attribute["values"][value]
        adds = attribute["weight"] * points / MAX_POINTS
        print(f"{name:<22}{value:<18}{points:>8g}{attribute['weight']:>8g}{adds:>8.1f}")

    score = calculate_score(fields, rubric)
    band = max(
        (band for band in rubric["bands"] if score >= band["min"]),
        key=lambda band: band["min"],
    )
    print(f"\nScore: {score:.1f} out of 100")
    print(f"Recommendation: {band['label']}. {band.get('advice', '')}".rstrip())
    print("The score is a recommendation. The intake approver makes the decision.")

    print("\nReviews the spec needs:")
    for review, reasons in find_reviews(fields, rubric).items():
        print(f"  {review:<34}{', '.join(reasons)}")


def print_problems(path: Path, problems: list[str]) -> None:
    print(f"{path} has problems to fix first:\n", file=sys.stderr)
    for problem in problems:
        print(f"  - {problem}", file=sys.stderr)
    print(file=sys.stderr)


def score_one(path: Path, rubric: dict) -> int:
    try:
        fields, body = split_intake(read_text(path))
        problems = find_problems(fields, body, rubric)
    except ValueError as error:
        problems = [str(error)]
    if problems:
        print_problems(path, problems)
        return 1
    print_score(fields, rubric)
    return 0


def find_duplicate_numbers() -> list[str]:
    """Return a message for each number that more than one piece of work uses.

    An intake and its intent share a number and a folder. The same number in two folders
    means that two pieces of work claim it, even if one of them is closed.
    """
    folders: dict[tuple[int, str], set[str]] = {}
    for name in ("intake.md", "intent.md"):
        for path in INTENTS.rglob(name):
            match = WORK_ID.search(read_text(path))
            if match:
                key = (int(match.group(1)), match.group(2))
                folders.setdefault(key, set()).add(path.parent.relative_to(ROOT).as_posix())

    next_free = max((number for number, _ in folders), default=0) + 1
    return [
        f"The number {number:03d}{letter} is used in {' and '.join(sorted(used_in))}. "
        f"Keep it for the one that was approved first. The next free number is {next_free:03d}."
        for (number, letter), used_in in sorted(folders.items())
        if len(used_in) > 1
    ]


def write_backlog(rubric: dict) -> int:
    rows = []
    complete = True
    for path in sorted(INTENTS.rglob("intake.md")):
        relative = path.relative_to(ROOT)
        try:
            fields, body = split_intake(read_text(path))
            problems = find_status_problems(fields)
            if not problems:
                if normalize(fields["status"]) not in OPEN_STATUSES:
                    continue  # A closed intake does not have to satisfy the current rubric.
                problems = find_problems(fields, body, rubric)
        except ValueError as error:
            problems = [str(error)]
        if problems:
            print_problems(relative, problems)
            complete = False
            continue
        rows.append(
            {
                "intake_id": str(fields["id"]).strip(),
                "title": str(fields["title"]).strip(),
                "status": normalize(fields["status"]),
                "score": calculate_score(fields, rubric),
                "rubric_version": rubric["version"],
                "file_path": relative.as_posix(),
            }
        )

    for duplicate in find_duplicate_numbers():
        print(f"{duplicate}\n", file=sys.stderr)
        complete = False

    if not complete:
        # A ranking with intakes missing would mislead the people who review it.
        print(f"{BACKLOG.name} was not changed.", file=sys.stderr)
        return 1

    # Break ties by ID, so that the file changes only when the ranking does.
    rows.sort(key=lambda row: (-row["score"], row["intake_id"]))
    with BACKLOG.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=BACKLOG_COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} open intakes to {BACKLOG.name}, using rubric version {rubric['version']}.")
    return 0


def set_field(text: str, name: str, value: object) -> str:
    """Set one frontmatter field, and keep the comment and the line ending after it."""
    end = re.search(r"^---[ \t]*\r?$", text[3:], re.MULTILINE).start() + 3
    pattern = re.compile(rf"^({name}:[^#\r\n]*)(#?)", re.MULTILINE)

    def replace(match: re.Match) -> str:
        line = f"{name}: {value}"
        return line.ljust(len(match.group(1)) - 1) + " #" if match.group(2) else line

    frontmatter, count = pattern.subn(replace, text[:end])
    if count != 1:
        raise ValueError(f"The frontmatter needs exactly one '{name}:' line.")
    return frontmatter + text[end:]


def approve(path: Path, rubric: dict) -> int:
    try:
        fields, body = split_intake(read_text(path))
        already_set = [name for name in APPROVAL_FIELDS if fields.get(name) is not None]
        if already_set:
            raise ValueError(
                f"{' and '.join(already_set)} already set. The approval record is never changed."
            )
        problems = find_problems(fields, body, rubric)
        if problems:
            print_problems(path, problems)
            return 1

        score = calculate_score(fields, rubric)
        changes = {
            "status": "approved",
            "score_at_approval": score,
            "rubric_version_at_approval": rubric["version"],
        }
        # Work on bytes, because reading as text would change Windows line endings.
        text = path.read_bytes().decode("utf-8")
        mark = "\ufeff" if text.startswith("\ufeff") else ""
        text = text[len(mark):]
        for name, value in changes.items():
            text = set_field(text, name, value)
        if split_intake(text.replace("\r\n", "\n"))[0] != {**fields, **changes}:
            raise ValueError("The approval fields could not be updated safely. Check their format.")
    except ValueError as error:
        print_problems(path, [str(error)])
        return 1

    path.write_bytes((mark + text).encode("utf-8"))
    print(f"Approved {fields['id']} with a score of {score:.1f}, using rubric version {rubric['version']}.")
    print("Now run score.py without a path, so that backlog.csv no longer lists this intake.")
    return 0


def main() -> int:
    # Older Windows consoles cannot print every character, and that should not stop the script.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")

    parser = argparse.ArgumentParser(description="Score intakes against context/rubric.yaml.")
    parser.add_argument(
        "intake", type=Path, nargs="?", help="score this intake only, and leave backlog.csv alone"
    )
    parser.add_argument(
        "--approve",
        type=Path,
        metavar="INTAKE",
        help="set the status to approved and record the score, once",
    )
    args = parser.parse_args()
    if args.intake and args.approve:
        parser.error("give one intake, either on its own or after --approve")

    try:
        rubric = load_rubric(RUBRIC)
        if args.approve:
            return approve(args.approve, rubric)
        if args.intake:
            return score_one(args.intake, rubric)
        return write_backlog(rubric)
    except (SetupError, OSError) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
