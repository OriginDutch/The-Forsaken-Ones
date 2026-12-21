"""Ruined crypt set for Untitled exile game: walls, pillars, fire, remains, loot.
python3 crypt.py               build and export everything, write INFO.json and crypt.blend
python3 crypt.py wall_a torch  only these pieces (no INFO, no blend)
python3 crypt.py scene [N S E W] [px] [samples]   test scene made from the exported json files
python3 crypt.py sheet name..  close-up of exported pieces"""
exec(open('/home/claude/v3/kit.py').read())
import json,base64
import numpy as np
from contextlib import contextmanager
OUT='/home/claude/v3/out/'; HERE='/home/claude/v3/crypt/'; H=.785; ARGS=sys.argv[1:]
LOW=False; P=None; PARTS={}; XF=[Matrix()]; rnd=random.Random(1); U=lambda a,b:rnd.uniform(a,b)

# ---------------------------------------------------------------- low level shapes (made small on purpose: nothing is cut down at export)
@contextmanager
def at(loc=(0,0,0),yaw=0,tilt=0,roll=0,s=1):
    XF.append(XF[-1]@Matrix.Translation(loc)@Matrix.Rotation(R(yaw),4,'Z')@Matrix.Rotation(R(tilt),4,'X')@Matrix.Rotation(R(roll),4,'Y')@Matrix.Scale(s,4)); yield; XF.pop()
def mesh(name,vs,fs,m):
    vs=[XF[-1]@Vector(v) for v in vs]; c=sum(vs,Vector())/len(vs); me=bpy.data.meshes.new(name); me.from_pydata([tuple(v-c) for v in vs],[],fs); me.validate()
    o=bpy.data.objects.new(name,me); col.objects.link(o); put(o,name,P,m); o.location=c; o['keep']=1.0; PARTS[P].append(o); return o
FACES={'-x':(0,0),'+x':(0,1),'-y':(1,0),'+y':(1,1),'-z':(2,0),'+z':(2,1)}; ALL=tuple(FACES); NOB=('-x','+x','-y','+y','+z')
def hexa(co,show=ALL,ch=(.02,.045),chip=.12,m=None,name='Stone',big=(.07,.12),low=None,plain=False):
    """a stone from 8 corners (index = x+2y+4z). show: the sides that can be seen. Every corner is worn off by its own amount, some are chipped."""
    m=m or STONE; low=LOW if low is None else low; show=[FACES[f] for f in show]; co=[Vector(c) for c in co]; mid=sum(co,Vector())/8; vs=[];fs=[]
    bit=lambda i,a:i>>a&1; cut=[]
    for i in range(8):
        c=U(*ch); q=rnd.random(); c=U(*big) if q<chip else c; cut.append(0 if plain else c*.55 if LOW else c)
    def vert(i,a): # the copy of corner i that lies in the side of axis a
        p=co[i].copy()
        for b in range(3):
            if b!=a: e=co[i^(1<<b)]-co[i]; p+=e.normalized()*min(cut[i],e.length*.42)
        return p
    def face(ix):
        n=Vector()
        for k in range(len(ix)): a,b=vs[ix[k]],vs[ix[(k+1)%len(ix)]]; n+=a.cross(b)
        c=sum((vs[k] for k in ix),Vector())/len(ix); fs.append(ix if n.dot(c-mid)>0 else ix[::-1])
    ring={0:(0,2,6,4),1:(0,1,5,4),2:(0,1,3,2)}
    for a,s in show: # big sides: own points, so they stay crisp
        k=len(vs); vs.extend(vert(i|(s<<a),a) for i in ring[a]); face([k,k+1,k+2,k+3])
    V={}
    def g(i,a):
        if (i,a) not in V: V[i,a]=len(vs); vs.append(vert(i,a))
        return V[i,a]
    for a in () if plain else range(3): # worn edges
        for b in range(a+1,3):
            c=3-a-b
            for sa in(0,1):
                for sb in(0,1):
                    A,B=(a,sa) in show,(b,sb) in show
                    if not(A or B): continue
                    if low and not(A and B) and (c==2 or (LOW and b==2 and sb==0)): continue
                    i=(sa<<a)|(sb<<b); j=i|(1<<c); face([g(i,a),g(j,a),g(j,b),g(i,b)])
    if not low and not plain:
        for i in range(8):
            if any((a,bit(i,a)) in show for a in range(3)): face([g(i,0),g(i,1),g(i,2)])
    return mesh(name,vs,fs,m)
def block(x0,x1,y0,y1,z0,z1,show=ALL,j=.01,gap=.01,out=0,**k):
    """box by its limits; hidden sides are left out. j = random crookedness, out = moves the seen upright sides outwards"""
    co=[]
    g=lambda f:0 if f in show else gap
    for i in range(8):
        x=x1-g('+x')+(out if '+x' in show else 0) if i&1 else x0+g('-x')-(out if '-x' in show else 0)
        y=y1-g('+y')+(out if '+y' in show else 0) if i&2 else y0+g('-y')-(out if '-y' in show else 0)
        z=z1-g('+z') if i&4 else z0+g('-z'); co.append((x+U(-j,j),y+U(-j,j),z+U(-j,j)))
    return hexa(co,show,**k)
def loose(loc,size,yaw=None,tilt=None,m=None,**k):
    """a separate stone lying about"""
    yaw=U(0,360) if yaw is None else yaw; tilt=U(-14,14) if tilt is None else tilt; a,b,c=[q/2 for q in size]; j=min(size)*.13
    k.setdefault('plain',LOW)
    with at(loc,yaw,tilt,U(-12,12)): return hexa([((a if i&1 else -a)+U(-j,j),(b if i&2 else -b)+U(-j,j),(c if i&4 else -c)+U(-j,j)) for i in range(8)],k.pop('show',ALL),ch=k.pop('ch',(min(size)*.12,min(size)*.24)),chip=k.pop('chip',.15),big=(min(size)*.3,min(size)*.45),m=m,**k)
def turn(prof,m,seg=8,hard=False,jit=0,name='Turned',ph=0,top=None,sq=1,caps=True):
    """prof=[(radius,z)] around Z. hard: crisp flat sides. top: random height added to the last ring (a break)"""
    an=lambda i:(i+ph)/seg*math.tau; r=[[(q*(1+U(-jit,jit)),z) for _ in range(seg)] for q,z in prof]
    if top: r[-1]=[(q,z+U(-top,top)) for q,z in r[-1]]
    p=lambda k,i:(math.cos(an(i))*r[k][i%seg][0],math.sin(an(i))*r[k][i%seg][0]*sq,r[k][i%seg][1]); n=len(prof); vs=[];fs=[]
    if hard:
        for i in range(seg):
            b=len(vs)
            for k in range(n): vs+=[p(k,i),p(k,i+1)]
            for k in range(n-1): q=b+2*k; fs.append((q,q+1,q+3,q+2))
    else:
        for k in range(n): vs+=[p(k,i) for i in range(seg)]
        for k in range(n-1):
            for i in range(seg): j=(i+1)%seg; fs.append((k*seg+i,k*seg+j,(k+1)*seg+j,(k+1)*seg+i))
    if caps:
        for k,up in((0,0),(n-1,1)):
            if prof[k][0]<.004: continue
            b=len(vs); vs+=[p(k,i) for i in range(seg)]; c=sum((Vector(v) for v in vs[b:]),Vector())/seg; vs.append(tuple(c+Vector((0,0,-.05 if top and up else 0))))
            for i in range(seg): j=(i+1)%seg; fs.append((b+i,b+j,b+seg) if up else (b+j,b+i,b+seg))
    return mesh(name,vs,fs,m)
