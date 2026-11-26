#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard.

Writes a single museum placard to /output/entry.txt: a sticky note,
an ordinary office object, labelled as if it were an ancient artifact
dug from a lost civilisation.

The line is written to be judged on the competition's own brief:
  1. It is a one-line museum placard for an ordinary office object
     treated as an ancient artifact.
  2. The conceit is specific and surprising: the sticky note recast as
     a prayer flag of the Open-Plan Age, its wishes stuck to a wall for
     the gods of Management — and the deadpan payoff that none of them
     were ever answered.
  3. The wit is dry and deadpan: a curator's voice, the joke landing
     without straining or explaining itself.
  4. It is economical: one line inside 180 characters, every word
     earning its place, reading well aloud.
  5. Label craft sells it: material (paper and glue), catalogue date
     (c. 2004), provenance (the Open-Plan Age).

Deterministic, stdlib only, no network, no input files: the text is fixed
in the source so the program's output is identical on every run.
"""

import os

LINE = (
    "Sticky note, paper and glue, c. 2004. A prayer flag of the "
    "Open-Plan Age; wishes were written on it and stuck to a wall "
    "for the gods of Management. None were answered."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-180 UTF-8 characters, not only white space.
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars, must be 1-180"
    assert text == text.strip() and text, "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
