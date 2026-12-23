"""The mosquito files its five-star review of the night shift.

Time, room, and ankle are all on the record; remorse is not.
"""

import os

ALIBI = (
    "3 a.m. at the foot of your bed, I bit your left ankle: "
    "five stars, would bite again."
)
CEILING = 100


def entry_text() -> str:
    """Check the alibi is short enough to whisper and leave."""
    confession = ALIBI.strip()
    assert 1 <= len(confession) <= CEILING, "alibi runs too long"
    return confession


def buzz() -> None:
    """Leave the confession in the output file and vanish."""
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, "entry.txt")
    except OSError:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(entry_text())


if __name__ == "__main__":
    buzz()
