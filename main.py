"""Emit the excuse line for the deadline bounty.

Picture an assistant asked where its deadline went. It digs
through its recollections, finds nothing recent, and proudly
offers the nearest thing it has: a date from March 2019,
delivered ahead of schedule. That one sentence is the entry.
"""

from pathlib import Path

LINE = "I searched my memory for the deadline and the nearest match was March 2019, so I delivered that one early."

DESTINATION = Path("/output/entry.txt")


def emit() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    emit()
