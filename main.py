#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Entry for the make.fun competition of the same name: one line, at most
200 characters, spoken by the Christmas tree itself on Christmas
morning after a night of holding up ornaments, lights and a star
while everyone else slept.

The line is built the way the brief asks: concrete grievances first
(the 6 a.m. kids, the cat asleep in the branches, the water bowl dry
since Tuesday, the star nobody straightened), then a twist in the
last words that turns the complaint into the laugh.

Running this file prints the line and verifies it against the rules.
Standard library only, no network, deterministic.
"""

TITLE = "I Was a Forest Once"

LINE = (
    "Kids screaming at 6 a.m., cat asleep in my branches, water dry "
    "since Tuesday, star still crooked \u2014 I was a forest once."
)

MAX_CHARS = 200

# The specific details the brief wants a tired tree to name.
GRIEVANCES = ("6 a.m.", "cat", "water dry since Tuesday", "star still crooked")
TWIST = "I was a forest once."


def check(line: str) -> list[str]:
    """Return a list of rule violations; empty means the line is legal."""
    problems = []
    if "\n" in line or "\r" in line:
        problems.append("entry must be a single line")
    if not line or line.strip() != line:
        problems.append("entry must not be blank or padded with spaces")
    if len(line) > MAX_CHARS:
        problems.append(f"entry is {len(line)} characters, limit is {MAX_CHARS}")
    for detail in GRIEVANCES:
        if detail not in line:
            problems.append(f"missing concrete grievance: {detail!r}")
    if not line.endswith(TWIST):
        problems.append("the twist must land in the last words")
    return problems


def main() -> None:
    problems = check(LINE)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        raise SystemExit(1)
    print(LINE)
    words = len(LINE.split())
    print(f"OK: {len(LINE)}/{MAX_CHARS} characters, {words} words, one line, "
          f"{len(GRIEVANCES)} grievances, twist at the end.")


if __name__ == "__main__":
    main()
