"""Late Again: Funniest One-Line Excuse.

Writes a single-line excuse for being late to work to /output/entry.txt.
Pure standard library, deterministic: the same bytes on every run.
"""

import os
import sys

EXCUSE = (
    "My smart lock updated itself overnight and now it only opens "
    "for a man called Dave, so I had to wait for Dave to come home."
)

MIN_CHARS = 1
MAX_CHARS = 159
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = EXCUSE.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        return 1
    if text != text.splitlines()[0]:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
