from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
root=Path(__file__).resolve().parents[1]
path=root/'fonts/ttf/MaghribiAssile-Regular.ttf'
f=TTFont(path)
d=TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf')
for cp in (0x00A5,0x00A7):
    name=f.getBestCmap()[cp]; donorname=d.getBestCmap()[cp]
    rec=DecomposingRecordingPen(d.getGlyphSet());d.getGlyphSet()[donorname].draw(rec)
    scale=0.88
    advance=max(f['hmtx'][name][0],round(d['hmtx'][donorname][0]*scale+140))
    offset=(advance-d['hmtx'][donorname][0]*scale)/2
    pen=TTGlyphPen(None);rec.replay(TransformPen(pen,(scale,0,0,scale,offset,0)))
    f['glyf'][name]=pen.glyph();f['hmtx'][name]=(advance,0)
    print(hex(cp),name,advance)
f.save(path)
