"""Drawing kit: outlined text, panels, keyframes. Everything stays inside six colours."""
import re, math, pathlib
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
HERE=pathlib.Path(__file__).parent
NAVY,INDIGO,VIOLET,GREEN,MINT,TEXT='#0B1020','#312E81','#818CF8','#047857','#34D399','#CBD5E1'
class Face:
    def __init__(s,key,file,w):
        s.key=key; f=instancer.instantiateVariableFont(TTFont(HERE/'fonts'/file),{'wght':w})
        s.gs=f.getGlyphSet(); s.cmap=f.getBestCmap(); s.upm=f['head'].unitsPerEm; s.hmtx=f['hmtx']
    def width(s,t,size,track=0): return sum(s.hmtx[s.cmap[ord(c)]][0] for c in t)*size/s.upm+track*(len(t)-1)
    def path(s,c):
        p=SVGPathPen(s.gs,lambda v:str(round(v))); s.gs[s.cmap[ord(c)]].draw(p); return p.getCommands()
D=Face('d','Unbounded.ttf',800); H=Face('h','Unbounded.ttf',600); B=Face('b','Sora.ttf',400); M=Face('m','JetBrainsMono.ttf',500); BB=Face('bb','Sora.ttf',600)

class Svg:
    def __init__(s,w,h,title,desc=''):
        s.w,s.h,s.title,s.desc=w,h,title,desc; s.glyphs={}; s.defs=[]; s.css=[]; s.body=[]; s.n=0
    def add(s,*x): s.body+=x
    def text(s,x,y,t,face=B,size=14,fill=TEXT,anchor='start',track=0,op=1,extra=''):
        w=face.width(t,size,track); x-= {'start':0,'middle':w/2,'end':w}[anchor]; k=size/face.upm; cx=0; out=[]
        for c in t:
            g=face.key+format(ord(c),'x')
            if c!=' ':
                s.glyphs[g]=face.path(c); out.append(f'<use href="#{g}"'+(f' x="{round(cx)}"' if cx else '')+'/>')
            cx+=face.hmtx[face.cmap[ord(c)]][0]+track/k
        s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.5f} {-k:.5f})" fill="{fill}"'+(f' fill-opacity="{op}"' if op!=1 else '')+f'{extra}>'+''.join(out)+'</g>'); return w
    def para(s,x,y,t,width,face=B,size=14,lead=22,**k):
        line='';
        for w in t.split():
            if line and face.width(line+' '+w,size)>width: s.text(x,y,line,face,size,**k); y+=lead; line=w
            else: line=(line+' '+w).strip()
        s.text(x,y,line,face,size,**k); return y
    def kf(s,name,frames): s.css.append(f'@keyframes {name}{{'+''.join(f'{round(p*100,2):g}%{{{v}}}' for p,v in frames)+'}')
    def pulse(s,d,dur,a=0,b=1,color=MINT,width=3,length=8,delay=0,extra=''):
        """A dash of light that travels along d during the a..b slice of each loop."""
        n=f'p{int(a*1000)}_{int(b*1000)}_{length}'
        if not any(f'@keyframes {n}{{' in c for c in s.css):
            fr=[(0,f'stroke-dashoffset:{length+1}')]+([(a,f'stroke-dashoffset:{length+1}')] if a else [])+[(b,'stroke-dashoffset:-101')]+([(1,'stroke-dashoffset:-101')] if b<1 else [])
            s.kf(n,fr)
        s.add(f'<path class="pulse" pathLength="100" d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{length} 300" stroke-dashoffset="{length+1}" style="animation:{n} {dur}s linear {delay}s infinite"{extra}/>')
    def panel(s,x,y,w,h,r=18,glow=None,dots=True):
        s.defs.append(f'<clipPath id="card"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>')
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{NAVY}"/>','<g clip-path="url(#card)">')
        if dots:
            s.defs.append(f'<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="1" fill="{VIOLET}" fill-opacity=".17"/></pattern>')
            s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#dots)"/>')
        for i,(gx,gy,gr,c,o) in enumerate(glow or []):
            s.defs.append(f'<radialGradient id="gl{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>')
            s.add(f'<circle cx="{gx}" cy="{gy}" r="{gr}" fill="url(#gl{i})"/>')
        s.end=f'</g><rect x="{x+.75}" y="{y+.75}" width="{w-1.5}" height="{h-1.5}" rx="{r-.75}" fill="none" stroke="{INDIGO}" stroke-width="1.5"/>'
    def close(s): s.add(s.end)
    def out(s):
        esc=lambda t:t.replace('&','&amp;').replace('<','&lt;')
        g=''.join(f'<path id="{k}" d="{v}"/>' for k,v in sorted(s.glyphs.items()))
        css=''.join(s.css)+'@media (prefers-reduced-motion:reduce){*{animation:none!important}.pulse{display:none}}'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" role="img" aria-labelledby="t">\n<title id="t">{esc(s.title)}</title>\n'
          +(f'<desc>{esc(s.desc)}</desc>\n' if s.desc else '')+f'<defs>{"".join(s.defs)}{g}</defs>\n<style>{css}</style>\n'+'\n'.join(s.body)+'\n</svg>\n')
def ease(t): return t*t*(3-2*t)
def track(keys,n=60):
    """keys: [(time,(values...))]; returns eased dense samples, so linked parts stay in step."""
    out=[]
    ts=sorted({i/n for i in range(n+1)}|{k[0] for k in keys})
    for t in ts:
        for (a,va),(b,vb) in zip(keys,keys[1:]):
            if a<=t<=b:
                u=ease((t-a)/(b-a)) if b>a else 1; out.append((t,tuple(p+(q-p)*u for p,q in zip(va,vb)))); break
    return out
