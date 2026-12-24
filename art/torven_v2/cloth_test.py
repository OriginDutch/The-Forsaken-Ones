"""Evaluate robe/leg intersections in the actual packed game models.
Run with Blender's Python for BVH triangle checks."""
import numpy as np, base64,json,sys,os
from pathlib import Path
from mathutils.bvhtree import BVHTree
from mathutils import Vector
ROOT=Path(__file__).resolve().parent
BASE=ROOT/'baseline/models'
OUT=ROOT.parent.parent/'assets/models'
DT=np.dtype([('p','<i2',(3,)),('bone','u1'),('mat','u1'),('n','i1',(3,)),('ao','u1'),('da','i1',(3,)),('cl','u1'),('db','i1',(3,)),('o','u1')])
def read(name,folder=BASE):
    m=json.loads((folder/(name+'.json')).read_text())
    a=np.frombuffer(base64.b64decode(m['v']),DT).copy()
    f=np.frombuffer(base64.b64decode(m['i']),'<u2').reshape(-1,3)
    return m,a,f
def calc(m,a,mat,w):
    p=a['p'].astype(float)*m['scale']/32767
    da=a['da'].astype(float)*m['wave']/127
    db=a['db'].astype(float)*m['wave']/127
    p=p+da*w[a['cl']*2,None]+db*w[a['cl']*2+1,None]
    r=mat[a['bone']]
    return np.einsum('vij,vj->vi',r[:,:,:3],p)+r[:,:,3]
def bvh(v,f):
    return BVHTree.FromPolygons(v.tolist(),f.tolist(),all_triangles=True,epsilon=0.0)
def get_anim(m):
    a=np.frombuffer(base64.b64decode(m['anim']),'<f4').reshape(-1,23*12+16)
    return a[:,:23*12].reshape(-1,23,3,4),a[:,23*12:]
def clip_stats(counts,clips):
    return {name:(int(np.sum(counts[start:start+n]>0)),int(sum(counts[start:start+n])),int(max(counts[start:start+n]))) for name,(start,n,_) in clips.items()}
def load_data(suffix=''):
    c,core,cf=read('hero_core'+suffix); m,robe,rf=read('robe_chest'+suffix); boot,ba,bf=read('robe_boots'+suffix)
    # identify garment panels by original joint binding (seam/facing uses same joint)
    cloth=np.all(np.isin(robe['bone'][rf],[19,20,21,22]),axis=1)
    # only triangles of trousers, boots and leg skin.
    legs=[9,10,11,15,16,17]
    rt=rf[np.all(np.isin(robe['bone'][rf],legs),axis=1)]
    ct=cf[np.all(np.isin(core['bone'][cf],legs),axis=1)]
    bt=bf[np.all(np.isin(ba['bone'][bf],legs),axis=1)]
    anim,w=get_anim(c)
    colliders=[]
    for ma,wa in zip(anim,w):
        rv=calc(m,robe,ma,wa); cv=calc(c,core,ma,wa); bv=calc(boot,ba,ma,wa)
        colliders.append(bvh(np.concatenate([rv,cv,bv]),np.concatenate([rt,ct+len(rv),bt+len(rv)+len(cv)])))
    return c,m,robe,rf[cloth],anim,w,colliders,rf
def test(m,a,tri,anim,w,colliders):
    counts=[]
    for ma,wa,coll in zip(anim,w,colliders):
        v=calc(m,a,ma,wa); cloth=bvh(v,tri)
        # Unique cloth triangles with an intersection.
        overlaps=coll.overlap(cloth)
        counts.append(len({p[1] for p in overlaps}))
    return np.array(counts)
rest={1:(0,0,0),9:(.10,0,-.02),15:(-.10,0,-.02),19:(0,-.08,0),20:(0,.10,.02),21:(.13,0,0),22:(-.13,0,0)}
def rebind(m,orig,top,mid,lower,fb):
    a=orig.copy(); p=a['p'].astype(float)*m['scale']/32767
    for b,new in [(21,9),(22,15),(19,1),(20,1)]:
        mask=orig['bone']==b; z=p[:,2]+rest[b][2]
        if b in [21,22]:
            # Upper edge follows pelvis; transition row follows legacy cloth joint;
            # hem follows the actual leg instead of lagging behind it.
            dest=np.where(z>top,1,np.where(z>mid,b,new)) if lower else np.where(z>top,1,b)
        else:
            dest=np.where(z>fb,1,b)
        for target in np.unique(dest[mask]):
            ids=mask & (dest==target)
            a['bone'][ids]=target
            dp=p[ids]+np.asarray(rest[b])-np.asarray(rest[target])
            a['p'][ids]=np.rint(dp/m['scale']*32767).astype('<i2')
    return a
if __name__=='__main__':
    c,m,a,tri,anim,w,coll,alltri=load_data()
    orig=test(m,a,tri,anim,w,coll)
    print('original',clip_stats(orig,c['clips']),sum(orig),flush=True)
    # Candidate assignments, using exact packed-mesh collision tests.
    results=[]
    for top in [-.015,-.055,-.095,-.145]:
        for mid in [top,-.12,-.20,-.26]:
            if mid>top: continue
            for fb in [.20,-.04]:
                b=rebind(m,a,top,mid,True,fb)
                co=test(m,b,tri,anim,w,coll)
                results.append((int(sum(co)),top,mid,fb,co))
    for n,top,mid,fb,co in sorted(results,key=lambda x:x[0])[:12]:
        print(n,top,mid,fb,clip_stats(co,c['clips']),flush=True)
