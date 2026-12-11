"""Restart Required to Update — make.fun entry.

Writes exactly one line: a painfully relatable, brutally honest
'Restart Required to Install Updates' popup, appearing mid-work
with 40 unsaved tabs open. Deterministic, standard library only,
no network. The grader runs this as: python3 -P -s /bot/main.py
with MAKEFUN_OUTPUT_DIR=/output (see the competition requirements).
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs "
    "have already accepted their fate. You have not."
)


def main() -> None:
    # Validation guard: the entry must be exactly one non-blank line
    # of 1-199 characters. This changes nothing about the output;
    # it only fails loudly instead of writing an invalid entry.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line (no newline characters allowed)")
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"LINE must be 1-199 characters long, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("LINE must not be blank or whitespace-only")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
