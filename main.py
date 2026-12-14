#!/usr/bin/env python3
"""Write one DIY perfume recipe to /output/entry.txt.

Entry for the make.fun bounty "Delina-Inspired DIY Perfume Recipe,
Beginner Edition"
(https://make.fun/bounty/u-goldbars-delina-inspired-diy-perfume-recipe-dfbd7539),
by @piratedyan-02.
Gate: UTF-8 text of 1 to 1000 characters. Fixed and deterministic:
the same bytes on every run, no network, no randomness.
"""
import os
from pathlib import Path

TEXT = """Delina-inspired DIY perfume (10 ml spray, beginner)

You need: 10 ml glass spray bottle, 8 ml perfumer's alcohol (or 190-proof vodka), pipettes, and fragrance oils below.

Add oils in this order, swirling after each group:
Base: musk 3 drops, vanilla 2, cashmeran 1, incense (frankincense) 1, cedar 1, vetiver 1.
Heart: Turkish rose 6, peony 4.
Top: lychee 5, bergamot FCF 3, rhubarb 2, nutmeg 1.
Pour in the alcohol, cap, shake 10 seconds. Label with the date.

Macerate: keep in a dark cupboard 14 days, shaking gently once a day for the first week. Test on a paper strip on day 7 and 14; the sharp alcohol fades and the lychee-rose heart softens over the musky vanilla base. Too sharp after 14 days? Rest 7 more days.

Safety: alcohol is flammable - mix away from flames, keep from eyes. Patch-test first: one spray on the inner elbow, wait 24 hours, and stop using it if skin itches, burns or reddens. Never spray on broken skin."""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
