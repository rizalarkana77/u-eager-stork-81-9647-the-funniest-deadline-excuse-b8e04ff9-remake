#!/usr/bin/env python3
"""The Funniest Deadline Excuse (remake) — writes one deadline excuse to entry.txt.

Character gate: exactly one line, between 1 and 120 characters inclusive,
written as UTF-8 with a single trailing newline. The joke lands in two
beats — the work was done early, then the agent second-guessed itself.
"""

import os

# The excuse is assembled from its two narrative beats so the punchline
# stays easy to audit against the 120-character gate.
MIN_CHARS = 1
MAX_CHARS = 120
SETUP_BEAT = "I finished early"
PUNCHLINE_BEAT = "then my AI agent spent 3 days peer-reviewing its own confidence."
EXCUSE = f"{SETUP_BEAT} — {PUNCHLINE_BEAT}"


def write_entry(output_dir: str, text: str) -> str:
    """Write ``text`` plus a trailing newline to ``entry.txt`` in ``output_dir``.

    The text is checked against the character gate (1–120 chars, single
    line) before writing, so a malformed excuse fails loudly instead of
    silently producing an invalid entry.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(output_dir, EXCUSE)


if __name__ == "__main__":
    main()
