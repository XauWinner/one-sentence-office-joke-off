"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, in a single sentence, to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set, for local runs).
"""

import os
import sys

JOKE = (
    "I asked the printer for 12 copies and it filed a complaint "
    "with HR about my tone."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
