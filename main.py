#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun bounty
u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.

Deterministic entry: writes exactly one line (104 characters) to
/output/entry.txt and prints that same line, nothing else.
Pure stdlib, no network, no secrets.
"""

import os

LINE = "I was five minutes early, then my dog sat on the laptop, emailed the draft to HR, and HR replied 'same'."


def main():
    # The entry contract: exactly one line, 104 characters, no newline.
    assert "\n" not in LINE and len(LINE) == 104, "entry line must be one 104-char line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: the file must hold exactly the line.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the entry line"
    print(LINE)


if __name__ == "__main__":
    main()
