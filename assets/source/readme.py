import sys,re,html,pathlib,hero,cards,extras
G='https://github.com/mrvini-exe/'; ST='https://github-stats-extended.vercel.app/api'; RAW='https://raw.githubusercontent.com/mrvini-exe/mrvini-exe/output'
Q='bg_color=0B1020&title_color=34D399&icon_color=818CF8&text_color=CBD5E1&border_color=312E81&border_radius=14'
e=lambda t:html.escape(t,quote=True)
def head(k,t): return f'''<h3 align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/title-{k}-dark.svg" />
  <img src="./assets/title-{k}-light.svg" width="420" alt="{t}" />
</picture>
</h3>'''
def pic(n,w,alt): return f'''<picture>
  <source media="(max-width: 700px)" srcset="./assets/{n}-phone.svg" />
  <img src="./assets/{n}.svg" width="{w}" alt="{e(alt)}" />
</picture>'''
row=lambda x:'<p align="center">\n'+'\n'.join(x)+'\n</p>'
repos=dict(waferlens='WaferLens',agritwin='AgriTwin',maya='maya',rover='ros2-four-wheel-robot-nav-slam')
links=dict(linkedin='https://linkedin.com/in/mishra-anany',email='mailto:masteranany29@gmail.com',instagram='https://instagram.com/alphaanany')
job=lambda k,t,when,d:f'''<img align="left" src="./assets/job-{k}.svg" width="92" alt="" />

**{t}** · {when}{"<br>" if d else ""}{d}

<br clear="left">
'''
md='\n\n'.join([
 '<p align="center">\n'+pic('hero','100%',hero.TT+'. '+hero.DD)+'\n</p>',
 row(f'<a href="{links[k]}"><img src="./assets/link-{k}.svg" height="52" alt="{v[0]}" /></a>' for k,v in extras.BTN.items()),
 "Hi, I'm Anany. I study Electronics and Communication Engineering at **NIT Delhi**, and I like AI best when it leaves the notebook: running on a robot, on a small edge device, or inside a workflow someone uses every day.",
 "Right now I'm building AI agents and automation pipelines at **Next Level Decor**, and leading the **Kinetic Robotics Club** as General Secretary. On the side I'm exploring edge AI, model optimization, and what it takes to deploy models in the real world.",
 "**I'm open to** engineering internships, research collaborations, and open source.",'<br>',
 head('work','What I work on'), row(f'<img src="./assets/focus-{k}.svg" width="266" alt="{e(v[1]+": "+v[2])}" />' for k,v in cards.FOCUS.items()),'<br>',
 head('projects','Featured projects'), row(f'<a href="{G}{repos[k]}"><img src="./assets/project-{k}.svg" width="400" alt="{e(f"{v[3]} ({v[1]}): {v[4]} Built with {v[5]}.")}" /></a>' for k,v in cards.PROJ.items()),'<br>',
 head('toolbox','Toolbox'), '<p align="center">\n'+pic('toolbox','812',extras.ALT)+'\n</p>','<br>',
 head('experience','Experience'),
 job('shop','Software Engineering Intern, Next Level Decor','Oct 2026 – Present','Building AI agents, data validators, and Python automation pipelines for e-commerce, and contributing to AI-powered product visualization. I also work on code reviews, integrations, and deployment releases.')
 +'\n'+job('sprout','Summer Research Intern, IIT (BHU) Varanasi','May – Aug 2026','Agricultural AI and digital twins: crop simulation and monitoring, growth forecasting, yield prediction, and resource optimization.')
 +'\n'+job('gears','Industrial Trainee, PHN Technology','45 days',''),'<br>',
 head('highlights','Highlights'), row(f'<img src="./assets/highlight-{k}.svg" width="266" alt="{e(f"{v[2]}: {v[1]}. {v[3]}")}" />' for k,v in extras.HI.items()),'<br>',
 head('activity','GitHub activity'),
 row([f'<a href="https://github.com/mrvini-exe"><img height="190" src="{ST}?username=mrvini-exe&show_icons=true&include_all_commits=true&hide_rank=true&{Q}" alt="GitHub stats: stars, commits, pull requests, issues, and contributions" /></a>',
      f'<a href="https://github.com/mrvini-exe?tab=repositories"><img height="190" src="{ST}/top-langs/?username=mrvini-exe&layout=compact&langs_count=8&{Q}" alt="Most used languages" /></a>']),
 f'''<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="{RAW}/snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="{RAW}/snake.svg" />
  <img width="812" src="{RAW}/snake.svg" alt="A snake eating its way through my GitHub contribution graph" />
</picture>
</p>''',
 f'<p align="center">\n<a href="{links["email"]}">\n'+pic('closing','812',"Have a hard problem where software meets hardware? Let's talk.")+'\n</a>\n</p>'])+'\n'
pathlib.Path(sys.argv[1]).write_text(md)
