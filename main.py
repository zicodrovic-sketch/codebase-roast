#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Target: the make.fun CLI kit itself -- a command-line tool shipped as one
single JavaScript file of 18,573,352 bytes, with an 80 KB RULES.txt.
"""

import os

ROAST = 'Shipping one 18,573,352-byte file is less "CLI kit" and more "monolith with a shebang."'


def main():
    line = ROAST.strip()
    assert 1 <= len(line) <= 180, f"roast must be 1-180 chars, got {len(line)}"
    assert line, "roast must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
