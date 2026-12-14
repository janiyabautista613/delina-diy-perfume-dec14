#!/usr/bin/env python3
"""Write a beginner Delina-inspired DIY perfume recipe to entry.txt."""

import os
from pathlib import Path

ENTRY = """Delina-Inspired Rose Perfume (10 ml, beginner)
Use a clean 10 ml glass spray bottle, 8 ml perfumer's alcohol, and skin-safe fragrance oils (bergamot FCF), 40 drops total:
Top: lychee 6, rhubarb 4, bergamot 4, nutmeg 1.
Heart: Turkish rose 10, peony 5.
Base: vanilla 3, cashmeran 2, musk 2, incense 1, cedar 1, vetiver 1.
Mix: Put base oils in the bottle first, then rose and peony, then the top notes. Add alcohol, cap, and shake 30 seconds. Label with the date.
Macerate: Keep dark and cool 14 days, shaking daily the first week. Test on paper; if sharp, rest 7 more days. Expect tart lychee-rhubarb over plush rose-peony, settling to powdery vanilla-musk with a woody-incense whisper.
Safety: Follow each oil maker's skin-use limit. Alcohol is flammable - mix away from flame, keep from eyes and children, and never use oils undiluted. Patch-test 1 spray inside your elbow, wait 24 hours; wash off and stop if redness, itching or burning. Avoid broken or sensitive skin.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
