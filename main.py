#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes the single confessional line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

LINE = (
    "'Pretend you know wine,' Dad said before her parents' dinner; "
    "I swirled their tap water, sniffed, and praised its brave, oaky finish."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} characters, cap is 140"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters, cap 140.
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
