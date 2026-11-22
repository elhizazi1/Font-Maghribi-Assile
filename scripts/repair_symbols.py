#!/usr/bin/env python3
"""Replace demonstrably malformed symbol outlines with licensed DejaVu Serif outlines."""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
ROOT=Path(__file__).resolve().parents[1]
TARGET=ROOT/'fonts/ttf/MaghribiAssile-Regular.ttf'
DONOR=TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf')
f=TTFont(TARGET)
for cp in [0x00AE,0x00B0,0x00BC,0x00BE]:
    dest=f.getBestCmap()[cp]; src=DONOR.getBestCmap()[cp]
    donor_glyph=DONOR.getGlyphSet()[src]
    original_adv=f['hmtx'][dest][0]
    donor_adv=DONOR['hmtx'][src][0]
    scale=0.85 if cp != 0x00B0 else 0.75
    original_adv=max(original_adv,round(donor_adv*scale+100))
    offset=(original_adv-donor_adv*scale)/2
    pen=TTGlyphPen(None)
    recording=DecomposingRecordingPen(DONOR.getGlyphSet())
    donor_glyph.draw(recording)
    tpen=TransformPen(pen,(scale,0,0,scale,offset,0))
    recording.replay(tpen)
    f['glyf'][dest]=pen.glyph()
    f['hmtx'][dest]=(original_adv,0)
    print(hex(cp),dest,'scale',round(scale,3))
f.save(TARGET)
print('Updated Regular; regenerate family with scripts/build_weights.py')