def blob(loc,size,m,seg=7,rings=4,jit=.1,name='Blob',half=False,yaw=0,tilt=0):
    """lumpy ball, or only its upper half"""
    vs=[];fs=[]; lo=0 if half else -90
    for k in range(rings):
        t=R(lo+(90-lo)*((k+(0 if half else 1))/(rings if half else rings+1)))
        for i in range(seg): w=(i+.5*(k%2))/seg*math.tau; q=1+U(-jit,jit); vs.append((math.cos(w)*math.cos(t)*q,math.sin(w)*math.cos(t)*q,math.sin(t)*(1+U(-jit,jit)*.6)))
    vs.append((0,0,1)); T=len(vs)-1
    for k in range(rings-1):
        for i in range(seg):
            j=(i+1)%seg; a,b,c,d=k*seg+i,k*seg+j,(k+1)*seg+j,(k+1)*seg+i; fs+=[(a,b,d),(b,c,d)] if k%2==0 else [(a,b,c),(a,c,d)]
    for i in range(seg): fs.append(((rings-1)*seg+i,(rings-1)*seg+(i+1)%seg,T))
    if not half: vs.append((0,0,-1)); fs+=[((i+1)%seg,i,T+1) for i in range(seg)]
    with at(loc,yaw,tilt): return mesh(name,[(v[0]*size[0],v[1]*size[1],v[2]*size[2]) for v in vs],fs,m)
def sweep(pts,rad,m,seg=4,name='Bar',cyc=False,flat=1):
    """a bar through points"""
    pts=[Vector(p) for p in pts]; n=len(pts); rad=rad if hasattr(rad,'__len__') else [rad]*n; vs=[];fs=[]; ref=None
    for k in range(n):
        d=(pts[(k+1)%n]-pts[k-1]) if cyc or 0<k<n-1 else (pts[1]-pts[0] if k==0 else pts[-1]-pts[-2]); d.normalize()
        if ref is None: ref=Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0))
        x=d.cross(ref).normalized(); y=x.cross(d); ref=y
        for i in range(seg): w=(i+.5)/seg*math.tau; vs.append(pts[k]+x*math.cos(w)*rad[k]*flat+y*math.sin(w)*rad[k])
    for k in range(n if cyc else n-1):
        for i in range(seg): j=(i+1)%seg; l=(k+1)%n; fs.append((k*seg+j,k*seg+i,l*seg+i,l*seg+j))
    if not cyc: fs+=[tuple(range(seg)),tuple(range((n-1)*seg,n*seg))[::-1]]
    return mesh(name,vs,fs,m)
def lbone(a,b,r=.022,seg=5,m=None,few=False):
    a,b=Vector(a),Vector(b)
    if LOW: return sweep([a,b],r*1.2,m or BONE,3,'Long bone')
    ts,rs=((0,.12,.88,1),(1.6,1.0,1.0,1.6)) if few else ((0,.07,.22,.78,.93,1),(.8,1.75,.9,.85,1.7,.8)); return sweep([a.lerp(b,t) for t in ts],[r*q for q in rs],m or BONE,seg,'Long bone')
def skull(loc,yaw=0,tilt=0,s=1,eyes=True,seg=8,rings=4,jaw=True,roll=0):
    with at(loc,yaw,tilt,roll,s):
        if LOW: blob((0,0,0),(.08,.11,.095),BONE,5,2,0,'Skull'); return
        blob((0,.02,.02),(.088,.108,.088),BONE,seg,rings,.03,'Skull')
        w=.058; q=.042; hexa([(-q,-.115,-.10),(q,-.115,-.10),(-q,-.01,-.085),(q,-.01,-.085),(-w,-.098,.005),(w,-.098,.005),(-w,0,.005),(w,0,.005)],('-x','+x','-y','-z'),ch=(.008,.012),chip=0,m=BONE,name='Upper jaw',low=True)
        if eyes:
            for k in(-1,1): blob((k*.036,-.086,.0),(.029,.027,.031),HOLE,5,1,0,'Eye hole')
            blob((0,-.112,-.04),(.012,.012,.02),HOLE,4,1,0,'Nose hole')
def ribs(loc,yaw,n=4,r=.12,tilt=0,seg=3):
    with at(loc,yaw,tilt):
        sweep([(0,-.03,.02),(0,n*.055*.5,.035),(0,n*.055+.02,.02)],.022,BONE,4,'Spine')
        for i in range(n):
            for k in(-1,1):
                q=r*(1-.12*abs(i-1.2)); y=i*.055; sweep([(0,y,.025),(k*q*.75,y+.01,.065),(k*q,y-.01,.005+.02*(i%2)),(k*q*.72,y-.03,-.035)] ,[.011,.011,.010,.007],BONE,seg,'Rib')
def moss(loc,r,h=.03,seg=7,flat=1,n=4):
    """a creeping patch: a few low cushions of different size that run into each other"""
    if LOW: return
    d=U(0,6.3)
    for i in range(n):
        q=r*(.80-.13*i); w=d+(i%2)*2.6+U(-.5,.5); k=0 if i==0 else r*(.45+.2*i); blob((loc[0]+math.cos(w)*k,loc[1]+math.sin(w)*k*flat,loc[2]),(q,q*max(flat,.35)*U(.6,1),h*U(.6,1)),MOSS,7 if i==0 else 5,2 if i==0 else 1,.2,'Moss',True,0 if flat<.9 else U(0,360))
def flame(loc,s=1,n=3,seg=6):
    """overlapping teardrops"""
    for i in range(n):
        w=i/n*math.tau+.6; q=1-.28*i; off=0 if i==0 else .045*s; b=U(-.02,.02)*s; x,y=math.cos(w)*off,math.sin(w)*off; h=.30*s*q; r=.066*s*q
        vs=[];fs=[]; pr=[(.45,.0),(1,.20),(.55,.58)]
        for k,(a,z) in enumerate(pr):
            for j in range(seg): u=(j+i*.5)/seg*math.tau; vs.append((x+b*z*2+math.cos(u)*r*a,y+b*z+math.sin(u)*r*a,z*h))
        vs+=[(x+b*2.4,y+b,h)]
        for k in range(2):
            for j in range(seg): l=(j+1)%seg; fs.append((k*seg+j,k*seg+l,(k+1)*seg+l,(k+1)*seg+j))
        fs+=[(2*seg+j,2*seg+(j+1)%seg,len(vs)-1) for j in range(seg)]+[tuple(range(seg))[::-1]]
        with at(loc): mesh('Flame',vs,fs,FLAME)

# ---------------------------------------------------------------- masonry
LEVEL=[0,.50,.93,1.40,1.83,2.30]  # the same courses in every block, so they run on through a whole wall
def ring(mirror):
    """one course: four corner stones in a pinwheel and what fits between. gives (x0,x1,y0,y1,seen sides,is corner)"""
    L=[U(.50,.80) for _ in range(4)]; D=[U(.30,.45) for _ in range(4)]; res=[]; rot4=[('-y','-x'),('+x','-y'),('+y','+x'),('-x','+y')]
    for k in range(4):
        a,b=-H,-H+L[k]; c=H-D[(k+1)%4]; items=[(a,b,-H,-H+D[k],rot4[k],True)]
        cuts=[b,c] if c-b<.60 else [b,U(b+.25,c-.25),c]
        items+=[(p,q,-H,-H+.3,rot4[k][:1],False) for p,q in zip(cuts,cuts[1:])]
        for x0,x1,y0,y1,sd,cr in items:
            for _ in range(k): x0,x1,y0,y1=-y1,-y0,x0,x1
            if mirror: x0,x1=-x1,-x0; sd=tuple({'+x':'-x','-x':'+x'}.get(s,s) for s in sd)
            res.append((x0,x1,y0,y1,sd,cr))
    return res
