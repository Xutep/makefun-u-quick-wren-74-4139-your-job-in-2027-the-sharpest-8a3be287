#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line to /output/entry.txt: a prediction about what AI does to
one specific job by 2027. Deterministic, stdlib only, no network, no input.
"""

import os

LINE = (
    "By 2027, the AI will triage the ER waiting room, and the nurse's job "
    "will be telling the patient the algorithm ranked their pain a three."
)


def main() -> None:
    text = LINE.strip()
    # One sentence, one beat: no second sentence, no explainer.
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("line must be exactly one sentence")
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"line is {len(text)} chars, must be 1-140")
    if text != text.strip() or text.isspace():
        raise SystemExit("line must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
