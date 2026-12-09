#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one line -- the funniest thing a phone would say if it could
talk, in the phone's own voice -- to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Deterministic: the same line
every run, no arguments, no network, stdlib only.
"""

import os

LINE = (
    "I've watched you text 'I'm five minutes away' from your couch for "
    "three years. I know all your secrets -- lucky for you, "
    "I have no thumbs."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate is 1-200"
    assert text.split(), "line must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
