import json,base64,numpy as np,sys
DT=np.dtype([('p','<i2',3),('bone','u1'),('mat','u1'),('n','i1',3),('ao','u1'),('da','i1',3),('cl','u1'),('db','i1',3),('o','u1')])
NAMES=['BONE','IRON','LEATHER','CLOTH','WOOD','STRING','HOLE','EYE','FEATHER','SKIN','ROBE','STEEL','BRASS','STONE','GHOST','FLAME','DIRT','MOSS','LEAF','BARK','THATCH','SAND','SNOW','ICE','OBSIDIAN','LAVA','CRYSTAL','HAY','PLASTER','TILE','PINE','DEADWOOD','MARBLE','RUST']
def load(n):
    d=json.load(open(f'out/{n}.json'));a=np.frombuffer(base64.b64decode(d['v']),DT).copy();return d,a
if sys.argv[1]=='show':
    for n in sys.argv[2:]:
        d,a=load(n);u,c=np.unique(a['mat'],return_counts=True);print(n,{NAMES[x]:int(k) for x,k in zip(u,c)})
else:
    src,dst=NAMES.index(sys.argv[2]),NAMES.index(sys.argv[3])
    for n in sys.argv[4:]:
        for f in (n,n+'_low'):
            try:d,a=load(f)
            except FileNotFoundError:continue
            a['mat'][a['mat']==src]=dst;d['v']=base64.b64encode(a.tobytes()).decode();json.dump(d,open(f'out/{f}.json','w'));print('fixed',f)
