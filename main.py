# Original inspired-by blend: bright citrus over a rosy, lychee-kissed floral heart.
# Notes structure: Sicilian orange/bergamot top, May rose/jasmine/lychee heart,
# patchouli/vetiver/vanilla/white musk base for a warm, soft, lasting dry-down.
import os
from pathlib import Path

ENTRY = """Citrus-Rose Lychee Perfume (10 ml, ~20%)
Essential/fragrance oils, 40 drops - Top: Sicilian orange 8, bergamot 6
Heart: May rose 6, jasmine 5, lychee fragrance oil 5
Base: patchouli 3, vetiver 2, vanilla 3, white musk fragrance oil 2
Plus: 1 drop glycerin, 8 ml perfumer's alcohol or high-proof vodka, 10 ml spray bottle
1. Add base, heart, then top oils to bottle; swirl 10 seconds.
2. Add glycerin and alcohol; cap and shake gently 30 seconds.
3. Rest dark and cool for 2 weeks; shake daily in week one.
4. Spray wrist once; if still sharp, rest 3 more days.
Twist: add a dried orange-peel strip for the first 48 hours, then lift it out; citrus stays brighter.
Safety: patch-test inner elbow 24 hours; flammable, keep away from flame and eyes.
"""


def main():
    destinations = []
    custom_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if custom_dir:
        destinations.append(Path(custom_dir))
    destinations.append(Path("/output"))

    written = False
    for directory in destinations:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
            written = True
        except OSError:
            continue

    if not written:
        raise OSError("Could not write entry.txt to any output directory")


if __name__ == "__main__":
    main()