def course(k,mirror,**kw):
    for x0,x1,y0,y1,sd,cr in ring(mirror): block(x0,x1,y0,y1,LEVEL[k],LEVEL[k+1],sd,j=.007,out=U(-.004,.010) if cr else U(-.02,.032),**kw)
def core(h,z0,z1,m=None): mesh('Core',[(x*h,y*h,z) for z in(z0,z1) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)]+([(3,2,1,0)] if z0>0 else []),m or DIRT)
CIN=.052
def top_course(heights=.025,skip=()):
    y=[-H,-H+U(.42,.58),H-U(.42,.58),H]; n=0
    for a,b in zip(y,y[1:]):
        x=[-H,U(-.25,.25),H] if rnd.random()<.45 else [-H,-H+U(.4,.62),H-U(.4,.62),H]
        for c,d in zip(x,x[1:]):
            sd=['+z']+(['-x'] if c==-H else [])+(['+x'] if d==H else [])+(['-y'] if a==-H else [])+(['+y'] if b==H else [])
            n+=1
            if n in skip: continue
            block(c,d,a,b,LEVEL[4],LEVEL[5]+U(-heights,heights),sd,j=.009,out=U(-.004,.010),chip=.2,ch=(.025,.05))
def wall(seed,mossy,skip=()):
    rnd.seed(seed); core(H-CIN,0,LEVEL[5]-.10)
    for k in range(4): course(k,(k+seed)%2)
    top_course(skip=skip)
    for x,y,r in mossy: moss((x,y,LEVEL[5]-.012),r,.028,8,U(.5,.9))
def foot_moss(side,x,r=.13):
    if LOW: return
    with at((0,0,0),side*90):
        for i in range(3): q=r*U(.5,.9); blob((x+(i-1)*r*.9,-H+.015,-.004),(q,.048,U(.05,.12)),MOSS,6,2,.12,'Moss',True)
def wall_a(): wall(11,[(-.50,.46,.17)]); foot_moss(0,.3)
def wall_b():
    wall(24,[(.35,-.45,.14),(.52,-.25,.09)],skip=(2,)); foot_moss(2,-.2)
    if not LOW:
        for _ in range(2): loose((U(-.15,.2),-.5+U(-.1,.1),LEVEL[5]-.06),(U(.1,.16),U(.08,.13),.08),show=NOB)
def wall_c(): wall(35,[(.1,.55,.15)]); foot_moss(1,.1); foot_moss(3,-.35,.1)

def broken(seed,hf,nl):
    rnd.seed(seed); want=lambda x,y:max([z for z in LEVEL[1:4] if z<=hf(x,y)+.12]+[.5]); put_=[]
    def cov(x,y,k=9): return max([LEVEL[q[0]+1] for q in put_ if q[0]<k and q[1]-.02<x<q[2]+.02 and q[3]-.02<y<q[4]+.02]+[0])
    for k in range(3): # choose the stones that are still standing: each needs the course below it
        for x0,x1,y0,y1,sd,cr in ring((k+seed)%2):
            if '-x' in sd and not cr: x1=x0+.36  # (depth of the stones between the corners)
            if '+x' in sd and not cr: x0=x1-.36
            if '-y' in sd and not cr: y1=y0+.36
            if '+y' in sd and not cr: y0=y1-.36
            if LEVEL[k+1]>want((x0+x1)/2,(y0+y1)/2)+.01: continue
            if k and min(cov(x,y,k) for x in(x0+.06,x1-.06) for y in(y0+.06,y1-.06) if max(abs(x),abs(y))>.6)<LEVEL[k]-.01: continue
            put_.append((k,x0,x1,y0,y1,sd,cr))
    fill=lambda x,y:max(.46,min(1.2,hf(x,y)+.02))
    n=6; g=[-H+CIN+(2*H-2*CIN)*i/(n-1) for i in range(n)]
    def z_(x,y):
        if max(abs(x),abs(y))<.5: return fill(x,y)+U(-.05,.06)
        return max(.4,min(cov(max(-.75,min(.75,x+a)),max(-.75,min(.75,y+b))) for a in(-.09,0,.09) for b in(-.09,0,.09))-.07)
    vs=[(x,y,z_(x,y)) for y in g for x in g]; fs=[]
    for j in range(n-1):
        for i in range(n-1): a=j*n+i; fs+=[(a,a+1,a+n+1),(a,a+n+1,a+n)] if (i+j)%2 else [(a,a+1,a+n),(a+1,a+n+1,a+n)]
    rim=[i for i in range(n)]+[n*j+n-1 for j in range(1,n)]+[n*(n-1)+i for i in range(n-2,-1,-1)]+[n*j for j in range(n-2,0,-1)]; b=len(vs); vs+=[vs[i] for i in rim]+[(vs[i][0],vs[i][1],0) for i in rim]; q=len(rim); fs+=[(b+q+i,b+q+(i+1)%q,b+(i+1)%q,b+i) for i in range(q)]
    mesh('Core',vs,fs,DIRT)
    for k,x0,x1,y0,y1,sd,cr in put_:
        cx,cy=(x0+x1)/2,(y0+y1)/2; top=LEVEL[k+1]; open_=min(cov(x,y) for x in(x0+.04,cx,x1-.04) for y in(y0+.04,cy,y1-.04))<top+.01; s=list(sd)+(['+z'] if open_ else [])
        for f,(px,py) in {'-x':(x0-.1,cy),'+x':(x1+.1,cy),'-y':(cx,y0-.1),'+y':(cx,y1+.1)}.items():
            if f in s: continue
            inner=max(abs(px),abs(py))<.5; h=fill(px,py) if inner else cov(px,py)
            if h<top-(.10 if inner else .01): s.append(f)
        block(x0,x1,y0,y1,LEVEL[k],top+(U(-.06,.02) if open_ else 0),s,j=.02 if open_ else .007,out=U(-.004,.010) if cr else U(-.02,.03),chip=.4 if open_ else .12,ch=(.025,.06) if open_ else (.02,.045))
    for i in range(nl): # fallen pieces on the break
        w=i*2.4+U(-.4,.4); q=.46*math.sqrt((i+.4)/nl); x,y=math.cos(w)*q,math.sin(w)*q; a=U(.28,.40) if i<4 else U(.14,.24); h=a*U(.45,.65)
        if LOW and a<.2: continue
        loose((x,y,fill(x,y)+h*.28),(a,a*U(.6,.9),h),show=NOB)
    for i in range(2): x,y=U(-.4,.4),U(-.4,.4); moss((x,y,fill(x,y)+.01),U(.13,.19),.07,n=3)
