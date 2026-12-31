from kit import *
from cards import card,balance
ICON=HERE/'npm/node_modules/simple-icons/icons'
def logo(n): return re.search(r' d="([^"]+)"',(ICON/f'{n}.svg').read_text())[1]
TOOLS=[('Languages',[('Python','python'),('C++','cplusplus'),('Kotlin','kotlin')]),
('ML and vision',[('PyTorch','pytorch'),('TensorFlow','tensorflow'),('Scikit-Learn','scikitlearn'),('OpenCV','opencv'),('YOLOv8','yolo'),('ONNX','onnx')]),
('LLMs and agents',[('LLM Applications',0),('RAG',0),('AI Agents',0),('AI Automation',0)]),
('Data and MLOps',[('NumPy','numpy'),('Pandas','pandas'),('MLflow','mlflow'),('DagsHub',0)]),
('Robotics and edge',[('ROS 2','ros'),('Gazebo',0),('Jetson Nano','nvidia'),('Raspberry Pi','raspberrypi'),('ESP32','espressif'),('Arduino','arduino')]),
('Backend and data',[('FastAPI','fastapi'),('REST APIs',0),('PostgreSQL','postgresql'),('MongoDB','mongodb'),('SQLite','sqlite'),('AWS S3',0)]),
('Mobile and tools',[('Android Studio','androidstudio'),('Jetpack Compose','jetpackcompose'),('Docker','docker'),('Linux','linux'),('Git','git'),('GitHub','github'),('VS Code',0)])]
ALT='Toolbox. '+' '.join(f"{c}: {', '.join(t for t,_ in ts)}." for c,ts in TOOLS)
def toolbox(W,phone):
    fs,ch,gap=(13.5,32,8) if not phone else (13.5,32,8)
    x0=62 if phone else 232; right=W-26; rows=[]; y=34
    for c,ts in TOOLS:
        ly=y; 
        if phone: y+=28
        x=x0; chips=[]
        for t,i in ts:
            w=B.width(t,fs)+44
            if x+w>right: x=x0; y+=ch+gap
            chips.append((x,y,w,t,i)); x+=w+gap
        rows.append((c,ly,chips)); y+=ch+(24 if phone else 22)
    Hh=round(y+8); s=Svg(W,Hh,ALT); s.panel(6,6,W-12,Hh-12,20,[(W*.75,Hh*.25,W*.42,INDIGO,.9),(60,Hh,W*.3,GREEN,.28)])
    sx=34; node=lambda ly:ly+(8 if phone else ch/2)
    ys=[node(r[1]) for r in rows]; spine=f'M{sx} 6V{Hh-6}'
    s.add(f'<path d="{spine}" stroke="{INDIGO}" stroke-width="4"/>'); T=7; s.pulse(spine,T,0,.75,MINT,4,8)
    s.kf('lit',[(0,'opacity:0'),(.03,'opacity:1'),(.3,'opacity:.0'),(1,'opacity:0')])
    for (c,ly,chips),ny in zip(rows,ys):
        t=(ny/Hh)*.75*T*.95; d=f'animation:lit {T}s linear {t-T:.2f}s infinite'
        if not phone: s.add(f'<path d="M{sx} {ny}H50M{66+BB.width(c,15):.0f} {ny}H{x0-8}" stroke="{INDIGO}" stroke-width="2"/>')
        s.add(f'<circle cx="{sx}" cy="{ny}" r="13" fill="{MINT}" fill-opacity=".35" style="opacity:0;{d}"/><circle cx="{sx}" cy="{ny}" r="6.5" fill="{NAVY}" stroke="{MINT}" stroke-width="3"/>')
        if phone: s.text(62,ny+5,c,BB,15.5,TEXT)
        else:
            s.text(58,ny+5.3,c,BB,15,TEXT)
        for x,y,w,t2,i in chips:
            s.add(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ch}" rx="9" fill="{INDIGO}" fill-opacity=".8" stroke="{VIOLET}" stroke-opacity=".45"/><rect class="pulse" x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ch}" rx="9" fill="none" stroke="{MINT}" stroke-width="2" style="opacity:0;{d}"/>')
            s.add(f'<path transform="translate({x+11:.1f} {y+8}) scale(.6667)" d="{logo(i)}" fill="{MINT}"/>' if i else f'<path transform="translate({x+19:.1f} {y+16})" d="M0 -7L6.1 -3.5V3.5L0 7L-6.1 3.5V-3.5Z" fill="none" stroke="{MINT}" stroke-width="2.4" stroke-linejoin="round"/>')
            s.text(x+33,y+20.8,t2,B,fs)
    s.close(); return s.out()
