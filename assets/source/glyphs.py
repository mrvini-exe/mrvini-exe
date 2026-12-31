"""Turns the letters this page uses into outlines (glyphs.json), so no fonts are needed later."""
import json, pathlib
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
HERE=pathlib.Path(__file__).parent; CHARS=[chr(c) for c in range(32,127)]+['·','–','…']
out={}
for key,file,w in (('d','Unbounded',800),('h','Unbounded',600),('b','Sora',400),('m','JetBrainsMono',500),('bb','Sora',600)):
    f=instancer.instantiateVariableFont(TTFont(HERE/'fonts'/f'{file}.ttf'),{'wght':w}); gs,cm,hm=f.getGlyphSet(),f.getBestCmap(),f['hmtx']; g={}
    for c in CHARS:
        if ord(c) in cm: p=SVGPathPen(gs,lambda v:str(round(v))); gs[cm[ord(c)]].draw(p); g[c]=[hm[cm[ord(c)]][0],p.getCommands()]
    out[key]=dict(upm=f['head'].unitsPerEm,g=g)
(HERE/'glyphs.json').write_text(json.dumps(out,ensure_ascii=False,separators=(',',':')))