def wall_broken_a(): broken(41,lambda x,y:1.02+.50*x-.30*y+.10*math.sin(5*x+3*y),8); foot_moss(0,-.4); foot_moss(3,.2,.16)
def wall_broken_b(): broken(57,lambda x,y:.58+.95*abs(y+.1)+.25*x*(1 if y>0 else -1)+.06*math.sin(7*x),8); foot_moss(1,.1); foot_moss(2,.45)
def wall_niche():
    rnd.seed(63); W=.40; core(H-CIN,0,.50); core(H-W,.49,1.41); core(H-CIN,1.40,LEVEL[5]-.1); course(0,1)
    for k in(1,2):
        for a in(0,1):
            for b in(0,1):
                w,d=W+U(-.02,.04),W+U(-.02,.04); x0,x1=(-H,-H+w) if a==0 else (H-w,H); y0,y1=(-H,-H+d) if b==0 else (H-d,H)
                if a==b and k==2: continue  # two corners are one tall stone
                block(x0,x1,y0,y1,LEVEL[k],LEVEL[3 if a==b else k+1],('-x','+x','-y','+y'),j=.006,out=0,ch=(.018,.035),chip=0,low=True,plain=LOW)
    # lintels: one long stone over each niche
    for k in range(4):
        with at(yaw=90*k):
            a=H-.02 if k%2 else H; block(-.47,.47,-H,-H+.3,LEVEL[3],LEVEL[4],('-y',),j=.008,out=.03)
            block(-.40,.40,-H-.035,-H+.40,.455,.535,('-y','+z'),j=.006,ch=(.015,.025),low=True,plain=LOW,name='Sill')
            block(-H,-.47,-H,-.47,LEVEL[3],LEVEL[4],('-y','-x'),j=.006,out=.003)
    top_course()
    z=.54
    with at((0,0,0),0): skull((0,-.62,z+.095),8,-4,1.25,seg=6,rings=3)
    with at((0,0,0),90):
        for i,(y,q) in enumerate(((-.64,0),(-.55,.0),(-.595,.055))): lbone((-.24+U(-.03,.03),y,z+.03+q),(.22+U(-.03,.03),y+U(-.03,.03),z+.03+q),.026,4,few=True)
    with at((0,0,0),180): skull((-.12,-.60,z+.095),-25,6,1.2,seg=6,rings=3); lbone((.05,-.66,z+.03),(.27,-.50,z+.03),.026,4,few=True)
    with at((0,0,0),270): lbone((-.28,-.55,z+.03),(.05,-.66,z+.03),.026,4,few=True); lbone((.0,-.52,z+.03),(.26,-.64,z+.03),.026,4,few=True)
    moss((-.4,-.5,LEVEL[5]-.01),.16,.03,n=3)

# ---------------------------------------------------------------- pillars
def pil_base(r):
    e=.44; block(-e,e,-e,e,-.02,.17,NOB,j=.012,ch=(.03,.045),chip=.3,name='Plinth')
    turn([(r+.10,.15),(r+.125,.20),(r+.115,.26),(r+.04,.32)] if not LOW else [(r+.12,.15),(r+.12,.25),(r+.04,.32)],STONE,8,True,.01,'Base',.5)
def drum(r,z0,z1,dx=0,dy=0,yaw=0,e=.022):
    with at((dx,dy,0),yaw): return turn([(r-e,z0),(r,z0+e),(r*.985,z1-e),(r-e,z1)] if not LOW else [(r-.006,z0),(r-.006,z1)],STONE,8,True,.012,'Drum',.5,caps=False)
def pillar():
    rnd.seed(72); r=.295; pil_base(r); z=[.30,.78,1.22,1.66,2.02]
    turn([(r-.04,.2),(r-.04,2.1)],DIRT,8,True,0,'Core',.5,caps=False)
    for i,(a,b) in enumerate(zip(z,z[1:])): drum(r-.008*i,a+.004,b-.004,U(-.012,.012),U(-.012,.012),U(-3,3))
    turn([(r-.02,2.0),(r+.035,2.03),(r+.035,2.07),(r-.01,2.10),(r+.03,2.2),(r+.12,2.32)] if not LOW else [(r+.03,2.0),(r,2.1),(r+.12,2.32)],STONE,8,True,.008,'Capital',.5,caps=False)
    e=.385; block(-e,e,-e,e,2.31,2.50,('-x','+x','-y','+y','+z','-z'),j=.01,ch=(.025,.045),chip=.35,big=(.10,.17),name='Abacus')
    for k in range(4):
        with at(yaw=90*k): 
            if LOW: blob((0,-r-.04,2.22),(.1,.09,.12),STONE,5,2,0,'Skull')
            else:
                with at((0,-r-.05,2.17),0,-14,0,1.35):
                    blob((0,.02,.02),(.092,.10,.092),STONE,8,3,.03,'Carved skull'); q=.045;w=.06
                    hexa([(-q,-.10,-.11),(q,-.10,-.11),(-q,.06,-.10),(q,.06,-.10),(-w,-.085,.0),(w,-.085,.0),(-w,.06,.0),(w,.06,.0)],('-x','+x','-y','-z'),chip=0,ch=(.008,.012),low=True,name='Carved jaw')
                    for j in(-1,1): blob((j*.037,-.075,.0),(.032,.026,.034),HOLE,5,1,0,'Eye hole')
    moss((.14,-.1,2.487),.15,.03); moss((-.33,-.30,.155),.10,.04,n=2)
def pillar_broken():
    rnd.seed(78); r=.29
    with at((-.19,-.12,0)):
        pil_base(r); turn([(r-.04,.2),(r-.04,.9)],DIRT,8,True,0,'Core',.5,caps=False); drum(r,.304,.74,.008,-.006,2)
        e=.022; with_top=[(r-e,.748),(r,.77),(r*.985,1.08)]
        turn(with_top if not LOW else with_top[::2],STONE,8,True,.012,'Broken drum',.5,top=.13)
        if not LOW: loose((.05,.02,1.04),(.17,.13,.11)); loose((-.1,.08,1.02),(.11,.12,.09)); loose((.40,-.30,.05),(.14,.12,.10),show=NOB)
        moss((-.33,.3,.15),.15,.045); moss((-.05,-.1,1.03),.13,.04)
    with at((.50,.27,.262),8,90): # the fallen drum lies on its side
        turn([(r*.9-e,-.27),(r*.9,-.25),(r*.89,.20),(r*.86,.24)] if not LOW else [(r*.9,-.27),(r*.87,.24)],STONE,8,True,.012,'Fallen drum',0,top=.035)
    loose((.56,-.35,.07),(.26,.2,.17),show=NOB); loose((.33,-.60,.05),(.16,.13,.12),show=NOB); loose((-.45,.62,.06),(.22,.17,.14),show=NOB)
    if not LOW:
        for x,y,a in((.62,-.62,.09),(.18,.66,.1),(-.15,.58,.08)): loose((x,y,.03),(a,a*.8,a*.7),show=NOB)
    moss((.5,.02,-.005),.2,.06); moss((-.6,-.56,-.005),.16,.05)

# ---------------------------------------------------------------- fire
def torch():
    rnd.seed(81)
    block(-.065,.065,-.035,.04,1.02,1.42,('-x','+x','-y','+z','-z'),j=.004,ch=(.012,.02),chip=0,m=IRON,name='Plate',low=True)
    for z in(1.07,1.38): blob((0,-.04,z),(.03,.024,.03),IRON,5,1,0,'Rivet')
    sweep([(0,-.02,1.10),(0,-.13,1.08),(0,-.215,1.14),(0,-.235,1.24)],[.022,.02,.02,.018],IRON,5,'Arm')
    sweep([(0,-.02,1.34),(0,-.12,1.345),(0,-.20,1.36)],.016,IRON,4,'Upper arm')
    b,t=Vector((0,-.175,.98)),Vector((0,-.285,1.50)); sweep([b,b.lerp(t,.5),t],[.026,.032,.038],WOOD,6,'Shaft')
    with at(b.lerp(t,.73),0,12): 
        turn([(.046,-.025),(.062,-.02),(.062,.02),(.046,.025)],IRON,7,False,0,'Ring')
    with at(t+Vector((0,.012,-.06)),0,12):
        turn([(.045,-.06),(.07,-.02),(.076,.04),(.05,.09)],CLOTH,7,False,.07,'Wrapping')
        for k in range(3):
            w=k/3*math.tau+.5; c,s=math.cos(w),math.sin(w); sweep([(c*.05,s*.05,-.09),(c*.10,s*.10,-.02),(c*.102,s*.102,.06),(c*.085,s*.085,.12)],[.010,.011,.010,.006],IRON,4,'Cage')
    flame((0,-.275,1.47),1.15,3)
