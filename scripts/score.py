"""Check an intake file and score it against the prioritization rubric.

Usage:
    python scripts/score.py intents/012-invoice-reminders/intake.md

The script refuses to score an intake that has no business case or no
measurable outcome.

Exit codes:
    0  the intake is complete and was scored
    1  the intake is incomplete or has values the rubric does not allow
    2  the script could not run (missing file, broken rubric, missing package)
"""

from __future__ import annotations

import argparse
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

DEFAULT_RUBRIC = Path(__file__).resolve().parent.parent / "context" / "rubric.yaml"
MAX_POINTS = 10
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


def find_problems(fields: dict, body: str, rubric: dict) -> list[str]:
    problems = []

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


def print_score(fields: dict, rubric: dict) -> None:
    print(f"{fields.get('id') or 'Intake'}: {fields.get('title') or '(no title)'}")
    print(f"Rubric version {rubric.get('version', 'not set')}\n")

    print(f"{'Attribute':<22}{'Value':<18}{'Points':>8}{'Weight':>8}{'Adds':>8}")
    score = 0.0
    for name, attribute in rubric["scoring"].items():
        value = normalize(fields[name])
        points = attribute["values"][value]
        adds = attribute["weight"] * points / MAX_POINTS
        score += adds
        print(f"{name:<22}{value:<18}{points:>8g}{attribute['weight']:>8g}{adds:>8.1f}")

    # Compare the rounded score, so that the band always matches the number on screen.
    score = round(score, 1)
    band = max(
        (band for band in rubric["bands"] if score >= band["min"]),
        key=lambda band: band["min"],
    )
    print(f"\nScore: {score:.1f} out of 100")
    print(f"Recommendation: {band['label']}. {band.get('advice', '')}".rstrip())
    print("The score is a recommendation. The intake approver makes the decision.")

    flagged = [
        name if normalize(fields[name]) == "yes" else f"{name} (unknown)"
        for name in rubric["considerations"]
        if normalize(fields[name]) != "no"
    ]
    print(f"\nNeeds review in the spec: {', '.join(flagged) if flagged else 'nothing flagged'}")


def main() -> int:
    # Older Windows consoles cannot print every character, and that should not stop the script.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")

    parser = argparse.ArgumentParser(description="Check and score an intake file.")
    parser.add_argument("intake", type=Path, help="path to the intake file")
    parser.add_argument(
        "--rubric", type=Path, default=DEFAULT_RUBRIC, help="default: context/rubric.yaml"
    )
    args = parser.parse_args()

    try:
        rubric = load_rubric(args.rubric)
        text = read_text(args.intake)
    except SetupError as error:
        print(error, file=sys.stderr)
        return 2

    try:
        fields, body = split_intake(text)
        problems = find_problems(fields, body, rubric)
    except ValueError as error:
        problems = [str(error)]

    if problems:
        print(f"{args.intake} is not ready to score:\n", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    print_score(fields, rubric)
    return 0


if __name__ == "__main__":
    sys.exit(main())
