#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt naming the better
store of value one year out and the reasoning behind it. Pure standard
library only: no third-party packages, no network access.

The line is not a literal: it is assembled at runtime from named clauses,
each produced by its own small function, so the reasoning stays readable
as data and the entry is built, not pasted.
"""

import os

# ---------------------------------------------------------------------------
# Clause factories: each one returns one fragment of the final line.
# ---------------------------------------------------------------------------

def pick() -> str:
    """The asset named as the better store of value one year out."""
    return "Gold"


def demand_signal() -> str:
    """Why the pick keeps attracting buyers: central-bank demand."""
    return "central banks keep buying"


def rival_weakness() -> str:
    """What the rival just did that a store of value should not do."""
    return "Bitcoin fell 14%"


def durability_reason() -> str:
    """The property that decides the year: no leverage-driven gap down."""
    return "value that can\u2019t gap down on leverage"


def verdict() -> str:
    """The one-year verdict, with its honest upside caveat."""
    return "wins the year, even if it never moons."


# ---------------------------------------------------------------------------
# Assembly: clauses -> one single line, with the gate enforced before write.
# ---------------------------------------------------------------------------

SEPARATORS = {
    "after_pick": ": ",
    "conjunction": " while ",
    "dash": " \u2014 ",
    "space": " ",
}

GATE_MIN = 1
GATE_MAX = 140


def assemble() -> str:
    """Join the clauses into the entry line in argument order."""
    head = pick() + SEPARATORS["after_pick"]
    body = (
        demand_signal()
        + SEPARATORS["conjunction"]
        + rival_weakness()
    )
    tail = (
        durability_reason()
        + SEPARATORS["space"]
        + verdict()
    )
    return head + body + SEPARATORS["dash"] + tail


def validate(line: str) -> str:
    """Collapse whitespace and enforce the entry gate (1-140 chars, 1 line)."""
    line = " ".join(line.split())
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise ValueError(
            f"entry is {len(line)} chars, gate is {GATE_MIN}-{GATE_MAX}"
        )
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def write_entry(line: str) -> None:
    """Write exactly the line to /output/entry.txt, no trailing newline."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


def main() -> None:
    write_entry(validate(assemble()))


if __name__ == "__main__":
    main()
