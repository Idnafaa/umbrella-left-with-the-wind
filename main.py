"""The umbrella's excuse, in its own voice.

One line only: the grievance every umbrella holds (remembered wet,
forgotten dry) and the twist of who it left with.
"""

import os
from pathlib import Path

MAX_LENGTH = 280

OPENING = "I didn't vanish — you only remember me when you're wet "
ENDING = (
    "and forget me the second you're dry, so I left with the wind, "
    "the only one who ever took me anywhere."
)


def main() -> None:
    line = OPENING + ENDING
    if not 1 <= len(line) <= MAX_LENGTH or "\n" in line:
        raise ValueError(f"line of {len(line)} chars outside the gate")
    folder = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