def brazier():
    rnd.seed(84)
    for k in range(3):
        w=k/3*math.tau+math.pi/2; c,s=math.cos(w),math.sin(w); q=lambda r,z:(c*r,s*r,z); sweep([q(.30,.0),q(.20,.16),q(.13,.36),q(.23,.60),q(.31,.80)],[.026,.020,.022,.022,.016],IRON,4,'Leg')
        blob(q(.30,.02),(.045,.045,.03),IRON,5,1,0,'Foot')
    sweep([(math.cos(i/6*math.tau)*.165,math.sin(i/6*math.tau)*.165,.27) for i in range(6)],.013,IRON,3,'Brace',True)
    turn([(.06,.50),(.19,.54),(.285,.67),(.325,.75),(.325,.785),(.28,.785),(.25,.68)],IRON,9,False,.012,'Bowl')
    blob((0,0,.66),(.265,.265,.12),HOLE,7,1,.1,'Ash',True)
    for i in range(5): w=i/5*math.tau+U(-.3,.3); q=U(.12,.19); a=U(.075,.105); loose((math.cos(w)*q,math.sin(w)*q,.765),(a,a*.85,a*.7),m=HOLE if i%2 else FLAME,plain=i%2==0,low=True,show=NOB,name='Coal')
    flame((0,0,.76),1.25,3)

# ---------------------------------------------------------------- heaps and remains
def heap(seed,st,sx=.42,sy=.36,h=.10,ms=2):
    rnd.seed(seed); blob((0,0,-.012),(sx,sy,h),DIRT,13,2,.10,'Dirt',True)
    for i,a in enumerate(st):
        w=i*2.4+U(-.3,.3); q=.33*math.sqrt((i+.15)/len(st)); z=h*(1-(q/.42)**2)*.8; s=(a,a*U(.6,.85),a*U(.42,.6)); loose((math.cos(w)*q,math.sin(w)*q*sy/sx,z+s[2]*.22),s,show=NOB if i%3 else ALL,chip=.3)
    for _ in range(ms): w=U(0,6.3); moss((math.cos(w)*.28,math.sin(w)*.24,.03),U(.09,.12),.05,n=2)
def rubble_a(): heap(91,[.34,.22,.25,.18,.2,.13,.15,.1])
def rubble_b(): heap(95,[.2,.26,.16,.19,.12,.14,.09,.11,.08],.43,.30,.085)
def rubble_c(): heap(103,[.27,.38,.17,.14,.2,.1,.12],.38,.4,.07,1); lbone((-.30,-.18,.07),(.02,-.33,.05),.022)
def bones_a():
    rnd.seed(111); ribs((.02,-.02,.05),20,4,.14); skull((-.22,.27,.085),-60,-18,1,seg=7,rings=3)
    lbone((.22,-.28,.03),(.36,.10,.035),.023,4); lbone((-.36,-.10,.03),(-.14,-.36,.03),.022,4); lbone((.10,.34,.025),(.34,.27,.03),.016,4); lbone((-.05,-.30,.02),(.16,-.36,.02),.014,4)
    for _ in range(4): blob((U(-.35,.35),U(-.3,.3),.015),(.022,.018,.014),BONE,4,1,.1,'Scrap')
def bones_b():
    rnd.seed(118); blob((0,.0,-.01),(.34,.26,.045),DIRT,12,2,.12,'Dirt',True)
    skull((.06,-.10,.115),28,-8,1.05); lbone((-.36,.02,.045),(-.02,.16,.06),.024); lbone((-.28,.20,.05),(.02,-.02,.075),.022,4); lbone((.10,.22,.04),(.38,.05,.03),.021,4); lbone((.18,-.30,.025),(.36,-.16,.025),.015,4)
    for i in range(3): sweep([(-.25+i*.05,-.10-i*.03,.02),(-.22+i*.05,-.19-i*.03,.085),(-.13+i*.05,-.26-i*.03,.02)],[.011,.012,.007],BONE,3,'Rib')
    blob((.2,.12,.05),(.07,.045,.03),BONE,6,1,.1,'Hip bone',yaw=30)
def sarcophagus():
    rnd.seed(124); a,b=.70,.375; s=dict(j=.006,ch=(.015,.03),chip=.15)
    block(-a,a,-b,b,-.02,.11,NOB,name='Step',**s); a-=.045; b-=.04; t=.085; z0,z1=.10,.58
    block(-a,a,-b,-b+t,z0,z1,('-x','+x','-y','+y','+z'),**s); block(-a,a,b-t,b,z0,z1,('-x','+x','-y','+y','+z'),**s); block(-a,-a+t,-b+t,b-t,z0,z1-.004,('-x','+x','+z'),**s); block(a-t,a,-b+t,b-t,z0,z1-.004,('-x','+x','+z'),**s)
    mesh('Dark inside',[(-a+.02,-b+.02,.30),(a-.02,-b+.02,.30),(a-.02,b-.02,.30),(-a+.02,b-.02,.30)],[(0,1,2,3)],HOLE)
    for sy in(-1,1): # short buttresses with sunken fields between
        with at(yaw=0 if sy<0 else 180):
            for x in(-.60,-.2,.2,.60): block(x-.045,x+.045,-b-.028,-b+.03,.10,.56,('-x','+x','-y','+z'),j=.004,ch=(.01,.018),chip=.1,name='Rib')
    for sx in(0,180):
        with at(yaw=sx):
            for x in(-.4,0,.4): block(x-.115,x+.115,-b-.016,-b+.02,.18,.50,('-x','+x','-y','+z','-z'),j=.004,ch=(.015,.02),chip=0,plain=True,name='Field')
        with at(yaw=sx): block(-a-.02,-a+.03,-.10,.10,.2,.48,('-x','+y','-y','+z','-z'),j=.004,ch=(.015,.02),chip=.1,name='Panel')
    # remains in the open head end
    skull((-.47,.0,.46),-90,-34,1.15,seg=7,rings=3); ribs((-.33,.0,.40),-90,2,.13)
    # the lid: broken across, the long part pushed askew, with a sloping top
    with at((.0,.035,.580),6,-2.5,0):
        x0,x1,q,h=-.20,.66,.33,.075
        block(x0,x1,-q,q,0,h,ALL,j=.008,ch=(.015,.03),chip=.35,name='Lid')
        hexa([(x0+.03,-q+.05,h-.01),(x1-.05,-q+.05,h-.01),(x0-.02,q-.05,h-.01),(x1-.05,q-.05,h-.01),(x0+.05,-.07,h+.10),(x1-.2,-.07,h+.10),(x0+.01,.07,h+.10),(x1-.2,.07,h+.10)],NOB,ch=(.01,.02),chip=.15,name='Lid top')
        block(x0+.04,.36,-.022,.022,h+.06,h+.135,NOB,j=.003,ch=(.008,.012),chip=0,low=True,name='Carved blade'); block(-.09,-.04,-.12,.12,h+.03,h+.125,NOB,j=.003,ch=(.008,.012),chip=0,low=True,name='Carved guard')
    with at((-.44,.20,.60),-24,16,-5): block(-.15,.15,-.11,.11,0,.075,ALL,j=.025,ch=(.02,.035),chip=.3,name='Lid piece')
    moss((.42,.12,.70),.10,.03,n=3); moss((-.3,-.39,-.005),.14,.06,7,.4,n=3)
    loose((-.50,-.36,.14),(.12,.1,.09),show=NOB)
def turn_at(loc,r):
    with at(loc): turn([(r,-.03),(r,.02),(r*.6,.035)],STONE,6,False,0,'Carved knob')
