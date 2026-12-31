"""Draws the GitHub activity card from live data. Usage: GITHUB_TOKEN=... python3 stats.py OUTDIR
With the workflow's own token it sees public repos, plus the private contribution count your profile shows.
With a personal token (secret STATS_TOKEN) commits, stars and languages include private repos too."""
import os, sys, json, datetime, pathlib, urllib.request, urllib.parse
from kit import *
LOGIN='mrvini-exe'
ALL=os.environ.get('INCLUDES_PRIVATE_REPOS')=='true'
BASE='''query($login:String!){user(login:$login){createdAt
 pullRequests{totalCount} issues{totalCount}
 repositoriesContributedTo(contributionTypes:[COMMIT,ISSUE,PULL_REQUEST,REPOSITORY]){totalCount}
 repositories(first:100,ownerAffiliations:OWNER,isFork:false,orderBy:{field:PUSHED_AT,direction:DESC}){nodes{stargazerCount languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}
 contributionsCollection{restrictedContributionsCount contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}'''
def years_query(first,last): return 'query($login:String!){user(login:$login){'+' '.join(f'y{y}:contributionsCollection(from:"{y}-01-01T00:00:00Z",to:"{y}-12-31T23:59:59Z"){{restrictedContributionsCount contributionCalendar{{totalContributions}}}}' for y in range(first,last+1))+'}}'
def call(url,token,body=None):
    r=urllib.request.Request(url,json.dumps(body).encode() if body else None,{'Authorization':f'Bearer {token}','Accept':'application/vnd.github+json','User-Agent':'profile-stats'})
    with urllib.request.urlopen(r,timeout=30) as f: d=json.load(f)
    if d.get('errors'): raise SystemExit(f"GitHub API error: {d['errors']}")
    return d
def fetch(token):
    gql=lambda q:call('https://api.github.com/graphql',token,dict(query=q,variables=dict(login=LOGIN)))['data']['user']
    u=gql(BASE); u['years']=gql(years_query(int(u['createdAt'][:4]),datetime.date.today().year))
    u['commits']=call('https://api.github.com/search/commits?per_page=1&q='+urllib.parse.quote(f'author:{LOGIN}'),token)['total_count']; return u
def summarise(u):
    lang={}
    for r in u['repositories']['nodes']:
        for e in r['languages']['edges']: lang[e['node']['name']]=lang.get(e['node']['name'],0)+e['size']
    tot=sum(lang.values()) or 1; c=u['contributionsCollection']; weeks=[sum(d['contributionCount'] for d in w['contributionDays']) for w in c['contributionCalendar']['weeks']]
    return dict(total=sum(y['contributionCalendar']['totalContributions'] for y in u['years'].values()),private=sum(y['restrictedContributionsCount'] for y in u['years'].values()),
      year=c['contributionCalendar']['totalContributions'],weeks=weeks,langs=[(n,100*v/tot) for n,v in sorted(lang.items(),key=lambda x:-x[1])[:8]],
      tiles=[('Commits' if ALL else 'Public commits',u['commits']),('Stars earned',sum(r['stargazerCount'] for r in u['repositories']['nodes'])),('Pull requests',u['pullRequests']['totalCount']),('Issues',u['issues']['totalCount']),('Other repos',u['repositoriesContributedTo']['totalCount'])])
