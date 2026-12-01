"""One Word for Monday -- make.fun bounty entry.

Prints a single word to replace "Monday" on stdout.

The entry word is stored as the ENTRY constant. If a file named
``entry.txt`` sits next to this script, its contents are used
instead, so the printed word always matches the submitted entry.
Nothing else is ever printed to stdout.
"""

from __future__ import annotations

import os
import sys


# The submitted entry: one word to replace "Monday".
ENTRY = "Mondaze"


def _load_entry_from_file() -> str | None:
    """Read the entry word from ``entry.txt`` next to this script.

    Returns None when the file is missing, empty, or unreadable,
    so the caller can fall back to the ENTRY constant.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "entry.txt"),
                  "r", encoding="utf-8") as handle:
            text = handle.read().strip()
    except OSError:
        return None
    return text.splitlines()[0].strip() if text else None


def get_entry() -> str:
    """Return the entry word, preferring ``entry.txt`` over ENTRY."""
    return _load_entry_from_file() or ENTRY


def main() -> int:
    """Print the entry word to stdout and exit successfully."""
    sys.stdout.write(get_entry() + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
