from remesh import *
def knee_data(suffix=''):
    c,core,cf=read('hero_core'+suffix); m,robe,rf=read('robe_chest'+suffix); boot,ba,bf=read('robe_boots'+suffix)
    cloth=np.all(np.isin(robe['bone'][rf],[19,20,21,22]),axis=1)
    legs=[10,11,16,17]
    rt=rf[np.all(np.isin(robe['bone'][rf],legs),axis=1)]
    ct=cf[np.all(np.isin(core['bone'][cf],legs),axis=1)]
    bt=bf[np.all(np.isin(ba['bone'][bf],legs),axis=1)]
    anim,w=get_anim(c); colliders=[]
    for ma,wa in zip(anim,w):
        rv=calc(m,robe,ma,wa); cv=calc(c,core,ma,wa); bv=calc(boot,ba,ma,wa)
        colliders.append(bvh(np.concatenate([rv,cv,bv]),np.concatenate([rt,ct+len(rv),bt+len(rv)+len(cv)])))
    return c,m,robe,rf[cloth],anim,w,colliders,rf
def area_test(m,a,tri,anim,w,colliders):
    counts=[]; area=[]
    for ma,wa,coll in zip(anim,w,colliders):
        v=calc(m,a,ma,wa); cloth=bvh(v,tri)
        overlap=coll.overlap(cloth)
        idx=list({p[1] for p in overlap})
        counts.append(len(idx))
        if idx:
            vs=v[tri[idx]]
            area.append(float(np.sum(np.linalg.norm(np.cross(vs[:,1]-vs[:,0],vs[:,2]-vs[:,0]),axis=1)*.5)))
        else: area.append(0.)
    return np.array(counts),np.array(area)
def main():
    c,m,a,tri,anim,w,coll,alltri=knee_data()
    orig,ar=area_test(m,a,tri,anim,w,coll)
    print('original',sum(orig),sum(ar),clip_stats(orig,c['clips']),flush=True)
    candidates=[]
    # optimize the knee problem first, not hidden waist intersections
    for px,py in [(.14,.155),(.145,.175),(.16,.18),(.17,.19),(.18,.205),(.19,.22)]:
        for length in [.43,.48,.53]:
            for bound in [.00,.10,.20]:
                p=(px,py,length,bound,-12.,192.)
                b,f,t=replace(m,a,alltri,p)
                co,ar=area_test(m,b,t,anim,w,coll)
                s=float(sum(ar))
                candidates.append((s,p,co,ar)); print(round(s,4),int(sum(co)),p,flush=True)
    for n,p,co,ar in sorted(candidates,key=lambda x:x[0])[:12]:
        print('BEST',n,p,clip_stats(co,c['clips']),flush=True)
    p=min(candidates,key=lambda x:x[0])[1]
    (ROOT/'knee_params.json').write_text(json.dumps(p))
if __name__=='__main__': main()