def grave():
    rnd.seed(131); blob((0,-.22,-.02),(.36,.52,.15),DIRT,10,3,.10,'Mound',True)
    with at((0,.27,-.08),5,9,6): # headstone, leaning back
        pf=[(-.25,0),(.25,0),(.265,.62),(.20,.79),(.10,.865),(.085,.965),(-.02,.985),(-.10,.87),(-.205,.80),(-.262,.60)]; th=.075; c=.022; n=len(pf); ctr=Vector((0,.5)); ins=[Vector(p)+(ctr-Vector(p)).normalized()*c*1.5 for p in pf]; vs=[];fs=[]
        for s in(-1,1):
            k=len(vs); vs+=[(p.x,s*th,p.y) for p in ins]; f=tuple(range(k,k+n)); fs.append(f if s<0 else f[::-1])
            k=len(vs); vs+=[(p.x,s*th,p.y) for p in ins]+[(p[0],s*(th-c),p[1]) for p in pf]
            for i in range(n): j=(i+1)%n; q=(k+j,k+i,k+n+i,k+n+j); fs.append(q if s<0 else q[::-1])
        for i in range(n): j=(i+1)%n; k=len(vs); a,b=pf[i],pf[j]; vs+=[(a[0],-th+c,a[1]),(b[0],-th+c,b[1]),(b[0],th-c,b[1]),(a[0],th-c,a[1])]; fs.append((k,k+1,k+2,k+3))
        mesh('Headstone',vs,fs,STONE)
        with at((0,-th-.005,.60),0,0,0,1.0): # carved hooded skull and a bar for the name
            blob((0,.03,.02),(.088,.06,.092),STONE,8,3,.03,'Carved skull'); hexa([(-.04,-.02,-.11),(.04,-.02,-.11),(-.04,.03,-.11),(.04,.03,-.11),(-.055,-.02,-.02),(.055,-.02,-.02),(-.055,.03,-.02),(.055,.03,-.02)],('-x','+x','-y','-z'),ch=(.008,.01),chip=0,low=True,name='Carved jaw')
            for j in(-1,1): blob((j*.035,-.025,.005),(.024,.02,.026),HOLE,5,1,0,'Eye hole')
        for z,w in((.40,.17),(.33,.14)): block(-w,w,-th-.014,-th+.01,z-.016,z+.016,('-x','+x','-y','+z','-z'),j=.003,gap=0,ch=(.004,.007),chip=0,name='Line')
        block(-.20,.20,th-.01,th+.016,.2,.55,('-x','+x','+y','+z','-z'),j=.004,ch=(.015,.02),chip=.2,name='Back field')
    for i in range(9):
        w=R(180+i*22.5); a=U(.10,.21)
        if i not in(2,7): loose((math.cos(w)*U(.32,.37),-.20+math.sin(w)*U(.46,.52),U(.01,.045)),(a,a*.75,a*.65),show=NOB)
    loose((.30,.25,.05),(.18,.14,.13),show=NOB); moss((-.14,.10,.08),.13,.05,n=3); moss((.12,-.35,.095),.12,.04,n=3)
CANDLES=[(0,.02,.27,.042),(.095,-.03,.17,.036),(-.085,-.055,.20,.034),(.03,-.12,.10,.04),(-.05,.115,.13,.036),(.125,.085,.085,.034)]
def candles():
    rnd.seed(140); blob((.01,-.005,-.006),(.23,.21,.035),BONE,11,2,.13,'Melted wax',True)
    for x,y,h,r in CANDLES:
        with at((x,y,0),U(0,60),U(-3,3)):
            turn([(r*1.35,.0),(r*1.02,.04),(r,h-.012),(r*.72,h),(r*.5,h-.012)],BONE,6,False,.07,'Candle')
            for k in range(1 if h<.15 else 2): w=U(0,6.3); blob((math.cos(w)*r,math.sin(w)*r,h*U(.55,.85)),(.012,.012,.04),BONE,4,1,0,'Drip')
            vs=[(0,0,h-.005)]+[(math.cos(i/4*math.tau)*.0155,math.sin(i/4*math.tau)*.0155,h+.028) for i in range(4)]+[(0,0,h+.085)]; mesh('Candle flame',vs,[(0,(i+1)%4+1,i+1) for i in range(4)]+[(i+1,(i+1)%4+1,5) for i in range(4)],FLAME)

# ---------------------------------------------------------------- way out
def gate():
    rnd.seed(152); d=.27; s=dict(chip=.15,ch=(.02,.04)); zs=1.36; e=.15; ri,ro=.68+e,1.08+e
    for k in(-1,1):
        x=sorted((k*.66,k*1.10)); block(x[0]-.02,x[1]+.02,-d-.05,d+.05,-.02,.22,NOB,j=.008,name='Foot',**s)
        z=[.21,.62,.98,zs]
        for i,(a,b) in enumerate(zip(z,z[1:])): q=U(-.012,.02); block(x[0]+.02-q,x[1]-.02+q,-d-q,d+q,a+.004,b-.004,('-x','+x','-y','+y'),j=.008,**s)
        block(x[0]-.015,x[1]+.015,-d-.035,d+.035,zs-.005,zs+.09,ALL,j=.006,ch=(.015,.025),chip=.2,name='Impost')
    a1=math.acos(e/ri)-.075; a0=.08; n=4
    for k in(-1,1):
        for i in range(n):
            t0,t1=a0+(a1-a0)*i/n+.006,a0+(a1-a0)*(i+1)/n-.006; o=U(-.015,.03); dd=d+U(-.025,.01); co=[]
            for z_ in(t0,t1):
                for y in(-dd,dd):
                    for r in((ri,ro+o) if k>0 else (ro+o,ri)): co.append((k*(math.cos(z_)*r-e)+U(-.006,.006),y+U(-.006,.006),zs+math.sin(z_)*r+U(-.006,.006)))
            hexa(co,('-x','+x','-y','+y'),name='Arch stone',**s)
    zi=zs+math.sqrt(ri*ri-e*e); hexa([(-.075,-d-.05,zi-.07),(.075,-d-.05,zi-.07),(-.075,d+.05,zi-.07),(.075,d+.05,zi-.07),(-.16,-d-.05,zi+.42),(.16,-d-.05,zi+.43),(-.16,d+.05,zi+.42),(.16,d+.05,zi+.43)],ALL,name='Keystone',**s)
    for k in(0,180):
        with at(yaw=k): skull((0,-d-.075,zi+.21),0,-10,1.35,seg=7,rings=3)
    for x0,x1 in((-.67,-.19),(-.19,.27),(.27,.67)): block(x0,x1,-d-.02,d+.02,-.03,.05+U(-.012,.012),('-y','+y','+z'),j=.008,ch=(.015,.03),chip=.2,name='Threshold')
    moss((-.95,-.33,-.005),.16,.10,7,.4,n=3); moss((.92,.33,-.005),.15,.08,7,.4,n=3)

# ---------------------------------------------------------------- loot
def crystal(loc,r,h,seg,tilt=0,yaw=0):
    """flat cut faces: every face has its own points"""
    with at(loc,yaw,tilt):
        rr=[[(math.cos((i+k*.0)/seg*math.tau)*q,math.sin((i+k*.0)/seg*math.tau)*q,z) for i in range(seg)] for k,(q,z) in enumerate(((r*.72,-h*.22),(r,h*.08),(r*.62,h*.34)))]; T=(0,0,h*.5); B_=(0,0,-h*.5); F=[]
        for i in range(seg): j=(i+1)%seg; F+=[(B_,rr[0][j],rr[0][i]),(rr[0][i],rr[0][j],rr[1][j],rr[1][i]),(rr[1][i],rr[1][j],rr[2][j],rr[2][i]),(rr[2][i],rr[2][j],T)]
        vs=[];fs=[]
        for f in F: fs.append(tuple(range(len(vs),len(vs)+len(f)))); vs+=f
        mesh('Crystal',vs,fs,GHOST)
