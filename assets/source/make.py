import sys,pathlib,hero,cards,extras
A=pathlib.Path(sys.argv[1]); A.mkdir(parents=True,exist_ok=True); w=lambda n,t:(A/f'{n}.svg').write_text(t)
w('hero',hero.wide()); w('hero-phone',hero.phone())
for k,v in cards.PROJ.items(): w('project-'+k,cards.project(*v))
for k,v in cards.FOCUS.items(): w('focus-'+k,cards.focus(*v))
w('toolbox',extras.toolbox(812,False)); w('toolbox-phone',extras.toolbox(400,True))
for k,t in dict(work='What I work on',projects='Featured projects',toolbox='Toolbox',experience='Experience',highlights='Highlights',activity='GitHub activity').items():
    w(f'title-{k}-dark',extras.heading(t,True)); w(f'title-{k}-light',extras.heading(t,False))
for k,v in extras.BTN.items(): w('link-'+k,extras.button(*v))
for k,t in dict(shop='A shopping bag with a tick',sprout='A growing sprout',gears='Turning gears').items(): w('job-'+k,extras.emblem(k,t))
for k,v in extras.HI.items(): w('highlight-'+k,extras.hi(*v))
w('closing',extras.closing(False)); w('closing-phone',extras.closing(True))
