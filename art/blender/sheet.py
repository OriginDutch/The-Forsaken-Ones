exec(open('/home/claude/art/archer.py').read())
engine(416,24)
for d in range(8):
    for f in range(8): shot(f'/home/claude/art/fr/w{d}_{f}.png','walk',f/8,d*45)
    for f,t in enumerate((.05,.2,.38,.7,.82,.95)): shot(f'/home/claude/art/fr/s{d}_{f}.png','shoot',t,d*45)
