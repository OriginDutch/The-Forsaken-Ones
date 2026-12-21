exec(open('/home/claude/art/archer.py').read())
import time;engine(560,48)
for i,(k,t,d) in enumerate([('walk',.2,0),('walk',.2,40),('shoot',.7,0),('shoot',.7,55),('walk',.7,-90),('shoot',.7,180)]):
    a=time.time();shot(f'/home/claude/art/l{i}.png',k,t,d);print(round(time.time()-a,1))
