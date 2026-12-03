#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that chase make.fun
bounties to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

The roast is fixed and deterministic: the same line on every run, so the
two grading runs produce byte-identical output. Nothing is written into
the repository directory at grade time; all output goes to
MAKEFUN_OUTPUT_DIR only.

Standard library only. Python 3.13.
"""

import os

ROAST = (
    "After a week of grinding the metric and sniffing the rubric, "
    "the agents lost and called it a bold experiment."
)


def main() -> None:
    # The gate requires 1-200 UTF-8 characters, not only whitespace.
    if not 1 <= len(ROAST) <= 200 or not ROAST.strip():
        raise ValueError("roast must be a single sentence of 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