def heading(t,dark):
    ink,wire,glow=(TEXT,VIOLET,MINT) if dark else (INDIGO,VIOLET,GREEN)
    W=420; s=Svg(W,64,t); w=H.width(t,20); a=(W-w)/2-18; b=(W+w)/2+18; s.text(W/2,40,t,H,20,ink,'middle')
    for d in (f'M4 48H22L38 33H{a-7:.0f}',f'M{b+7:.0f} 33H{W-38}L{W-22} 18H{W-4}'):
        s.add(f'<path d="{d}" fill="none" stroke="{wire}" stroke-opacity=".55" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
    s.pulse(f'M4 48H22L38 33H{a-7:.0f}',5,0,.3,glow,3.5,22); s.pulse(f'M{b+7:.0f} 33H{W-38}L{W-22} 18H{W-4}',5,.4,.7,glow,3.5,22)
    for x in(a,b): s.add(f'<circle cx="{x:.0f}" cy="33" r="5.5" fill="none" stroke="{glow}" stroke-width="3"/>')
    return s.out()
def button(t,icon):
    w=round(BB.width(t,15)+70); s=Svg(w+8,52,t); s.add(f'<rect x="4" y="4" width="{w}" height="44" rx="22" fill="{NAVY}" stroke="{MINT}" stroke-width="2"/><g transform="translate(21 16)" fill="{MINT}">{icon}</g>'); s.text(52,31.4,t,BB,15); return s.out()
BTN=dict(linkedin=('LinkedIn',f'<rect width="20" height="20" rx="4"/><path d="M5.5 8.2V15.5M9.6 15.5V8.2M9.6 11.4C9.6 7.6 14.9 7.6 14.9 11.4V15.5" fill="none" stroke="{NAVY}" stroke-width="2.3"/><circle cx="5.5" cy="5" r="1.5" fill="{NAVY}"/>'),
 email=('Email',f'<rect x="0" y="2" width="20" height="16" rx="3.5"/><path d="M3 6.2L10 11.6L17 6.2" fill="none" stroke="{NAVY}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'),
 instagram=('Instagram',f'<path transform="scale(.8333)" d="{logo("instagram")}"/>'))
# ---------- experience emblems ----------
def emblem(kind,title):
    s=Svg(104,104,title); s.panel(4,4,96,96,24,[(52,40,60,INDIGO,1)],dots=False); g='<g transform="translate(52 52)">'
    if kind=='shop':
        s.kf('tick',[(0,'stroke-dashoffset:0'),(.7,'stroke-dashoffset:0'),(.72,'stroke-dashoffset:30'),(.82,'stroke-dashoffset:0'),(1,'stroke-dashoffset:0')])
        s.add(g+f'<path d="M-24 -10H24L20 28H-20Z" fill="{INDIGO}" stroke="{VIOLET}" stroke-width="3.5" stroke-linejoin="round"/><path d="M-11 -4V-14A11 11 0 0 1 11 -14V-4" fill="none" stroke="{TEXT}" stroke-width="3.5" stroke-linecap="round"/><path d="M-9 11L-2 18L10 5" fill="none" stroke="{MINT}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="30" style="animation:tick 4s ease-out infinite"/></g>')
    elif kind=='sprout':
        s.kf('sway',[(0,'transform:rotate(-5deg)'),(.5,'transform:rotate(5deg)'),(1,'transform:rotate(-5deg)')])
        s.add(g+f'<path d="M-28 26H28" stroke="{VIOLET}" stroke-width="4" stroke-linecap="round"/><g transform="translate(0 26)"><g style="animation:sway 4s ease-in-out infinite"><path d="M0 0V-34" stroke="{TEXT}" stroke-width="4" stroke-linecap="round"/><path d="M0 -20C4 -38 18 -44 28 -44C28 -30 18 -18 0 -20Z" fill="{MINT}"/><path d="M0 -10C-4 -26 -16 -32 -26 -32C-26 -18 -16 -8 0 -10Z" fill="{GREEN}"/></g></g><circle cx="-16" cy="-24" r="4.5" fill="{VIOLET}"/><path d="M-12 -24H0" stroke="{VIOLET}" stroke-width="1.5" stroke-dasharray="2 3"/></g>')
    else:
        s.kf('spin',[(1,'transform:rotate(360deg)')]); s.kf('nips',[(1,'transform:rotate(-360deg)')])
        gear=lambda r,n,c,st:f'<g style="animation:{st}">'+''.join(f'<path d="M0 {-r}V{-r-6}" transform="rotate({360/n*i:.1f})" stroke="{c}" stroke-width="7"/>' for i in range(n))+f'<circle r="{r-2}" fill="{NAVY}" stroke="{c}" stroke-width="6"/></g>'
        s.add(g+f'<g transform="translate(-9 8)">{gear(18,8,VIOLET,"spin 8s linear infinite")}<circle r="6" fill="{TEXT}"/></g><g transform="translate(19 -18)">{gear(10,6,MINT,"nips 6s linear infinite")}<circle r="3.5" fill="{TEXT}"/></g></g>')
    s.close(); return s.out()
# ---------- highlights (266 x 268) ----------
def hi(art,big,where,desc,alt):
    s=card(266,292,f'{where}: {big}. {desc}',alt,[(133,70,150,INDIGO,1),(133,292,110,GREEN,.25)]); art(s)
    z=min(19,19*224/H.width(big,19)); s.text(133,150,big,H,z,MINT,'middle'); s.text(133,175,where,BB,13.4,TEXT,'middle')
    for i,l in enumerate(balance(desc,13,216)): s.text(133,203+i*19.5,l,B,13,anchor='middle')
    s.close(); return s.out()
def waste(s):
    s.kf('box',[(0,'opacity:0;transform:scale(1.35)'),(.12,'opacity:1;transform:scale(1)'),(.85,'opacity:1;transform:scale(1)'),(1,'opacity:0;transform:scale(1)')])
    items=[(66,f'<path d="M-5 -26H5V-17C5 -12 12 -11 12 -3V22Q12 26 8 26H-8Q-12 26 -12 22V-3C-12 -11 -5 -12 -5 -17Z" fill="{VIOLET}"/><path d="M-12 4H12V14H-12Z" fill="{INDIGO}"/><path d="M-6 -27H6" stroke="{TEXT}" stroke-width="5"/>',22,34),
     (133,f'<path d="M-15 -16H15L11 26H-11Z" fill="{TEXT}"/><path d="M-13.5 0H13.5L12.4 11H-12.4Z" fill="{GREEN}"/><path d="M-18 -17H18" stroke="{TEXT}" stroke-width="5" stroke-linecap="round"/>',25,34),
     (200,f'<path d="M-20 -8L0 -16L20 -8V20L0 28L-20 20Z" fill="{INDIGO}" stroke="{VIOLET}" stroke-width="2.5" stroke-linejoin="round"/><path d="M-20 -8L0 0L20 -8M0 0V28" fill="none" stroke="{VIOLET}" stroke-width="2.5" stroke-linejoin="round"/>',27,34)]
    for i,(x,a,bw,bh) in enumerate(items):
        s.add(f'<g transform="translate({x} 72)">{a}<g style="animation:box 5s ease-out {i*.7:.1f}s infinite both"><path d="M{-bw} {-bh+10}V{-bh}H{-bw+10}M{bw-10} {-bh}H{bw}V{-bh+10}M{bw} {bh-10}V{bh}H{bw-10}M{-bw+10} {bh}H{-bw}V{bh-10}" fill="none" stroke="{MINT}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
def ten(s):
    s.kf('rise',[(0,'transform:scaleY(.72)'),(.5,'transform:scaleY(1)'),(1,'transform:scaleY(.72)')])
    for i in range(10):
        h=26+i*5.4; s.add(f'<g transform="translate({39+i*20.9:.1f} 108)"><path d="M0 -6V{-h:.0f}" stroke="{MINT if i%2 else VIOLET}" stroke-width="12" stroke-linecap="round" style="animation:rise 2.6s ease-in-out {i*.16-3:.2f}s infinite"/></g>')
def soccer(s):
    s.add(f'<path d="M26 106H240" stroke="{VIOLET}" stroke-width="3" stroke-linecap="round"/><path d="M206 106V58H238V106M206 74H238M206 90H238M217 58V106M228 58V106" fill="none" stroke="{TEXT}" stroke-opacity=".55" stroke-width="2"/>')
    s.kf('bot',[(0,'transform:translateX(0)'),(.3,'transform:translateX(56px)'),(.4,'transform:translateX(50px)'),(.8,'transform:translateX(50px)'),(1,'transform:translateX(0)')])
    s.kf('ball',[(0,'transform:translate(0,0)'),(.29,'transform:translate(0,0)'),(.4,'transform:translate(52px,-28px)'),(.52,'transform:translate(92px,0)'),(.8,'transform:translate(92px,0)'),(.81,'transform:translate(92px,0);opacity:0'),(.82,'transform:translate(0,0);opacity:0'),(.92,'transform:translate(0,0);opacity:1'),(1,'transform:translate(0,0)')])
    s.add(f'<g style="animation:bot 5s ease-in-out infinite"><path d="M58 52V42" stroke="{TEXT}" stroke-width="3"/><circle cx="58" cy="40" r="4" fill="{MINT}"/><rect x="34" y="52" width="48" height="36" rx="10" fill="{TEXT}"/><rect x="50" y="60" width="28" height="15" rx="7" fill="{NAVY}"/><circle cx="60" cy="67.5" r="3.2" fill="{MINT}"/><circle cx="70" cy="67.5" r="3.2" fill="{MINT}"/><path d="M82 84L90 90" stroke="{VIOLET}" stroke-width="5" stroke-linecap="round"/><circle cx="44" cy="95" r="10" fill="{NAVY}" stroke="{VIOLET}" stroke-width="5"/><circle cx="72" cy="95" r="10" fill="{NAVY}" stroke="{VIOLET}" stroke-width="5"/></g>')
    s.add(f'<g transform="translate(130 95)"><g style="animation:ball 5s linear infinite"><circle r="10" fill="{MINT}"/><path d="M0 -4.5L4.3 -1.4L2.6 3.6H-2.6L-4.3 -1.4Z" fill="{NAVY}"/></g></g>')
HI=dict(india=(waste,'Grand Finale','India Innovates 2026','Presented an AI-based waste detection solution to MCD officials.','Bounding boxes lock on to a bottle, a cup, and a carton.'),
 kiet=(ten,'Top 10 Finalist','KIET Ghaziabad Hackathon','Made it to the final ten.','Ten glowing bars.'),
 club=(soccer,'General Secretary','Kinetic Robotics Club, NIT Delhi','Leading technical initiatives and helping run hackathons, ideathons, robo races, and robo soccer.','A small robot scores a goal.'))
def closing(phone):
    W,Hh=(400,250) if phone else (812,210); q='Have a hard problem where software meets hardware?'
    s=Svg(W,Hh,q+" Let's talk.",'A smooth wave and a square wave meet at a glowing button.'); s.panel(6,6,W-12,Hh-12,22,[(W/2,Hh*.72,W*.36,INDIGO,1),(W-40,Hh,W*.3,GREEN,.3)])
    if phone: s.text(W/2,58,'Have a hard problem where',BB,19,TEXT,'middle'); s.text(W/2,86,'software meets hardware?',BB,19,TEXT,'middle')
    else: s.text(W/2,64,q,BB,22,TEXT,'middle')
    y=Hh-74; bw=86; a,b=W/2-bw,W/2+bw; n=2 if phone else 5; st=(a-6)/n/2
    sine=f'M6 {y}'+''.join(f'q{st/2:.1f} {-34 if i%2==0 else 34} {st:.1f} 0' for i in range(2*n))
    st2=(W-6-b)/n/2; sq=f'M{b} {y}'+''.join(f'v{-15 if i%2==0 else 15}h{st2:.1f}v{15 if i%2==0 else -15}' for i in range(2*n))
    rev=f'M{W-6} {y}'+''.join(f'v{15 if i%2==0 else -15}h{-st2:.1f}v{-15 if i%2==0 else 15}' for i in range(2*n))
    s.add(f'<path d="{sine}" fill="none" stroke="{VIOLET}" stroke-opacity=".5" stroke-width="2.5"/><path d="{sq}" fill="none" stroke="{VIOLET}" stroke-opacity=".5" stroke-width="2.5" stroke-linejoin="round"/>')
    s.pulse(sine,3.6,0,.7,MINT,4,12); s.pulse(rev,3.6,0,.7,MINT,4,12)
    s.kf('glow',[(0,'opacity:.15;transform:scale(1)'),(.62,'opacity:.15;transform:scale(1)'),(.72,'opacity:.6;transform:scale(1.08)'),(1,'opacity:.15;transform:scale(1)')])
    s.add(f'<g transform="translate({W/2} {y})"><rect x="{-bw-7}" y="-35" width="{2*bw+14}" height="70" rx="35" fill="{MINT}" style="opacity:.15;animation:glow 3.6s ease-out infinite"/><rect x="{-bw}" y="-28" width="{2*bw}" height="56" rx="28" fill="{MINT}"/></g>')
    s.text(W/2-12,y+6.5,"Let's talk",H,18,NAVY,'middle'); s.add(f'<path d="M{W/2+53} {y}H{W/2+68}M{W/2+62} {y-6}L{W/2+68} {y}L{W/2+62} {y+6}" fill="none" stroke="{NAVY}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    s.close(); return s.out()
