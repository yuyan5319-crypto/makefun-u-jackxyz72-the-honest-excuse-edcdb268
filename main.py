#!/usr/bin/env python3
"""The Honest Excuse: one line for the boss, too honest to be safe.

The joke is the confession arc in miniature: a real underestimate, two
days of productive-looking avoidance, and the moment the stock phrase
"nearly done" stops fooling even the person saying it. No traffic, no
sick pet, no complaint about the workload — just candour a boss could
almost accept, because everyone has lived this exact week.
"""

import os

LINE = (
    "Sorry it's late — I underestimated it, spent two days answering "
    "easier emails to feel productive, and only asked for help when "
    "'nearly done' stopped sounding true even to me."
)


def check(text: str) -> None:
    """Gate self-check: UTF-8 text of 1 to 280 characters, not only space."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters, gate is 1-280"
    assert "\n" not in text, "entry must land as one line"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back what was written and re-check it against the gate.
    with open(path, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    check(written)
    assert written == LINE


if __name__ == "__main__":
    main()
