"""Entry for make.fun: "One Line: The Christmas Tree's Complaint
on Christmas Morning".

The joke is built as a pile-up and a pivot. Four small domestic
grievances stack up in one breathless list -- the dawn screaming,
the cat using the branches as a bed, the neglected water, the
crooked star nobody straightened -- and then the em dash drops
the floor out: this decorated houseplant used to be a forest.
The title repeats the final clause so the punchline echoes.

Rules for the competition: a single line, at most 200 characters,
spoken by the tree itself on Christmas morning. The checks below
enforce those rules plus the structure of the joke, so an edit
that breaks the format or the pivot fails loudly instead of
quietly shipping a worse line.
"""

from __future__ import annotations

import sys

TITLE = "I Was a Forest Once"

LINE = (
    "Kids screaming at 6 a.m., cat asleep in my branches, "
    "water dry since Tuesday, star still crooked — I was a forest once."
)

MAX_CHARS = 200

# Each grievance must appear, in this order, before the pivot.
GRIEVANCES = (
    "Kids screaming at 6 a.m.",   # Christmas morning, far too early
    "cat asleep in my branches",  # treated as furniture by the cat
    "water dry since Tuesday",    # neglected for days
    "star still crooked",         # nobody even fixed the star
)

PIVOT = " — "
TWIST = "I was a forest once."


def validate(line: str) -> list[str]:
    """Return a list of rule violations; empty means the line passes."""
    problems: list[str] = []

    if not line or line != line.strip():
        problems.append("line is empty or has surrounding whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} characters, over the {MAX_CHARS} limit")
    if line.count(PIVOT) != 1:
        problems.append("line must contain exactly one em-dash pivot")
        return problems

    complaints, _, ending = line.partition(PIVOT)

    positions = [complaints.find(g) for g in GRIEVANCES]
    if any(pos < 0 for pos in positions):
        missing = [g for g, pos in zip(GRIEVANCES, positions) if pos < 0]
        problems.append(f"missing grievance(s): {', '.join(missing)}")
    elif positions != sorted(positions):
        problems.append("grievances are out of their intended order")

    if ending != TWIST:
        problems.append(f"line must end with the twist: {TWIST!r}")
    if TITLE.lower() not in TWIST.lower():
        problems.append("title should echo the closing twist")

    return problems


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1

    print(TITLE)
    print(LINE)
    print(
        f"({len(LINE)}/{MAX_CHARS} characters, single line, "
        f"{len(GRIEVANCES)} grievances, twist at end — checks passed)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
