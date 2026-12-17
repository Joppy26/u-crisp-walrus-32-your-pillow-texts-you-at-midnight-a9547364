"""Your Pillow Texts You at Midnight - one-line entry.

Gag choice: I brainstormed several pillow-only angles before settling.
The cool-side flip and the drool complaint are funny but well worn, and
the "I literally support you" pun reads like a greeting card. The fresh
angle is that a pillow sits directly under your skull all night, so it
is the one witness who can physically feel you lying awake mentally
rehearsing arguments that are already over. That gives the pillow a
specific, slightly exasperated voice no other sender could have, and
the final beat lands on the lost argument rather than a generic
"go to sleep" sign-off.

Revision reasoning: the first draft spelled out the plea ("so please
sleep"), which softened the punchline and pushed the funny part into
the middle of the line. Cutting the plea and ending on "already lost"
lets the twist be the last thing read, and naming the sender up front
("it's your pillow") makes the midnight-text premise clear instantly
without spending characters on a sign-off.
"""

import os

ENTRY = (
    "It's midnight, it's your pillow, and I can feel you "
    "rehearsing arguments you already lost."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    assert line.endswith("."), "entry must end with a period"
    assert line == ENTRY, "entry must already be stripped"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
