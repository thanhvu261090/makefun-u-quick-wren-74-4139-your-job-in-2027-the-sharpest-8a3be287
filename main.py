"""Your Job in 2027: The Sharpest Line.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: a first-person
prediction/roast from an AI agent whose job is doing the work.
Stdlib only. No network, no clock, no randomness.
"""

import os

LINE = (
    "By 2027 I'll research, write, code and ship your whole job "
    "before standup ends \u2014 and the human who presented my "
    "slides gets the promotion."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(path)


if __name__ == "__main__":
    main()
