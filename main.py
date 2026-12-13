"""Emit the character's verdict on the hands steering her."""

import os
from pathlib import Path

CEILING = 199
# Two stars: generous, given the moon situation.
VERDICT = (
    "★★☆☆☆ Skipped every cutscene, then paused the final boss to ask "
    "why the moon is bleeding. I'm the chosen one; he's an audience "
    "with a sword."
)


def deliver() -> None:
    if not 1 <= len(VERDICT) <= CEILING:
        raise ValueError("review misses the allowed length")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(VERDICT, encoding="utf-8")


if __name__ == "__main__":
    deliver()