def gem():
    rnd.seed(160); crystal((0,0,.35),.095,.30,6); crystal((.10,.03,.29),.026,.10,4,18,20); crystal((-.085,-.05,.42),.022,.085,4,-14,50)
def coin():
    rnd.seed(164)
    for x,y,z,w,t in((-.06,.02,.011,10,0),(.065,.045,.011,50,0),(.01,-.03,.032,80,13)):
        with at((x,y,z),w,t): turn([(.066,-.010),(.070,0),(.066,.010),(.052,.010),(.048,.005)],BRASS,8,False,0,'Coin')
def chest_item():
    rnd.seed(168); turn([(.10,-.005),(.155,.04),(.165,.12),(.12,.20),(.05,.245)],CLOTH,8,False,.06,'Bundle',sq=.85); turn([(.045,.235),(.085,.30),(.06,.325)],CLOTH,7,False,.18,'Gathered top',sq=.85)
    with at((0,0,.245)): turn([(.048,-.018),(.066,0),(.048,.018)],LEATHER,7,False,0,'Cord',sq=.85,caps=False)
    pts=[(math.cos(i/8*math.tau)*.172,0,.125+math.sin(i/8*math.tau)*.135) for i in range(8)]
    with at(yaw=28): sweep([(x*(1.0 if z<.15 else .86),0,max(.004,z)) for x,_,z in pts],.016,LEATHER,4,'Strap',True,1.7)
    with at((-.035,-.145,.12),14,4): block(-.028,.028,-.02,.02,-.03,.03,('-x','+x','-y','+z','-z'),j=.002,ch=(.006,.01),chip=0,m=BRASS,low=True,name='Buckle')
def orb():
    rnd.seed(172); blob((0,0,.30),(.088,.088,.088),GHOST,8,4,0,'Core')
    with at((0,0,.30),20,62): sweep([(math.cos(i/12*math.tau)*.128,math.sin(i/12*math.tau)*.128,0) for i in range(12)],.0155,BRASS,4,'Ring',True)
    for k in(-1,1):
        with at((0,0,.30),20,62): blob((k*.128,0,0),(.026,.026,.026),BRASS,4,1,0,'Stud')

PIECES=[wall_a,wall_b,wall_c,wall_broken_a,wall_broken_b,wall_niche,pillar,pillar_broken,torch,brazier,rubble_a,rubble_b,rubble_c,bones_a,bones_b,sarcophagus,grave,candles,gate,gem,coin,chest_item,orb]
LOWS={'wall_a','wall_b','wall_c','wall_broken_a','wall_broken_b','wall_niche','pillar','pillar_broken'}
AO_REACH=dict(sarcophagus=.11,grave=.12,gate=.15,pillar=.14,pillar_broken=.16,brazier=.14,torch=.12,bones_a=.12,bones_b=.12,candles=.10,wall_niche=.22)
FLAMES={'torch':[0,-.275,1.60],'brazier':[0,0,.88],'candles':[0,.02,.30]}

# ---------------------------------------------------------------- build and export
def build(fn,low=False):
    global P,LOW
    name=fn.__name__+('_low' if low else ''); joint(name,None,(0,0,0)); P=name; LOW=low; PARTS[name]=[]; fn(); LOW=False; upd(); return name
def ao_plane(name):
    global P
    keep=P; P='helpers'
    if P not in J: joint(P,None,(0,0,0)); PARTS[P]=[]
    if name=='torch': o=mesh('wall plane',[(-2,.002,0),(2,.002,0),(2,.002,3),(-2,.002,3)],[(0,1,2,3)],STONE)
    else: g=-.06 if name[:4] in('rubb','bone','cand','grav') else 0; o=mesh('ground plane',[(-3,-3,g),(3,-3,g),(3,3,g),(-3,3,g)],[(0,1,2,3)],STONE)
    P=keep; upd(); return o
def make(which):
    info={}
    for fn in PIECES:
        if which and fn.__name__ not in which: continue
        for low in((False,True) if fn.__name__ in LOWS else (False,)):
            n=build(fn,low); ob=PARTS[n]; pts=[o.matrix_world@v.co for o in ob for v in o.data.vertices]; big=max(max(abs(c) for c in p) for p in pts); s=math.ceil(big*1.04*20)/20
            pl=ao_plane(fn.__name__); random.seed(5); export(OUT+n+'.json',ob,[None],None,1.0,scale=s,ao_dist=AO_REACH.get(fn.__name__,.24),ao_also=[pl]); bpy.data.objects.remove(pl)
            tri=sum(len(p.vertices)-2 for o in ob for p in o.data.polygons)
            info[n]={'scale':s,'height':round(max(p.z for p in pts),3),'width':[round(max(p[a] for p in pts)-min(p[a] for p in pts),3) for a in(0,1)],'triangles':tri}
            if fn.__name__ in FLAMES: info[n]['flame']=FLAMES[fn.__name__]
            if fn.__name__=='candles': info[n]['flames']=[[x,y,round(h+.03,3)] for x,y,h,r in CANDLES]
            print('   ',n,info[n],'x',[round(f(p[a] for p in pts),3) for a in(0,1) for f in(min,max)])
    return info