def draw(d,phone,today):
    W,HT=(400,652) if phone else (812,424); n=f"{d['total']:,}"; note='Includes private contributions' if d['private'] else 'Public activity'
    alt=f"GitHub activity: {n} contributions in total, {d['year']:,} in the last 12 months. "+', '.join(f'{k}: {v:,}' for k,v in d['tiles'])+'. Top languages: '+', '.join(f'{k} {v:.1f}%' for k,v in d['langs'])+f'. {note}. Updated {today}.'
    s=Svg(W,HT,alt); s.panel(6,6,W-12,HT-12,20,[(W*.22,90,W*.45,INDIGO,1),(W,HT,W*.35,GREEN,.25)]); L=32; Rt=W-32
    s.kf('grow',[(0,'transform:scaleY(0)'),(1,'transform:scaleY(1)')])
    s.text(L,84,n,D,min(46,46*230/D.width(n,46)),MINT); s.text(L,112,'contributions in total',BB,14.5); s.text(L,134,f"{d['year']:,} in the last 12 months",B,13.2,op=.85)
    # tiles
    if phone: pos=[(L,160,336)]+[(L+(i%2)*172,226+(i//2)*66,164) for i in range(4)]
    else:
        tw=(Rt-292-2*10)/3; pos=[(292,30,2*tw+10),(292+2*(tw+10),30,tw)]+[(292+i*(tw+10),92,tw) for i in range(3)]
    for (k,v),(x,y,tw) in zip(d['tiles'],pos):
        s.add(f'<rect x="{x:.1f}" y="{y}" width="{tw:.1f}" height="{56 if phone else 52}" rx="11" fill="{INDIGO}" fill-opacity=".7" stroke="{VIOLET}" stroke-opacity=".35"/>'); vw=H.width(f'{v:,}',19)
        s.text(x+14,y+(35 if phone else 33),f'{v:,}',H,19,TEXT); s.text(x+tw-13,y+(33 if phone else 31),k,B,min(12.4,12.4*(tw-37-vw)/B.width(k,12.4)),op=.9,anchor='end')
    # weekly bars
    top,base=(396,478) if phone else (178,272); m=max(d['weeks']+[1]); g=(Rt-L)/len(d['weeks']); s.text(L,top-(14 if phone else 10),'Last 12 months, week by week',M,12,VIOLET)
    for i,v in enumerate(d['weeks']):
        h=max(3,(base-top-8)*v/m) ; x=L+i*g
        s.add(f'<g transform="translate({x:.1f} {base})"><rect y="{-h:.1f}" width="{g*.68:.1f}" height="{h:.1f}" rx="{min(2.5,g*.3):.1f}" fill="{MINT if v else VIOLET}" fill-opacity="{1 if v>=m*.25 else .7 if v else .3}" style="animation:grow .7s ease-out {i*.018:.2f}s backwards"/></g>')
    # languages
    y=506 if phone else 312; s.text(L,y,'Languages' if ALL else 'Languages in public repos',M,12,VIOLET); shades=[(MINT,1),(VIOLET,1),(TEXT,1),(GREEN,1),(VIOLET,.5),(MINT,.5),(TEXT,.5),(INDIGO,1)]
    s.defs.append(f'<clipPath id="lb"><rect x="{L}" y="{y+12}" width="{Rt-L}" height="12" rx="6"/></clipPath>'); s.add('<g clip-path="url(#lb)">'); x=L; full=sum(p for _,p in d['langs']) or 1
    for (k,p),(c,o) in zip(d['langs'],shades): q=(Rt-L)*p/full; s.add(f'<rect x="{x:.1f}" y="{y+12}" width="{max(1,q-1.5):.1f}" height="12" fill="{c}" fill-opacity="{o}"/>'); x+=q
    s.add('</g>'); cols=2 if phone else 4; cw=(Rt-L)/cols
    for i,((k,p),(c,o)) in enumerate(zip(d['langs'],shades)):
        x,yy=L+(i%cols)*cw,y+46+(i//cols)*(19 if phone else 23); t=f'{k} {p:.1f}%'; s.add(f'<circle cx="{x+5}" cy="{yy-4}" r="5" fill="{c}" fill-opacity="{o}"'+(f' stroke="{VIOLET}"' if c==INDIGO else '')+'/>'); s.text(x+17,yy,t,B,min(12.6,12.6*(cw-22)/B.width(t,12.6)))
    f=f'{note} · Updated {today}'
    if phone: s.text(W/2,HT-16,f,M,10,TEXT,'middle',op=.75)
    else: s.text(Rt,HT-22,f,M,11,TEXT,'end',op=.75)
    s.close(); return s.out()
def main(out,u):
    out=pathlib.Path(out); out.mkdir(parents=True,exist_ok=True); t=datetime.date.today(); today=f'{t.day} {t:%b %Y}'; d=summarise(u)
    (out/'stats.svg').write_text(draw(d,False,today)); (out/'stats-phone.svg').write_text(draw(d,True,today)); print({k:v for k,v in d.items() if k!='weeks'})
if __name__=='__main__': main(sys.argv[1],fetch(os.environ['GITHUB_TOKEN']))
