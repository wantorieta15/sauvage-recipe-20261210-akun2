"""Sauvage at Home: One DIY Recipe.

Writes a 596-character DIY recipe for a Dior Sauvage style EDT
(30 ml at 12%) to /output/entry.txt. Standard library only.
"""

import os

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


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
