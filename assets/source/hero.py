from kit import *
T=9
def scene(s,ox,oy):
    a=s.add
    a(f'<g transform="translate({ox} {oy})">')
    # floor + labels
    a(f'<path d="M10 440H590" stroke="{INDIGO}" stroke-width="2"/>')
    for x,t,c in ((90,'sense',MINT),(252,'reason',VIOLET),(465,'act',MINT)): s.text(x,466,t,M,19,c,'middle')
    a(f'<path d="M136 460H198M192 455L198 460L192 465M306 460H432M426 455L432 460L426 465" fill="none" stroke="{TEXT}" stroke-opacity=".35" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>')
    # block journey, belt and gaze all derive from these keys
    home,over,pick,lift,carry,drop=(378,250),(322,296),(322,356),(340,280),(420,290),(420,384)
    wrist=track([(0,home),(.47,home),(.54,over),(.59,pick),(.62,pick),(.69,lift),(.77,carry),(.84,drop),(.87,drop),(.94,home),(1,home)],80)
    bx=track([(0,(18,)),(.13,(90,)),(.31,(90,)),(.54,(322,)),(1,(322,))],80)
    wd=dict(wrist); bd=dict(bx); ts=sorted(set(wd)&set(bd))
    def block(t):
        if t<=.62: return bd[t][0],386
        if t>=.84: return 420,414
        return wd[t][0],wd[t][1]+30
    S=(510,318);L=130
    def ik(w):
        dx,dy=w[0]-S[0],w[1]-S[1]; d=math.hypot(dx,dy); base=math.atan2(dy,dx)%(2*math.pi); k=math.acos(d/2/L)
        a1=base+k; ex,ey=S[0]+L*math.cos(a1),S[1]+L*math.sin(a1); a2=math.atan2(w[1]-ey,w[0]-ex)%(2*math.pi)
        a1,a2=math.degrees(a1),math.degrees(a2); return a1,a2-a1,90-a2
    s.css.append('.blk,.j,.gz,.belt,.f1,.f2{animation:%ds linear infinite}'%T)
    tr=lambda t:'transform:translate(%.1fpx,%.1fpx)'%block(t)
    s.kf('blk',[(t,tr(t)+(';opacity:0' if t in(0,1) else '')+(';opacity:1' if t in(min(x for x in ts if x>.02),max(x for x in ts if x<.955)) else '')) for t in ts])
    J=[(t,ik(wd[t])) for t in ts]
    for i in range(3): s.kf(f'j{i}',[(t,f'transform:rotate({v[i]:.1f}deg)') for t,v in J])
    s.kf('gz',[(t,'transform:translate(%.1fpx,%.1fpx)'%((lambda b:(15*(b[0]-90)/math.hypot(b[0]-90,b[1]-150),15*(b[1]-150)/math.hypot(b[0]-90,b[1]-150)))(block(t)))) for t in ts])
    s.kf('belt',[(t,f'stroke-dashoffset:{-bd[t][0]:.1f}') for t in ts])
    g=lambda o,c:[(0,o),(.58,o),(.615,c),(.85,c),(.88,o),(1,o)]
    s.kf('f1',[(t,f'transform:translateY({v}px)') for t,v in g(-7,0)]); s.kf('f2',[(t,f'transform:translateY({v}px)') for t,v in g(7,0)])
    s.kf('beam',[(0,'opacity:0'),(.11,'opacity:0'),(.15,'opacity:1'),(.28,'opacity:1'),(.33,'opacity:0'),(1,'opacity:0')])
    s.kf('scan',[(0,'transform:translateY(0)'),(.14,'transform:translateY(0)'),(.21,'transform:translateY(26px)'),(.28,'transform:translateY(0)'),(1,'transform:translateY(0)')])
    # belt
    a(f'<path d="M24 424V440M150 424V440M276 424V440M340 424V440" stroke="{INDIGO}" stroke-width="6"/><rect x="4" y="400" width="350" height="24" rx="12" fill="{INDIGO}"/>')
    a(f'<path class="belt" d="M12 402H346" stroke="{VIOLET}" stroke-width="3" stroke-dasharray="7.6 7.6" style="animation-name:belt"/>')
    a(''.join(f'<circle cx="{x}" cy="412" r="5" fill="{NAVY}"/>' for x in range(18,350,40)))
    # pallet
    a(f'<path d="M388 431H452" stroke="{GREEN}" stroke-width="6" stroke-linecap="round"/>')
    # eye mount, beam
    s.defs.append(f'<linearGradient id="bm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{MINT}" stop-opacity=".55"/><stop offset="1" stop-color="{MINT}" stop-opacity=".08"/></linearGradient>')
    a(f'<path d="M90 40V104" stroke="{INDIGO}" stroke-width="12"/><path d="M58 40H122" stroke="{VIOLET}" stroke-opacity=".6" stroke-width="5" stroke-linecap="round"/>')
    a(f'<g style="opacity:0;animation:beam {T}s linear infinite"><path d="M90 160L52 400H128Z" fill="url(#bm)"/><path d="M60 373H120" stroke="{MINT}" stroke-width="2.5" stroke-linecap="round" style="animation:scan {T}s ease-in-out infinite"/></g>')
    s.kf('spin',[(1,'transform:rotate(360deg)')])
    a(f'<circle cx="90" cy="150" r="50" fill="{NAVY}" stroke="{INDIGO}" stroke-width="7"/><g transform="translate(90 150)"><circle r="42" fill="none" stroke="{VIOLET}" stroke-width="3" stroke-dasharray="3 8" style="animation:spin 24s linear infinite"/><circle r="33" fill="{INDIGO}"/><g class="gz" style="transform:translate(4px,14px);animation-name:gz"><circle r="17" fill="{MINT}"/><circle r="8" fill="{NAVY}"/><circle cx="-5" cy="-6" r="3.5" fill="{TEXT}"/></g></g>')
    # network
    A=[(178,y) for y in(75,130,185,240)];Bn=[(252,y) for y in(48,103,158,213,268)];C=[(322,y) for y in(103,158,213)]
    seg=lambda p,q:f'M{p[0]} {p[1]}L{q[0]} {q[1]}'
    a(f'<path d="{"".join(seg((140,150),p) for p in A)+"".join(seg(p,q) for p in A for q in Bn)+"".join(seg(p,q) for p in Bn for q in C)}" stroke="{VIOLET}" stroke-opacity=".27" fill="none"/>')
    cab='C400 60 510 120 510 300'
    a(f'<path d="M322 158{cab}" fill="none" stroke="{INDIGO}" stroke-width="5"/>')
    for r in((0,1,0),(1,0,1),(1,3,2),(2,2,0),(3,4,1),(2,3,1)):
        s.pulse(seg((140,150),A[r[0]])+f'L{Bn[r[1]][0]} {Bn[r[1]][1]}L{C[r[2]][0]} {C[r[2]][1]}',T,.22,.45,width=3.5,length=16)
    s.pulse('M322 158'+cab,T,.42,.53,width=5,length=18)
    s.kf('lit',[(0,'opacity:0'),(.05,'opacity:.75'),(.16,'opacity:0'),(1,'opacity:0')])
    for pts,t,c,r in((A,.27,VIOLET,15),(Bn,.34,VIOLET,15),(C,.41,MINT,16)):
        a(f'<g fill="{c}" style="opacity:0;animation:lit {T}s linear {t*T:.2f}s infinite">'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y in pts)+'</g>')
        a(f'<g fill="{c}">'+''.join(f'<circle cx="{x}" cy="{y}" r="6.5"/>' for x,y in pts)+'</g>')
    # block
    a(f'<g class="blk" style="transform:translate(90px,386px);animation-name:blk"><rect x="-14" y="-14" width="28" height="28" rx="5" fill="{MINT}"/><path d="M-6 0L-1 5L7 -5" fill="none" stroke="{NAVY}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></g>')
    # arm
    r=ik(home)
    a(f'<path d="M478 440L490 330H530L542 440Z" fill="{INDIGO}"/><path d="M466 437H554" stroke="{VIOLET}" stroke-width="7" stroke-linecap="round"/><g transform="translate({S[0]} {S[1]})"><g class="j" style="transform:rotate({r[0]:.1f}deg);animation-name:j0">'
      f'<path d="M0 0H{L}" stroke="{VIOLET}" stroke-width="26" stroke-linecap="round"/><path d="M22 0H{L-22}" stroke="{INDIGO}" stroke-width="9" stroke-linecap="round"/><g transform="translate({L} 0)"><g class="j" style="transform:rotate({r[1]:.1f}deg);animation-name:j1">'
      f'<path d="M0 0H{L}" stroke="{TEXT}" stroke-width="18" stroke-linecap="round"/><path d="M24 0H{L-20}" stroke="{INDIGO}" stroke-width="5" stroke-linecap="round"/><g transform="translate({L} 0)"><g class="j" style="transform:rotate({r[2]:.1f}deg);animation-name:j2">'
      f'<path d="M0 0H12" stroke="{VIOLET}" stroke-width="12"/><path d="M13 -21V21" stroke="{VIOLET}" stroke-width="7" stroke-linecap="round"/><path class="f1" d="M14 -18H40" stroke="{MINT}" stroke-width="6" stroke-linecap="round" style="transform:translateY(-7px);animation-name:f1"/><path class="f2" d="M14 18H40" stroke="{MINT}" stroke-width="6" stroke-linecap="round" style="transform:translateY(7px);animation-name:f2"/></g></g>'
      f'<circle r="9" cx="{L}" fill="{INDIGO}" stroke="{TEXT}" stroke-width="4"/></g></g><circle r="11" cx="{L}" fill="{NAVY}" stroke="{MINT}" stroke-width="5"/></g><circle r="15" fill="{NAVY}" stroke="{MINT}" stroke-width="6"/></g>')
    a('</g>')
