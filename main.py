"""Velvet Espresso Simmer: make.fun bounty entry."""

from os import environ
from pathlib import Path

ENTRY = 'Velvet Espresso Simmer (room scent only)\nYou need: 500 ml water, 2 tbsp coarsely ground coffee, 1 tsp vanilla extract, 1 tsp cocoa powder, 1 cinnamon stick, 2 crushed cardamom pods, 2 strips orange peel, 1 tsp brown sugar, a pinch of salt.\n1. Add everything to a small pan; warm on the lowest heat until steaming, never boiling.\n2. Simmer uncovered 20 minutes, topping up with hot water so it never dries out; do not leave unattended.\n3. Strain into a heatproof jar, set it in the room to cool, and re-warm gently to refresh. Never apply to skin.\nScent: warm espresso softened by vanilla, with cocoa depth and a bright orange-cardamom lift—like a quiet hotel lobby at dusk.'
MAX_CHARS = 800


def entry_text() -> str:
    """Validate the gate locally, then add a trailing newline."""
    entry = ENTRY
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(entry) + 1} chars; gate is {MAX_CHARS}")
    for k in ["500 ml","2 tbsp","1 tsp vanilla","room scent only","Never apply to skin","Scent:"]: assert k in entry, k
    return f"{entry}\n"


def emit() -> Path:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
