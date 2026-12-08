#!/usr/bin/env python3
"""Write one short joke about office life to /output/entry.txt.

The joke: a manager praises an employee by saying their work speaks for
itself, and the employee answers that it only ever speaks in meetings
they were not invited to. The setup is a familiar compliment; the punch
turns it into a quiet complaint about being talked about, not talked to.
"""

PARTS = [
    "My manager says my work speaks for itself",
    "too bad it only ever speaks in meetings I'm not invited to.",
]

# The two halves are joined with an em dash so the setup and the punch
# stay one sentence: the dash is the turn, not a full stop.
LINE = " \u2014 ".join(PARTS)


def main():
    if not 1 <= len(LINE) <= 280:
        raise SystemExit("line must be 1-280 characters, got %d" % len(LINE))
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    if LINE != LINE.strip():
        raise SystemExit("line must not have leading or trailing whitespace")
    if "  " in LINE:
        raise SystemExit("line must not contain double spaces")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
