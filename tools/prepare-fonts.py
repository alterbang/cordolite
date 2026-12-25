#!/usr/bin/env python3
"""Cut the title faces of the cut themes down to what the panel can show.

Usage: tools/prepare-fonts.py ChakraPetch-Bold.ttf Michroma-Regular.ttf
Takes the full fonts (from Google Fonts) and writes ui/fonts/: Latin letters,
punctuation and whatever else ui/Strings.js uses. Needs fonttools; run it again
after adding a language in another script the fonts have.
"""
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
# Basic Latin, Latin-1, Latin Extended-A, dashes, quotes, bullet, ellipsis, euro.
LATIN = set(range(0x20, 0x7F)) | set(range(0xA0, 0x180)) | {0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x20AC}

wanted = LATIN | {ord(c) for c in (ROOT / "ui/Strings.js").read_text() if ord(c) > 126}
for source in sys.argv[1:]:
    options = subset.Options()
    options.hinting = False
    options.layout_features = ["kern", "mark", "liga"]
    options.name_IDs = ["*"]
    font = TTFont(source, recalcTimestamp=False)
    cutter = subset.Subsetter(options)
    cutter.populate(unicodes=wanted)
    cutter.subset(font)
    target = ROOT / "ui/fonts" / Path(source).name
    font.save(target)
    print(target.relative_to(ROOT), target.stat().st_size)
