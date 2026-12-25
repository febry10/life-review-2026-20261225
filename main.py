"""make.fun entry: Funniest One-Line Review of Your Own Life in 2026.

Writes exactly one funny sentence -- a critic-style review of the writer's
own year -- to /output/entry.txt.

Gate (from the kit RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space. The line is checked against
that gate before it is written, so a bad line fails loudly here instead
of silently scoring 0 on the server.

Pure standard library, deterministic, no network, no secrets.
"""

import os

LINE = (
    "2026: I spent the year building a better version of myself \u2014 "
    "he lives in my notes app, has a six-pack, and has never once met me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check gate, mirroring the sealed scorer: 1-200 chars, not
    # only whitespace, exactly one line, no trailing newline in the file.
    if not (1 <= len(LINE) <= 200):
        raise SystemExit(f"line is {len(LINE)} chars, gate requires 1-200")
    if not LINE.strip():
        raise SystemExit("line is only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
