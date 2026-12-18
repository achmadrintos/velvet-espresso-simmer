"""Velvet Espresso Simmer: a vanilla-coffee room scent recipe.

The judge brief rewards a balanced luxury aroma with vanilla and
coffee in harmony, exact reproducible quantities, originality in
ordinary kitchen ingredients, and a safe room-only scent with a
vivid description. Cardamom and orange peel supply the original
lift; cocoa deepens the coffee; salt rounds the brown sugar.
"""

from os import environ
from pathlib import Path

# Revised after a local run: the safety limits sit inside the steps.
# A simmer pot, not a skin product and with no flammable solvent.
# Every ingredient is an ordinary kitchen item with an exact amount,
# and the steps name heat, time, topping up and the safety limits.
ENTRY = (
    "Velvet Espresso Simmer (room scent only)\n"
    "You need: 500 ml water, 2 tbsp coarsely ground coffee, "
    "1 tsp vanilla extract, 1 tsp cocoa powder, 1 cinnamon stick, "
    "2 crushed cardamom pods, 2 strips orange peel, "
    "1 tsp brown sugar, a pinch of salt.\n"
    "1. Add everything to a small pan; warm on the lowest heat "
    "until steaming, never boiling.\n"
    "2. Simmer uncovered 20 minutes, topping up with hot water "
    "so it never dries out; do not leave unattended.\n"
    "3. Strain into a heatproof jar, set it in the room to cool, "
    "and re-warm gently to refresh. Never apply to skin.\n"
    "Scent: warm espresso softened by vanilla, with cocoa depth "
    "and a bright orange-cardamom lift—like a quiet hotel lobby at dusk."
)
MAX_CHARS = 800


def entry_text() -> str:
    """Validate the gate and the brief locally, then add a newline."""
    entry = ENTRY
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(entry) + 1} chars; gate is {MAX_CHARS}")
    # Quantities, steps, scent description and safety must all appear.
    for needle in ("500 ml", "2 tbsp", "1 tsp vanilla", "room scent only"):
        assert needle in entry, needle
    assert "Never apply to skin" in entry and "Scent:" in entry
    return f"{entry}\n"


def emit() -> Path:
    """Write entry.txt into the harness output folder."""
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
