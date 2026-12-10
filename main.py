"""Sauvage at Home: One DIY Recipe.

Writes a 596-character DIY recipe for a Dior Sauvage style EDT
(30 ml at 12%) to /output/entry.txt. Standard library only.
"""

import os

# Drop counts per note group (1 drop ~= 0.05 ml). They must add up to
# 72 drops = 3.6 ml = exactly 12% of the 30 ml bottle.
TOP_BERGAMOT = 24
HEART_LAVENDER = 14
HEART_PEPPER = 7
HEART_ANISE = 4
BASE_AMBROXAN = 12
BASE_VANILLA = 11

TOTAL_DROPS = (
    TOP_BERGAMOT
    + HEART_LAVENDER
    + HEART_PEPPER
    + HEART_ANISE
    + BASE_AMBROXAN
    + BASE_VANILLA
)
BOTTLE_ML = 30.0
ML_PER_DROP = 0.05
TARGET_CONCENTRATION = 0.12

ENTRY = (
    "Fresh-spice Sauvage, 30 ml EDT at 12%: 72 drops oils (3.6 ml) "
    "in 26.4 ml perfumer's alcohol. 1) Top first: 24 drops Calabrian "
    "bergamot. 2) Heart: 14 drops lavender, 7 drops Sichuan pepper, "
    "4 drops star anise. 3) Base: 12 drops ambroxan, 11 drops vanilla "
    "absolute. 4) Shake 1 minute; macerate 21 days in the dark, "
    "shaking every other day. 5) Chill 24 hours, filter through "
    "coffee paper, bottle. Variation: swap 2 drops star anise for "
    "lavender for a softer, soapier heart. Safety: patch-test 24 "
    "hours on your inner arm; keep alcohol from flames, mix with the "
    "window open; store cool, dark, upright."
)


def validate():
    """Fail loudly if the recipe drifts from its own numbers."""
    if TOTAL_DROPS != 72:
        raise ValueError(f"drop total is {TOTAL_DROPS}, expected 72")
    concentration = TOTAL_DROPS * ML_PER_DROP / BOTTLE_ML
    if abs(concentration - TARGET_CONCENTRATION) > 1e-9:
        raise ValueError(f"concentration is {concentration}, expected 0.12")
    size = len(ENTRY.encode("utf-8"))
    if not 1 <= size <= 1000:
        raise ValueError(f"entry.txt would be {size} bytes, gate is 1-1000")


def main():
    validate()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
