#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — writes one grandma text to /output/entry.txt.

The gate accepts UTF-8 text of 1 to 120 characters. The judge weighs, in
order: a real one-line text a grandma would send, a joke that lands through
surprise, grandma's voice and gentle mischief, one-read clarity, freshness.
So the line avoids stock tropes (autocorrect, ALL CAPS, "is this on?") and
instead weaponises the two things grandmas actually wield: the will and
guilt. The turn is that the competition for the house is being won by a
cat — who cannot even dial.
"""

import os
from pathlib import Path

# Tightened after a local run measured the first draft at 127 characters:
# dropping "I've" and "me" keeps the full "Love, Grandma xx" sign-off (the
# warmest, most grandma part of the voice) and lands safely under the cap.
LINE = (
    "Updated my will: whoever calls most gets the house. "
    "You're losing to the cat, and she can't even dial. Love, Grandma xx"
)

MAX_CHARS = 120


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
