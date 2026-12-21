import sys;PART=int(sys.argv[-1])
exec(open('/home/claude/art/archer.py').read())
engine(416,20); sc.render.threads_mode='FIXED'; sc.render.threads=1
import os
# shot frames sit closer together where things go fast
TS=[0,.04,.08,.12,.16,.2,.24,.28,.31,.34,.37,.40,.43,.46,.49,.52,.56,.61,.66,.664,.672,.685,.70,.73,.77,.82,.86,.90,.94,.97]
jobs=[('w%d_%d'%(d,f),'walk',f/20,d*45) for d in range(8) for f in range(20)]+[('s%d_%d'%(d,f),'shoot',t,d*45) for d in range(8) for f,t in enumerate(TS)]
for i,(n,k,t,a) in enumerate(jobs):
    p=f'/home/claude/art/fr/{n}.png'
    if i%2==PART and not os.path.exists(p): shot(p,k,t,a)
print('DONE')
