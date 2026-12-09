"""make.fun entry: Small Refactor, 214 Files, One Line.

Writes one single-line commit message to /output/entry.txt.
The joke: deadpan understatement about a "small refactor" that
quietly touched 214 files.
"""

import os

# Revised line after running v1: v1's "tests pass (probably)" ending was
# soft and the line was wordy. This version is shorter, mines the
# "tiny rename vs 214 files" gap harder, and lands on a deadpan
# apology to reviewers instead of hedging about tests.
LINE = "refactor: tiny rename, 214 files, 0 behaviour changes, 1 apology owed to reviewers"


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
