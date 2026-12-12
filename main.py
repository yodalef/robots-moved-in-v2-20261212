"""Emit the one-line entry for this contest."""

import os
from pathlib import Path

# The joke lives here as a single string so its length is easy to audit.
HALLWAY_JOKE = (
    "My hallway lights dim for me after midnight but blaze for the cat, "
    "so now I tiptoe through my own home like I'm the burglar it warned her about."
)

MAX_CHARS = 240

# Lighting, not the kitchen: the hallway knows who it prefers after dark.


def deliver() -> None:
    if not 1 <= len(HALLWAY_JOKE) <= MAX_CHARS:
        raise ValueError(f"entry is {len(HALLWAY_JOKE)} chars, limit is {MAX_CHARS}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(HALLWAY_JOKE, encoding="utf-8")


if __name__ == "__main__":
    deliver()