# ---------------------------------------------------------------- look at what the game gets: read the json back
def game_mat():
    m=bpy.data.materials.new('From json'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    def A(x): a=n.new('ShaderNodeAttribute'); a.attribute_name=x; return a
    tc=n.new('ShaderNodeTexCoord'); ad=n.new('ShaderNodeVectorMath'); l.new(tc.outputs['Object'],ad.inputs[0]); l.new(A('off').outputs['Fac'],ad.inputs[1]); no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=5; no.inputs['Detail'].default_value=5; l.new(ad.outputs[0],no.inputs['Vector'])
    mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.34; mr.inputs[2].default_value=.62; l.new(no.outputs[0],mr.inputs[0]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(mr.outputs[0],mx.inputs[0]); l.new(A('dark').outputs['Color'],mx.inputs[6]); l.new(A('light').outputs['Color'],mx.inputs[7])
    m2=n.new('ShaderNodeMix'); m2.data_type='RGBA'; m2.blend_type='MULTIPLY'; m2.inputs[0].default_value=1; l.new(mx.outputs[2],m2.inputs[6]); l.new(A('ao').outputs['Fac'],m2.inputs[7]); l.new(m2.outputs[2],b.inputs['Base Color'])
    l.new(A('metal').outputs['Fac'],b.inputs['Metallic']); b.inputs['Roughness'].default_value=.7; l.new(A('light').outputs['Color'],b.inputs['Emission Color']); l.new(A('glow').outputs['Fac'],b.inputs['Emission Strength'])
    bu=n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.25; bu.inputs['Distance'].default_value=.02; l.new(no.outputs[0],bu.inputs['Height']); l.new(bu.outputs[0],b.inputs['Normal']); return m
GM=None; LOADED={}
def load(name):
    global GM
    if name in LOADED: return LOADED[name]
    GM=GM or game_mat(); d=json.load(open(OUT+name+'.json')); A=np.frombuffer(base64.b64decode(d['v']),dtype=[('p','<i2',3),('bone','u1'),('mat','u1'),('n','i1',3),('ao','u1'),('da','i1',3),('cl','u1'),('db','i1',3),('o','u1')]); I=np.frombuffer(base64.b64decode(d['i']),np.uint16).reshape(-1,3)
    me=bpy.data.meshes.new('json '+name); me.from_pydata((A['p']/32767*d['scale']).tolist(),[],I.tolist()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    for nm,f in(('light',lambda k:PAL[k][0]),('dark',lambda k:PAL[k][1])): a=me.attributes.new(nm,'FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.array([(*f(NAMES[k]),1) for k in A['mat']],np.float32).ravel())
    for nm,v in(('ao',A['ao']/255),('off',A['o'].astype(float)),('metal',[PAL[NAMES[k]][2]*.85 for k in A['mat']]),('glow',[PAL[NAMES[k]][3]*.15 for k in A['mat']])): a=me.attributes.new(nm,'FLOAT','POINT'); a.data.foreach_set('value',np.array(v,np.float32))
    me.materials.append(GM); me.normals_split_custom_set_from_vertices((A['n']/127).tolist()); LOADED[name]=me; return me
def place(name,x,y,yaw=0,z=0): o=bpy.data.objects.new(name,load(name)); col.objects.link(o); o.location=(x,y,z); o.rotation_euler=(0,0,R(yaw)); return o
def clear_lights():
    for o in [o for o in col.objects if o.type=='LIGHT']: bpy.data.objects.remove(o)
def floor(n,c=(.055,.05,.045)):
    me=bpy.data.meshes.new('floor'); me.from_pydata([(-n,-n,0),(n,-n,0),(n,n,0),(-n,n,0)],[],[(0,1,2,3)]); m=bpy.data.materials.new('floor'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.9; me.materials.append(m); col.objects.link(bpy.data.objects.new('floor',me))
def moon(yaw=40,e=1.6):
    d=bpy.data.lights.new('moon','SUN'); d.energy=e; d.color=(.50,.68,1); d.angle=.03; o=bpy.data.objects.new('moon',d); col.objects.link(o); o.rotation_euler=(R(48),0,R(yaw))
def fire(p,e=45):
    d=bpy.data.lights.new('fire','POINT'); d.energy=e; d.color=(1,.48,.16); d.shadow_soft_size=.1; o=bpy.data.objects.new('fire',d); col.objects.link(o); o.location=p
def look(path,target,yaw,dist,el,px,sm,lens=50,py=None):
    cd.type='PERSP'; cd.lens=lens; t=Vector(target); a=R(yaw); cam.location=t+Vector((math.sin(a)*math.cos(R(el)),-math.cos(a)*math.cos(R(el)),math.sin(R(el))))*dist; cam.rotation_euler=(t-cam.location).to_track_quat('-Z','Y').to_euler(); engine(px,sm); sc.render.resolution_y=py or px; sc.render.film_transparent=False; sc.render.filepath=path; bpy.ops.render.render(write_still=True)
def tile(files,cols,path):
    from PIL import Image
    im=[Image.open(f).convert('RGB') for f in files]; w,h=im[0].size; r=-(-len(im)//cols); s=Image.new('RGB',(w*cols,h*r))
    for i,q in enumerate(im): s.paste(q,(i%cols*w,i//cols*h))
    s.save(path)
# the test map: letters are explained in KIND
MAP=["abcnabca",
     "c......b",
     "a.p..P.x",
     "n......y",
     "b..xb..a",
     "a..y...c",
     "c..a...b",
     "abynaG.a"]
KIND=dict(a='wall_a',b='wall_b',c='wall_c',n='wall_niche',x='wall_broken_a',y='wall_broken_b',p='pillar',P='pillar_broken')
def scene(args):
    clear_lights(); sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.03,.045,.09,1); sc.world.node_tree.nodes['Background'].inputs[1].default_value=.5; C=1.57; q=random.Random(3); low=[]
    xy=lambda i,j:((i-3.5)*C,(3.5-j)*C)
    for j,row in enumerate(MAP):
        for i,k in enumerate(row):
            if k in KIND: place(KIND[k],*xy(i,j),q.choice((0,90,180,270)) if k not in 'P' else 0)
    def torch_(i,j,side): # on the side of cell i,j: 0=-y 90=+x 180=+y 270=-x
        x,y=xy(i,j); a=R(side); dx,dy=math.sin(a)*H,-math.cos(a)*H; place('torch',x+dx,y+dy,side); n=Vector((math.sin(a),-math.cos(a)))*.30; fire((x+dx+n.x,y+dy+n.y,1.68))
    torch_(2,0,0); torch_(6,0,0); torch_(0,5,90); torch_(3,5,90); torch_(7,4,270)
    x,y=xy(5,3); place('brazier',x,y+.1); fire((x,y+.1,1.05),55)
    x,y=xy(1,6); place('candles',x-.4,y+.4); fire((x-.4,y+.4,.45),6)
    for n,i,j,dx,dy,w in(('sarcophagus',2,5,-.35,0,90),('grave',5,5,.2,.2,20),('grave',6,6,.1,-.1,-15),('rubble_a',1,1,-.2,.2,0),('rubble_b',6,3,.3,0,50),('rubble_c',4,3,0,-.3,10),('bones_a',3,2,.2,-.2,30),('bones_b',1,4,-.2,0,140),('rubble_a',5,6,-.6,.2,80),('gem',3,1,0,-.2,0),('coin',4,1,-.3,-.1,0),('chest_item',4,2,.1,.1,20),('orb',4,1,.4,-.1,0),('bones_b',6,1,.1,.1,0)):
        x,y=xy(i,j); place(n,x+dx,y+dy,w)
    place('gate',*xy(5,7)); floor(9); moon(); sc.view_settings.exposure=1.15
    views=[a for a in args if a in 'SEWN' and len(a)==1] or list('SEWN'); num=[int(a) for a in args if a.isdigit()]; px=num[0] if num else 640; sm=num[1] if len(num)>1 else 24; f=[]
    for v in views: p=f'/tmp/sc_{v}.png'; look(p,(0,0,.3),dict(S=0,E=90,N=180,W=270)[v],15.5,50,px,sm); f.append(p)
    tile(f,2 if len(f)>1 else 1,HERE+'scene.png' if len(f)==4 else '/tmp/scene_part.png')
    if 'close' in args:
        look('/tmp/c0.png',(1.6,2.3,.6),25,8,48,800,sm); look('/tmp/c1.png',(-1.5,-2.8,.6),200,7.5,48,800,sm); tile(['/tmp/c0.png','/tmp/c1.png'],2,'/tmp/close.png')
def sheet(names):
    clear_lights(); moon(50,2.2); bg=sc.world.node_tree.nodes['Background'].inputs; bg[0].default_value=(.05,.06,.09,1); bg[1].default_value=.9; f=[]; FX=dict(torch=(.5,-28,12),grave=(.4,20,42),sarcophagus=(.35,-28,48))
    floor(400,(.07,.065,.06))
    for i,n in enumerate(names):
        o=place(n,i*7,0); s=max(o.dimensions); z=o.dimensions.z; zc=1.45 if n=='torch' else .33 if n in('gem','orb') else z*.45; _,yw,el=FX.get(n.replace('_low',''),(0,-28,42))
        if n=='torch': s=.7; place('wall_a',i*7,H)
        fire((i*7-1.2*s,-1.8*s,zc+1.0*s),22*s*s); look(f'/tmp/sh_{i}.png',(i*7,0,zc),yw,s*2.5+.05,el,400,16); f.append(f'/tmp/sh_{i}.png')
    tile(f,5,'/tmp/sheet.png')

if ARGS[:1]==['scene']: scene(ARGS[1:])
elif ARGS[:1]==['sheet']: sheet(ARGS[1:])
else:
    info=make(ARGS)
    if not ARGS:
        json.dump(info,open(HERE+'INFO.json','w'),indent=1); x=0
        for n in info: J[n].location=(x if not n.endswith('_low') else x-2.4,0 if not n.endswith('_low') else 3,0); x+=2.4 if not n.endswith('_low') else 0
        upd(); clear_lights(); moon(); sc.render.engine='CYCLES'; bpy.ops.wm.save_as_mainfile(filepath=HERE+'crypt.blend')
