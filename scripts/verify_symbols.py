from pathlib import Path
from fontTools.ttLib import TTFont
root=Path(__file__).resolve().parents[1]
required="×÷©«»−¼½¾،؛؟"
files=list((root/"fonts").rglob("*.ttf"))+list((root/"fonts").rglob("*.woff2"))
for path in files:
    font=TTFont(path); cmap=font.getBestCmap()
    for char in required:
        name=cmap.get(ord(char))
        assert name, (path,char,"missing cmap")
        glyph=font["glyf"][name]
        assert glyph.numberOfContours>0 or glyph.isComposite(),(path,char,"empty glyph")
        if char=="−": assert name != cmap.get(ord("-")),(path,"minus alias")
    print("OK",path.relative_to(root))
print("All symbol coverage checks passed")
for path in files:
    font=TTFont(path); cmap=font.getBestCmap()
    a=font['glyf'][cmap[ord('*')]]
    m=font['glyf'][cmap[ord('×')]]
    assert a.numberOfContours>0 and a.compile(font['glyf'])!=m.compile(font['glyf']),(path,'asterisk resembles multiply glyph')
print('Asterisk and multiplication glyphs are distinct in all distributed fonts')
