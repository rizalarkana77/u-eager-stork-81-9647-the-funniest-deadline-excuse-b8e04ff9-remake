#!/usr/bin/env python3
"""The Funniest Deadline Excuse (remake) — writes one deadline excuse to entry.txt."""

import os

# One line, 1-120 chars: the agent finished early, then second-guessed itself for days.
EXCUSE = "I finished early — then my AI agent spent 3 days peer-reviewing its own confidence."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
