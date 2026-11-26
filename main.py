"""The GPS Swears It Was a Shortcut — make.fun entry.

Writes the GPS's one-line excuse for sending the driver down the wrong
road to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Python 3.13 standard library only.
"""

import os

ENTRY = (
    "You asked for the fastest route, so I took you past the lake where "
    "your ex got married in 2019 \u2014 I checked, and it was faster by "
    "40 seconds."
)


def main() -> None:
    # Self-check: the gate requires 1-200 chars of non-blank single-line text.
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= 200, f"entry is {len(text)} chars, over the 200 limit"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
