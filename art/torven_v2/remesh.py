"""Generate a slit coat with pelvis-anchored waist and thigh-driven lower panels.
The existing game stores one joint per vertex. A connected mesh spans the joints;
no shader, animation frame, or skeleton format changes are needed.
"""
from cloth_test import *
import math, shutil
def normals(v,fs):
    n=np.zeros_like(v)
    for f in fs:
        a,b,c=v[f]; no=np.cross(b-a,c-a)
        if np.linalg.norm(no)>1e-8: n[f]+=no
    l=np.linalg.norm(n,axis=1)
    return n/np.maximum(l[:,None],1e-8)
def create_panel(m,sign,params,low=False):
    flare_x,flare_y,length,top_bound,front_a,back_a=params
    C=12 if low else 24; Q=6 if low else 10
    v=[];bones=[];channels=[]
    for j in range(Q+1):
        t=j/Q
        # The garment begins as one continuous waist circumference; lower half
        # becomes a separate arc around the thigh to clear the knee.
        u=min(1,max(0,(t-.08)/.54)); u=u*u*(3-2*u)
        for i in range(C+1):
            f=i/C
            a=math.radians((12+(front_a-12)*u)+(156+(back_a-front_a-156)*u)*f)
            c,s=math.cos(a),math.sin(a)
            rx=.162*(1-u)+flare_x*u
            ry=.146*(1-u)+flare_y*u
            cx=.10*u
            # Longer at front and side, taper up at back so a bending shin can pass.
            hem=length-.14*max(0,-c)**2
            z=.047-(.047+hem)*t
            fold=1+(0.012+0.025*t)*math.sin(f*math.pi*6+sign*.8)
            x=sign*(cx+rx*s*fold); y=.01-ry*c*fold
            v.append([x,y,z])
            bone=1 if t<=top_bound else 9 if sign==1 else 15
            bones.append(bone); channels.append(2 if sign==1 else 3)
    v=np.array(v); bones=np.array(bones); channels=np.array(channels)
    fs=[];materials=[]
    for j in range(Q):
        for i in range(C):
            a=j*(C+1)+i; b=a+1;c=a+C+1;d=c+1
            pair=[(a,c,d),(a,d,b)] if sign==1 else [(a,d,c),(a,b,d)]
            fs.extend(pair); materials.extend([10 if i==0 else 31]*2)
    fs=np.array(fs)
    # Set normal exterior using radial direction; reverse winding if needed.
    n=normals(v,fs)
    if np.mean(n[:,0]*sign)<0: fs=fs[:,::-1];n=-n
    # Double-sided with narrow thickness and edge triangles; same bound joints for both layers.
    nv=len(v); outer=v.copy(); inner=v-n*.006
    vv=np.vstack((outer,inner)); bb=np.tile(bones,2); cc=np.tile(channels,2)
    nn=np.vstack((n,-n)); ff=np.vstack((fs,fs[:,::-1]+nv)); mm=list(materials)*2
    border=[]
    for i in range(C): border.append((i+1,i));border.append((Q*(C+1)+i,Q*(C+1)+i+1))
    for j in range(Q): border.append((j*(C+1),(j+1)*(C+1)));border.append(((j+1)*(C+1)+C,j*(C+1)+C))
    if sign<0: border=[(b,a) for a,b in border]
    side=[]
    for a,b in border: side += [(a,b,b+nv),(a,b+nv,a+nv)]
    ff=np.vstack((ff,np.array(side))); mm+= [2]*len(side)
    # material ID is stored per vertex. Duplicate shared border vertices only where required.
    new_idx={}; verts=[]; tris=[]
    for f,mat in zip(ff,mm):
        t=[]
        for i in f:
            k=(int(i),mat)
            if k not in new_idx:
                new_idx[k]=len(verts); verts.append(k)
            t.append(new_idx[k])
        tris.append(t)
    ix=np.array([i for i,mat in verts]); ma=np.array([mat for i,mat in verts]); a=np.zeros(len(ix),DT)
    a['bone']=bb[ix];a['mat']=ma; a['cl']=cc[ix]
    rel=vv[ix]-np.array([rest[int(b)] for b in bb[ix]])
    a['p']=np.rint(rel/m['scale']*32767).astype('<i2')
    a['n']=np.rint(nn[ix]*127).astype(np.int8)
    a['ao']=np.clip(194+(1-np.clip(-vv[ix,2]/length,0,1))*-22,0,255).astype('u1')
    a['o']=(np.arange(len(ix))*7%240).astype('u1')
    # Reduce existing wave amplitude significantly: the leg movement drives the coat.
    # Fade ripples toward the fixed top, and use the exact same displacement across material seam vertices.
    t=np.clip(-vv[ix,2]/length,0,1)
    phase=vv[ix,1]*8
    for field,wv in [('da',np.cos(phase)),('db',np.sin(phase))]:
        delta=nn[ix]*.0045*t[:,None]**1.4*wv[:,None]
        # Inside shell moves in same radial direction as outside so thickness remains intact.
        delta[ix>=nv]*=-1
        a[field]=np.clip(np.rint(delta/m['wave']*127),-127,127).astype('i1')
    return a,np.array(tris)
def replace(m,a,tri,params,low=False):
    # All original coat panels/tabs were on four dedicated cloth joints.
    # Preserve all other vertices and faces bit-for-bit.
    cloth=np.isin(a['bone'],[19,20,21,22])
    keep=~cloth; ids=np.where(keep)[0]
    remap=np.full(len(a),-1);remap[ids]=np.arange(len(ids))
    f=remap[tri[np.all(keep[tri],axis=1)]]
    x=a[ids]; parts=[]
    for sign in [1,-1]:
        b,g=create_panel(m,sign,params,low)
        parts.append(g+len(x)); x=np.concatenate((x,b))
    return x,np.concatenate([f,*parts]),np.concatenate(parts)
def main():
    c,m,a,tri,anim,w,coll,alltri=load_data()
    orig=test(m,a,tri,anim,w,coll)
    print('original',sum(orig),clip_stats(orig,c['clips']),flush=True)
    candidates=[]
    for px,py in [(.14,.155),(.145,.175),(.16,.18),(.17,.19),(.18,.205)]:
        for length in [.43,.48,.53]:
            for bound in [.00,.10,.20]:
                p=(px,py,length,bound,-12.,192.)
                b,f,t=replace(m,a,alltri,p)
                co=test(m,b,t,anim,w,coll)
                s=int(sum(co))
                candidates.append((s,p,co)); print(s,p,flush=True)
    for n,p,co in sorted(candidates,key=lambda x:x[0])[:8]:
        print('BEST',n,p,clip_stats(co,c['clips']),flush=True)
    p=min(candidates,key=lambda x:x[0])[1]
    (ROOT/'best_params.json').write_text(json.dumps(p))
if __name__=='__main__': main()