def name(s,x,y,size,lead,width):
    s.defs.append(f'<linearGradient id="ink" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{TEXT}"/><stop offset=".55" stop-color="{TEXT}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>')
    clip=[]
    for i,w in enumerate(('ANANY','MISHRA')):
        z=min(size,size*width/D.width(w,size)); k=z/D.upm; cx=x; yy=y+i*lead
        for c in w:
            t=f'<path transform="translate({cx:.1f} {yy}) scale({k:.5f} {-k:.5f})" d="{D.path(c)}"'
            s.add(t+f' fill="{TEXT if i==0 else MINT}"/>'); clip.append(t+'/>'); cx+=D.hmtx[D.cmap[ord(c)]][0]*k
    s.defs.append(f'<clipPath id="nm">{"".join(clip)}</clipPath><linearGradient id="sh"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></linearGradient>')
    s.kf('sheen',[(0,'transform:translateX(-260px) skewX(-20deg)'),(.45,f'transform:translateX({width+260}px) skewX(-20deg)'),(1,f'transform:translateX({width+260}px) skewX(-20deg)')])
    s.add(f'<g clip-path="url(#nm)"><g transform="translate({x} {y-size})"><rect class="pulse" width="170" height="{lead+size+40}" fill="url(#sh)" style="transform:translateX(-260px);animation:sheen {T}s ease-in-out infinite"/></g></g>')
TT='Anany Mishra: AI/ML Engineering, Agentic Systems, Robotics'
DD='A robot eye scans a block on a conveyor, a neural network lights up, and a robot arm picks the block up: sense, reason, act.'
def wide():
    s=Svg(1200,490,TT,DD); s.panel(0,0,1200,490,26,[(860,190,360,INDIGO,.95),(1130,430,260,GREEN,.35),(120,500,300,INDIGO,.55)])
    s.text(58,122,'ECE @ NIT Delhi',M,22,MINT); name(s,54,232,104,108,500)
    s.text(58,398,'AI/ML Engineering',BB,23); s.text(58,430,'Agentic Systems · Robotics',BB,23)
    scene(s,590,0); s.close(); return s.out()
def phone():
    s=Svg(640,890,TT,DD); s.panel(0,0,640,890,30,[(300,560,340,INDIGO,.95),(540,800,240,GREEN,.35),(60,40,260,INDIGO,.55)])
    s.text(44,82,'ECE @ NIT Delhi',M,28,MINT); name(s,38,196,112,114,550)
    s.text(44,364,'AI/ML Engineering',BB,29); s.text(44,402,'Agentic Systems · Robotics',BB,29)
    scene(s,20,402); s.close(); return s.out()
