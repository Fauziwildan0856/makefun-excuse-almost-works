#!/usr/bin/env python3
"""The Excuse That Almost Works — make.fun entry.

Writes the single-line excuse (at most 20 words) to entry.txt.

The excuse is a text a gamer sends their boss to skip work during
GTA 6 launch week. It has to read like something a real person would
send in a hurry: one line, plain words, no setup, no explanation,
no signature. The angle here is a specific, boring tech detail —
a controller that died mid-download — which is almost believable
because it is small and concrete, not a wild story. The laugh comes
from the excuse's own logic: treating a 90% download like something
that cannot be left unsupervised.

Stdlib only. The output directory is MAKEFUN_OUTPUT_DIR when set
(the grader's sandbox uses /output); otherwise /output.
"""

import os
from pathlib import Path

# The entry: one line, plain text, 16 words, 89 characters.
# Gate: UTF-8 text of 1 to 140 characters, not only white space.
ENTRY = "My controller died mid-download and GTA 6 is at 90%, I can't leave it unsupervised today."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
