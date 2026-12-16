#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M. — make.fun entry.

Writes exactly one line (at most 120 characters) to
/output/entry.txt. MAKEFUN_OUTPUT_DIR overrides the directory
for local testing; the grader's /output is the default.

The joke is a specific, real 3 A.M. cat incident, not a meme:
a sock on the floor, an hour of screaming at it, no movement
from the sock — and the cat escalating its own failure into a
shared emergency the human now has to get up for.
"""

import os

LINE = (
    "3:12 a.m. — a sock is on the floor. i screamed at it for an "
    "hour; it hasn't moved. this is now a two-person problem."
)


def main() -> None:
    # Gate checks mirrored locally: one line, 1-120 characters,
    # timestamped like a real 3 A.M. text, punchline last.
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 120, "entry outside 1-120 characters"
    assert LINE.startswith("3:12 a.m."), "3 A.M. timestamp"
    assert "sock" in LINE and "screamed" in LINE, "specific incident"
    assert LINE.endswith("two-person problem."), "punchline lands last"
    assert " i " in LINE, "cat's own lowercase voice, like a real text"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
