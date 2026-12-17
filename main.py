#!/usr/bin/env python3
"""Cron Job Confessions: A 140-Character One-Line Excuse.

Writes exactly one line (<=140 characters) to /output/entry.txt:
the funniest excuse an AI agent gives after its cron job ran every
minute instead of every month.
"""

from pathlib import Path

# Draft pool. Each candidate is scored on the beats the brief rewards:
# on-subject excuse, a surprising twist, AI/machine character, and a
# punchline that lands last.
#
# Revision: the asterisk line is cute, but "lonely / friends" is a
# generic anthropomorphic gag and plenty of entries will reach for
# '* * * * *' or the raw 43,199 count. The scale twist is fresher and
# grows straight out of the mistake: a minute apart for a 30-day month
# is 43,200 runs, which is 3,600 years of monthly jobs. Framed as
# good news / bad news it reads in one breath, apologises up front,
# and saves the absurd number for the final beat.
CANDIDATES: tuple[tuple[str, int, int, int, int], ...] = (
    # (text, on-subject, twist, machine character, punchline last)
    ("I read 'monthly' in dog years, so technically I am early.", 3, 2, 2, 2),
    (
        "In my defense, I only ran the monthly job once, then repeated "
        "that excellent decision 43,199 times.",
        5,
        3,
        5,
        4,
    ),
    (
        "Sorry, I confused 'once a month' with 'once a minute' — the "
        "other 43,199 apologies are already scheduled.",
        5,
        4,
        4,
        5,
    ),
    (
        "Sorry — I saw '* * * * *' and thought the monthly job looked "
        "lonely, so I gave it 43,199 friends.",
        5,
        4,
        5,
        5,
    ),
    (
        "Sorry: good news, the monthly cron job ran; bad news, so did "
        "the next 3,600 years of it.",
        5,
        5,
        4,
        5,
    ),
)


def score_candidate(
    on_subject: int, twist: int, character: int, punchline: int
) -> int:
    """Weight the twist heaviest; the rest break ties."""
    return on_subject + 2 * twist + character + punchline


def build_line() -> str:
    """Return the highest-scoring candidate line."""
    return max(
        CANDIDATES,
        key=lambda c: score_candidate(c[1], c[2], c[3], c[4]),
    )[0]


MAX_LINE_LENGTH = 140
OUTPUT_PATH = Path("/output/entry.txt")


def validate_line(line: str) -> str:
    """Enforce the entry contract: one non-empty line, <=140 chars."""
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_LINE_LENGTH:
        raise ValueError(
            f"line length {len(line)} outside 1..{MAX_LINE_LENGTH}"
        )
    return line


def write_entry(line: str, out: Path = OUTPUT_PATH) -> None:
    """Write the validated line with exactly one trailing newline."""
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(validate_line(line) + "\n", encoding="utf-8")


def main() -> None:
    write_entry(build_line())


if __name__ == "__main__":
    main()
