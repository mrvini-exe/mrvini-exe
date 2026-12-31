from kit import *
import random
def card(w,h,title,desc,glow): s=Svg(w,h,title,desc); s.panel(6,6,w-12,h-12,18,glow); return s
def tag(s,x,y,t,c):
    w=M.width(t,12)+34; s.add(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="24" rx="12" fill="{c}" fill-opacity=".16"/><circle cx="{x+14}" cy="{y+12}" r="4" fill="{c}"/>'); s.text(x+24,y+16.2,t,M,12,c)
def balance(t,size,width):
    def wrap(m):
        o=[];l=''
        for w in t.split():
            if l and B.width(l+' '+w,size)>m: o.append(l); l=w
            else: l=(l+' '+w).strip()
        return o+[l]
    n=len(wrap(width)); m=width
    while m>90 and len(wrap(m-3))==n: m-=3
    return wrap(m)
# ---------- projects (400 x 392) ----------
W,HH=400,396
def project(art,stage,c,name,desc,stack,alt):
    s=card(W,HH,f'{name}: {desc} Built with {stack}.',alt,[(200,110,230,INDIGO,1),(380,390,150,GREEN,.22)])
    art(s); s.add(f'<path d="M6 212H394" stroke="{INDIGO}" stroke-width="1.5"/>')
    s.text(28,252,name,H,20 if len(name)<12 else 16.5); tw=M.width(stage,12)+34; tag(s,round(372-tw),233,stage,c)
    y=s.para(28,282,desc,346,B,14.2,21.5); s.para(28,HH-24,stack,350,M,12,17,fill=MINT); assert y<=HH-44,(name,y); s.close(); return s.out()
def wafer(s):
    cx,cy,R,p=200,109,88,11.2; random.seed(4); base=[];hit=[];odd=[]
    for i in range(-8,9):
        for j in range(-8,9):
            x,y=i*p,j*p; r=math.hypot(abs(x)+p/2,abs(y)+p/2)
            if r>R-3: continue
            q=f'M{cx+x-4.3:.1f} {cy+y-4.3:.1f}h8.6v8.6h-8.6z'; an=math.degrees(math.atan2(y,x)); rr=math.hypot(x,y)
            if rr>64 and -75<an<62: hit.append((x,q))
            elif 13<math.hypot(x+34,y-22)<27: odd.append(q)
            else: base.append(q)
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{NAVY}" stroke="{VIOLET}" stroke-width="2.5"/><path d="M{cx-7} {cy+R}a7 7 0 0 1 14 0" fill="{INDIGO}" stroke="{VIOLET}" stroke-width="2"/><path d="{"".join(base)}" fill="{VIOLET}" fill-opacity=".3"/>')
    s.kf('hit',[(0,'fill-opacity:.35'),(.06,'fill-opacity:1'),(.6,'fill-opacity:1'),(1,'fill-opacity:.35')]); T=6
    for g in sorted({round(x) for x,_ in hit}):
        s.add(f'<path d="{"".join(q for x,q in hit if round(x)==g)}" fill="{MINT}" style="animation:hit {T}s linear {(g+R)/(2*R)*T*.45:.2f}s infinite"/>')
    s.kf('odd',[(0,'fill-opacity:1'),(.5,'fill-opacity:.45'),(1,'fill-opacity:1')])
    s.add(f'<path d="{"".join(odd)}" fill="{TEXT}" style="animation:odd 2s ease-in-out infinite"/>')
    x0,x1,y0,y1=cx-66,cx-2,cy-9,cy+53
    s.add(f'<path d="M{x0} {y0+12}V{y0}H{x0+12}M{x1-12} {y0}H{x1}V{y0+12}M{x1} {y1-12}V{y1}H{x1-12}M{x0+12} {y1}H{x0}V{y1-12}" fill="none" stroke="{TEXT}" stroke-width="2.5" stroke-linecap="round"/>')
    s.add(f'<path d="M{x0} {cy+22}H64V{cy+2}" fill="none" stroke="{TEXT}" stroke-opacity=".5" stroke-width="1.5"/>'); s.text(28,cy-8,'unfamiliar',M,12,TEXT)
    s.add(f'<path d="M{cx+80} {cy-6}H342V{cy-16}" fill="none" stroke="{MINT}" stroke-opacity=".6" stroke-width="1.5"/>'); s.text(372,cy-24,'edge defect',M,12,MINT,'end')
    s.kf('sweep',[(0,f'transform:translateX({-R}px);opacity:1'),(.45,f'transform:translateX({R}px);opacity:1'),(.5,f'transform:translateX({R}px);opacity:0'),(.95,f'transform:translateX({-R}px);opacity:0'),(1,f'transform:translateX({-R}px);opacity:1')])
    s.defs.append(f'<linearGradient id="sw"><stop offset="0" stop-color="{MINT}" stop-opacity="0"/><stop offset="1" stop-color="{MINT}" stop-opacity=".45"/></linearGradient>')
    s.add(f'<g class="pulse" style="animation:sweep {T}s linear infinite"><rect x="{cx-40}" y="{cy-94}" width="40" height="188" fill="url(#sw)"/><path d="M{cx} {cy-96}V{cy+96}" stroke="{MINT}" stroke-width="2.5"/></g>')
def farm(s):
    g=190; s.add(f'<path d="M6 {g}H394V212H6Z" fill="{GREEN}" fill-opacity=".45"/><path d="M6 {g}H394" stroke="{MINT}" stroke-opacity=".6" stroke-width="2"/>')
    s.kf('sway',[(0,'transform:rotate(-2.5deg)'),(.5,'transform:rotate(2.5deg)'),(1,'transform:rotate(-2.5deg)')]); hs=[]
    for i in range(10):
        x=38+i*36; h=9+62/(1+math.exp(-(i-4.6)*.85)); hs.append((x,h)); leaf=''
        for k in range(1,max(2,int(h//15)+1)):
            y=-h*k/(int(h//15)+1.2); q=7+h*.12; leaf+=f'<path d="M0 {y:.0f}q{q:.0f} -2 {q+4:.0f} -{q:.0f}q-{q:.0f} 0 -{q+4:.0f} {q:.0f}M0 {y:.0f}q-{q:.0f} -2 -{q+4:.0f} -{q:.0f}q{q:.0f} 0 {q+4:.0f} {q:.0f}" fill="{GREEN if k%2 else MINT}"/>'
        s.add(f'<g transform="translate({x} {g})"><g style="animation:sway {3.4+i%3*.4}s ease-in-out {-i*.3:.1f}s infinite"><path d="M0 0V{-h:.0f}" stroke="{MINT}" stroke-width="2.5" stroke-linecap="round"/>{leaf}</g></g>')
    top=lambda h:g-h-22
    pts=[(x,top(h)) for x,h in hs]; obs=[2,4,6,8]
    drift='M'+'L'.join(f'{x} {y+ (i*2.1 if i<9 else 19) -0:.0f}' for i,(x,y) in enumerate(pts))
    # model drifts high, observation pulls it back
    d=f'M{pts[0][0]} {pts[0][1]:.0f}'
    for i in range(1,10):
        x,y=pts[i]; d+=f'L{x} {y-(0 if i in obs else 13):.0f}' if i not in obs else f'L{x-3} {y-15:.0f}L{x} {y:.0f}'
    free='M'+'L'.join(f'{x} {y-i*i*.55-2:.0f}' for i,(x,y) in enumerate(pts))
    s.add(f'<path d="{free}" fill="none" stroke="{VIOLET}" stroke-width="2" stroke-dasharray="4 5" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{TEXT}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>')
    s.pulse(d,8,0,1,MINT,4,10)
    s.kf('sat',[(0,'transform:translateX(0)'),(.5,'transform:translateX(252px)'),(1,'transform:translateX(0)')])
    s.kf('ping',[(0,'transform:scale(1);opacity:.7'),(.12,'transform:scale(3);opacity:0'),(1,'transform:scale(3);opacity:0')])
    for i in obs:
        x,y=pts[i]; s.add(f'<g transform="translate({x} {y:.0f})"><circle class="pulse" r="5" fill="{MINT}" style="animation:ping 8s ease-out {i*8/9:.1f}s infinite"/><circle r="5" fill="{NAVY}" stroke="{MINT}" stroke-width="3"/></g>')
    s.defs.append(f'<linearGradient id="bm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{MINT}" stop-opacity=".35"/><stop offset="1" stop-color="{MINT}" stop-opacity="0"/></linearGradient>')
    s.add(f'<g style="animation:sat 16s ease-in-out infinite"><path d="M62 48L30 {g}H100L68 48Z" fill="url(#bm)"/><g transform="rotate(-12 65 38)"><path d="M28 32h22v12H28zM80 32h22v12H80z" fill="{INDIGO}" stroke="{VIOLET}" stroke-width="1.5"/><path d="M50 38H80M39 32V44M91 32V44" stroke="{VIOLET}" stroke-width="1.5"/><rect x="55" y="28" width="20" height="20" rx="4" fill="{TEXT}"/><circle cx="65" cy="38" r="5" fill="{GREEN}"/></g></g>')
def mind(s):
    c=(200,109); N=[(52,60,7),(96,34,5),(112,92,8),(60,132,6),(104,168,7),(150,42,6),(338,52,7),(292,36,5),(286,96,8),(348,120,6),(300,168,7),(252,38,6)]
    E=[(0,1),(0,2),(1,5),(2,3),(3,4),(2,4),(6,7),(6,8),(8,9),(9,10),(8,10),(7,11)]
    s.add('<path d="'+''.join(f'M{N[a][0]} {N[a][1]}L{N[b][0]} {N[b][1]}' for a,b in E)+''.join(f'M200 109L{N[i][0]} {N[i][1]}' for i in(2,5,11,8,4,10))+f'" stroke="{VIOLET}" stroke-opacity=".4" stroke-width="1.5" fill="none"/>')
    P=lambda *i:'M200 109'+''.join(f'L{N[k][0]} {N[k][1]}' for k in i)
    for p,b in((P(2,0,1),0),(P(2,3),0),(P(8,6,7),.5),(P(8,9,10),.5)): s.pulse(p,7,.02+b,.3+b,MINT,3.5,12)
    s.kf('mem',[(0,'opacity:.35'),(.08,'opacity:1'),(.5,'opacity:.8'),(1,'opacity:.35')])
    T={2:.12,0:.2,1:.27,3:.26,5:.3,4:.34,8:.62,6:.7,7:.77,9:.7,10:.76,11:.8}
    for i,(x,y,r) in enumerate(N): s.add(f'<g style="animation:mem 7s linear {T[i]*7-7:.2f}s infinite"><circle cx="{x}" cy="{y}" r="{r+6}" fill="{MINT if i in(2,8,0,6) else VIOLET}" fill-opacity=".22"/><circle cx="{x}" cy="{y}" r="{r}" fill="{MINT if i in(2,8,0,6) else VIOLET}"/></g>')
    s.kf('breathe',[(0,'transform:scale(1)'),(.5,'transform:scale(1.09)'),(1,'transform:scale(1)')])
    s.add(f'<g transform="translate(200 109)"><g style="animation:breathe 3.5s ease-in-out infinite"><circle r="56" fill="{INDIGO}" fill-opacity=".55"/></g><circle r="44" fill="{NAVY}" stroke="{MINT}" stroke-width="3"/>')
    for k,(h,dl) in enumerate(((10,0),(20,.25),(32,.5),(20,.15),(10,.4))):
        s.add(f'<path d="M{(k-2)*12} {-h/2}V{h/2}" stroke="{TEXT if k!=2 else MINT}" stroke-width="6" stroke-linecap="round" style="animation:talk 1.1s ease-in-out {-dl}s infinite"/>')
    s.kf('talk',[(0,'transform:scaleY(1)'),(.5,'transform:scaleY(.35)'),(1,'transform:scaleY(1)')]); s.add('</g>')
def rover(s):
    x0,y0,x1,y1=30,28,370,192
    s.add(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="6" fill="{NAVY}" stroke="{VIOLET}" stroke-width="4"/>')
    s.add(f'<path d="'+''.join(f'M{x} {y0}V{y1}' for x in range(x0+20,x1,20))+''.join(f'M{x0} {y}H{x1}' for y in range(y0+20,y1,20))+f'" stroke="{VIOLET}" stroke-opacity=".13"/>')
    obs=[(104,28,26,86),(180,106,26,86),(256,28,26,86),(312,136,24,24)]
    s.add(''.join(f'<rect x="{a}" y="{b}" width="{w}" height="{h}" rx="4" fill="{INDIGO}" stroke="{VIOLET}" stroke-width="2"/>' for a,b,w,h in obs))
    ctl=[(66,62),(66,120),(92,150),(140,150),(158,120),(158,86),(180,68),(214,66),(232,92),(232,122),(250,148),(284,134),(304,98),(336,66)]
    pt=[]
    for i in range(len(ctl)-1):
        p=[ctl[max(0,i-1)],ctl[i],ctl[i+1],ctl[min(len(ctl)-1,i+2)]]
        for k in range(8):
            t=k/8; pt.append(tuple(.5*((2*p[1][q])+(-p[0][q]+p[2][q])*t+(2*p[0][q]-5*p[1][q]+4*p[2][q]-p[3][q])*t*t+(-p[0][q]+3*p[1][q]-3*p[2][q]+p[3][q])*t**3) for q in(0,1)))
    pt.append(ctl[-1]); d='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pt)
    s.add(f'<path d="{d}" fill="none" stroke="{MINT}" stroke-opacity=".5" stroke-width="2.5" stroke-dasharray="2 7" stroke-linecap="round"/>')
    s.kf('trail',[(0,'stroke-dashoffset:100'),(.05,'stroke-dashoffset:100'),(.85,'stroke-dashoffset:0'),(1,'stroke-dashoffset:0')])
    ln=[0]
    for a,b in zip(pt,pt[1:]): ln.append(ln[-1]+math.dist(a,b))
    fr=[];last=None
    for (x,y),l,i in zip(pt,ln,range(len(pt))):
        a=pt[min(i+1,len(pt)-1)];b=pt[max(i-1,0)]; an=math.degrees(math.atan2(a[1]-b[1],a[0]-b[0]))
        if last is not None:
            while an-last>180: an-=360
            while an-last<-180: an+=360
        last=an; fr.append((.05+.8*l/ln[-1],f'transform:translate({x:.1f}px,{y:.1f}px) rotate({an:.1f}deg);opacity:1'))
    s.kf('drive',[(0,fr[0][1].replace('opacity:1','opacity:0'))]+[(.03,fr[0][1])]+fr+[(.95,fr[-1][1]),(1,fr[-1][1].replace('opacity:1','opacity:0'))])
    s.kf('ping',[(0,'transform:scale(.6);opacity:.9'),(1,'transform:scale(2.3);opacity:0')])
    gx,gy=ctl[-1]; s.add(f'<g transform="translate({gx} {gy})"><circle class="pulse" r="9" fill="none" stroke="{MINT}" stroke-width="2.5" style="animation:ping 2s ease-out infinite"/><circle r="6" fill="{MINT}"/></g>')
    s.kf('spin',[(1,'transform:rotate(360deg)')])
    s.defs.append(f'<radialGradient id="ld" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="58"><stop offset="0" stop-color="{MINT}" stop-opacity=".6"/><stop offset="1" stop-color="{MINT}" stop-opacity="0"/></radialGradient>')
    x,y=pt[44]; s.add(f'<g style="transform:translate({x:.0f}px,{y:.0f}px);animation:drive 13s linear infinite"><circle r="56" fill="{MINT}" fill-opacity=".06" stroke="{MINT}" stroke-opacity=".3" stroke-dasharray="3 5"/><path d="M0 0L52 -24A57 57 0 0 1 52 24Z" fill="url(#ld)" style="animation:spin 1.8s linear infinite"/>'
      f'<path d="M-9 -12H-3M5 -12H11M-9 12H-3M5 12H11" stroke="{VIOLET}" stroke-width="6" stroke-linecap="round"/><rect x="-14" y="-10" width="28" height="20" rx="5" fill="{TEXT}"/><circle r="5.5" fill="{GREEN}"/><path d="M10 -4V4" stroke="{INDIGO}" stroke-width="3" stroke-linecap="round"/></g>')
PROJ=dict(
 waferlens=(wafer,'sense',MINT,'WaferLens','Finds defects in semiconductor wafer maps, flags patterns it was never trained on, and runs on a custom C++ inference engine.','Python · PyTorch · ONNX Runtime · C++17','A wafer being scanned: an edge defect lights up and an unfamiliar ring is bracketed.'),
 agritwin=(farm,'reason',VIOLET,'AgriTwin','A digital twin of crop fields that corrects its own growth simulation using satellite, weather, and soil data.','Python · FastAPI · WOFOST · Kalman filter','A satellite passes over growing crops while observations pull a simulated growth curve back on track.'),
 maya=(mind,'reason',VIOLET,'MAYA','An AI companion with long-term memory kept outside the language model. Early prototype, with local voice in progress.','Python · FastAPI · SQLite · Kokoro ONNX','A voice orb at the centre of a web of memories that light up as they are recalled.'),
 rover=(rover,'act',MINT,'ROS 2 Rover','A simulated four-wheel robot that maps a space with LiDAR, works out where it is, and drives itself to a goal.','ROS 2 · Gazebo · SLAM Toolbox · Nav2','A small robot drives around obstacles to a goal while its LiDAR sweeps the room.'))
# ---------- what I work on (266 x 330) ----------
def focus(art,name,desc,alt):
    s=card(266,342,f'{name}: {desc}',alt,[(133,100,170,INDIGO,1),(133,340,120,GREEN,.2)]); art(s); s.text(133,222,name,H,18,anchor='middle')
    lines=balance(desc,13.6,216); assert len(lines)<=4,lines
    for i,l in enumerate(lines): s.text(133,250+i*20.5,l,B,13.6,anchor='middle')
    s.close(); return s.out()
def conv(s):
    eye=['0011100','0122210','1233321','1234321','1233321','0122210','0011100']; p=16; x0,y0=36,50
    s.add(''.join(f'<rect x="{x0+c*p}" y="{y0+r*p}" width="14" height="14" rx="3" fill="{VIOLET if v!="4" else MINT}" fill-opacity="{(.1,.3,.55,.9,1)[int(v)]}"/>' for r,row in enumerate(eye) for c,v in enumerate(row)))
    ox,oy,q=178,82,17; T=9; fr=[]
    val=[(.35,.7,.35),(.7,1,.7),(.35,.7,.35)]
    s.kf('cell',[(0,'opacity:0'),(.02,'opacity:1'),(.8,'opacity:1'),(.95,'opacity:0'),(1,'opacity:0')])
    for i in range(9):
        r,c=divmod(i,3); a=i/10.5; v=f'transform:translate({c*2*p}px,{r*2*p}px)'; fr+=[(a,v),(a+.075,v)]
        s.add(f'<rect x="{ox+c*q}" y="{oy+r*q}" width="15" height="15" rx="3" fill="none" stroke="{MINT}" stroke-opacity=".5"/><rect x="{ox+c*q}" y="{oy+r*q}" width="15" height="15" rx="3" fill="{MINT}" fill-opacity="{val[r][c]}" style="animation:cell {T}s linear {a*T-T+.3:.2f}s infinite"/>')
    fr+=[(.95,fr[-1][1]),(1,fr[0][1])]; s.kf('slide',fr)
    s.add(f'<g style="animation:slide {T}s ease-in-out infinite"><rect x="{x0-2}" y="{y0-2}" width="50" height="50" rx="6" fill="{MINT}" fill-opacity=".14" stroke="{MINT}" stroke-width="3"/></g><path d="M153 107H168M163 102L168 107L163 112" fill="none" stroke="{TEXT}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
def orbit(s):
    cx,cy,R=133,107,66; s.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{VIOLET}" stroke-opacity=".45" stroke-width="2" stroke-dasharray="3 7" stroke-linecap="round"/>')
    circ=f'M{cx} {cy-R}a{R} {R} 0 1 1 -.1 0'; s.pulse(circ,6,0,1,MINT,4,14); s.pulse(circ,6,0,1,MINT,4,14,-3)
    s.kf('near',[(0,'transform:scale(1)'),(.08,'transform:scale(1.2)'),(.25,'transform:scale(1)'),(1,'transform:scale(1)')])
    ic=[f'<path d="M-9 -7H9V4H1L-4 9V4H-9Z" fill="none" stroke="{MINT}" stroke-width="2.6" stroke-linejoin="round"/>',
        f'<ellipse cy="-6" rx="9" ry="3.6" fill="none" stroke="{MINT}" stroke-width="2.6"/><path d="M-9 -6V6C-9 11 9 11 9 6V-6M-9 0C-9 5 9 5 9 0" fill="none" stroke="{MINT}" stroke-width="2.6"/>',
        f'<path d="M-8 8L2 -2M9 -5A6 6 0 1 1 3 -10L3 -4L7 -3Z" fill="none" stroke="{MINT}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>']
    for i in range(3):
        a=math.radians(-90+i*120); s.add(f'<g transform="translate({cx+R*math.cos(a):.1f} {cy+R*math.sin(a):.1f})"><g style="animation:near 3s ease-out {i%3:.0f}s infinite"><circle r="21" fill="{NAVY}" stroke="{VIOLET}" stroke-width="2.5"/>{ic[i]}</g></g>')
    s.kf('blink',[(0,'transform:scaleY(1)'),(.92,'transform:scaleY(1)'),(.95,'transform:scaleY(.1)'),(.98,'transform:scaleY(1)'),(1,'transform:scaleY(1)')])
    s.add(f'<g transform="translate({cx} {cy})"><path d="M0 -20V-28" stroke="{TEXT}" stroke-width="3"/><circle cy="-30" r="4" fill="{MINT}"/><rect x="-25" y="-20" width="50" height="40" rx="13" fill="{TEXT}"/><rect x="-18" y="-12" width="36" height="22" rx="9" fill="{NAVY}"/><g style="animation:blink 4s linear infinite"><circle cx="-8" cy="-1" r="4" fill="{MINT}"/><circle cx="8" cy="-1" r="4" fill="{MINT}"/></g></g>')
def hand(s):
    s.add(f'<g transform="translate(133 118)"><path d="M-20 64H20V48H-20Z" fill="{INDIGO}"/><path d="M-28 68H28" stroke="{VIOLET}" stroke-width="7" stroke-linecap="round"/><rect x="-34" y="0" width="66" height="50" rx="14" fill="{INDIGO}" stroke="{VIOLET}" stroke-width="3"/><circle cy="25" cx="-1" r="10" fill="{NAVY}" stroke="{MINT}" stroke-width="4"/>')
    s.kf('curl',[(0,'transform:scaleY(1)'),(.1,'transform:scaleY(.42)'),(.22,'transform:scaleY(1)'),(.6,'transform:scaleY(1)'),(.7,'transform:scaleY(.42)'),(.82,'transform:scaleY(.42)'),(.92,'transform:scaleY(1)'),(1,'transform:scaleY(1)')])
    T=6
    for i,(x,h) in enumerate(((-26,66),(-9,80),(8,74),(25,56))):
        s.add(f'<g transform="translate({x} 2)"><g style="animation:curl{i} {T}s ease-in-out infinite"><path d="M0 0V{-h}" stroke="{TEXT}" stroke-width="12" stroke-linecap="round"/><circle cy="{-h}" r="4" fill="{GREEN}"/><path d="M-6 {-h*.55:.0f}H6" stroke="{INDIGO}" stroke-width="4"/></g><circle r="6.5" fill="{NAVY}" stroke="{MINT}" stroke-width="3"/></g>')
        o=i*.07; s.kf(f'curl{i}',[(0,'transform:scaleY(1)'),(.04+o,'transform:scaleY(1)'),(.11+o,'transform:scaleY(.4)'),(.2+o,'transform:scaleY(1)'),(.6,'transform:scaleY(1)'),(.68,'transform:scaleY(.4)'),(.84,'transform:scaleY(.4)'),(.93,'transform:scaleY(1)'),(1,'transform:scaleY(1)')])
    s.css=[c for c in s.css if not c.startswith('@keyframes curl{')]
    s.kf('thumb',[(0,'transform:rotate(-42deg)'),(.6,'transform:rotate(-42deg)'),(.7,'transform:rotate(-8deg)'),(.84,'transform:rotate(-8deg)'),(.93,'transform:rotate(-42deg)'),(1,'transform:rotate(-42deg)')])
    s.add(f'<g transform="translate(-34 34)"><g style="transform:rotate(-42deg);animation:thumb {T}s ease-in-out infinite"><path d="M0 0V-42" stroke="{TEXT}" stroke-width="12" stroke-linecap="round"/><circle cy="-42" r="4" fill="{GREEN}"/></g><circle r="6.5" fill="{NAVY}" stroke="{MINT}" stroke-width="3"/></g></g>')
FOCUS=dict(
 intelligence=(conv,'Intelligence','Machine learning, deep learning, and computer vision, from training to running on limited hardware.','A kernel slides across an image and fills in a feature map.'),
 agents=(orbit,'Agents','LLM applications, RAG systems, memory, and automation that handles real work.','A small agent passes messages between chat, memory, and tools.'),
 robotics=(hand,'Robotics','ROS 2, Gazebo simulation, autonomous systems, and embedded AI.','A robot hand flexes its fingers one by one, then makes a fist.'))
