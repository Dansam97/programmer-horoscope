"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes the winning horoscope line to /output/entry.txt.
Standard library only; fully deterministic.
"""

import os

ENTRY = (
    "Mars enters your on-call rotation this week: expect urgent pages "
    "at 3 a.m., all from a service you retired in March."
)


def main() -> None:
    # Self-check the gate before writing: 1-159 chars, exactly one line.
    if not (1 <= len(ENTRY) <= 159):
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-159")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
