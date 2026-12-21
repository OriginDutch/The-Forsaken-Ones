"""The hero of Untitled exile game: a gaunt exile mage, his default robes and one gear set, all on the archer's skeleton.
python3 hero.py            builds and exports everything, writes INFO.json and hero.blend
python3 hero.py build      builds only (for use with exec in another script)"""
exec(open('/home/claude/v3/kit.py').read())
import json,numpy as np
OUT='/home/claude/v3/out/'; HERE='/home/claude/v3/hero/'
MODE=globals().get('HERO_MODE') or (sys.argv[1] if len(sys.argv)>1 else 'all')

# ================================================================ skeleton (he looks towards -Y)
joint('Root',None,(0,0,0)); joint('Hips','Root',(0,0,.92)); joint('Spine','Hips',(0,.02,.08)); joint('Chest','Spine',(0,0,.22)); joint('Neck','Chest',(0,-.02,.33)); joint('Head','Neck',(0,-.04,.1))
for s,x in(('L',1),('R',-1)):
    joint('Shoulder.'+s,'Chest',(.215*x,0,.25)); joint('Elbow.'+s,'Shoulder.'+s,(0,0,-.31)); joint('Wrist.'+s,'Elbow.'+s,(0,0,-.29))
    joint('Hip.'+s,'Hips',(.1*x,0,-.02)); joint('Knee.'+s,'Hip.'+s,(0,0,-.43)); joint('Ankle.'+s,'Knee.'+s,(0,0,-.41))
joint('Cape top','Chest',(0,.125,.3)); joint('Cloth front','Hips',(0,-.08,0)); joint('Cloth back','Hips',(0,.1,.02)); joint('Skirt.L','Hips',(.13,0,0)); joint('Skirt.R','Hips',(-.13,0,0))
BONES=list(J.values())

# ================================================================ extra building blocks
SETS={}; CUR=[None]; SLOT={}                       # SLOT: object -> number of its cloth wave channel (0..7)
def model(n): CUR[0]=n; SETS.setdefault(n,[])
def reg(o,keep=None,lod=0):
    """lod 0: in both versions, 1: only in the full one, 2: only in the low one"""
    if keep is not None: o['keep']=keep
    o['lod']=lod; SETS[CUR[0]].append(o); return o
def mesh(name,parent,vs,fs,m,keep=1.,thick=0,lod=0,bevel=0):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs],[],fs); me.validate(); o=bpy.data.objects.new(name,me); col.objects.link(o); put(o,name,parent,m,True,bevel)
    if thick: so=o.modifiers.new('Thick','SOLIDIFY'); so.thickness=thick; so.offset=-1
    return reg(o,keep,lod)
def Bl(name,parent,loc,size,m,rot=(0,0,0),k=.1): return reg(ball(name,parent,loc,size,m,rot),k)
def Bx(name,parent,loc,size,m,rot=(0,0,0),bevel=.008): return reg(box(name,parent,loc,size,m,tuple(R(a) for a in rot),bevel),1)
def La(name,parent,a,b,prof,m,seg=12,flat=1): return reg(lathe(name,parent,a,b,prof,m,seg,flat),1)
def smoothline(pts,rad,n):
    P=[Vector(p) for p in pts]; k=len(P); out=[];ro=[]
    for i in range((k-1)*n+1):
        a=i/n; j=min(int(a),k-2); u=a-j; p0=P[max(j-1,0)];p1=P[j];p2=P[j+1];p3=P[min(j+2,k-1)]
        out.append(.5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3)); ro.append(rad[j]+(rad[j+1]-rad[j])*u)
    return out,ro
def sweep(name,parent,pts,rad,m,seg=6,n=1,cyc=False,flat=1,up=(0,0,1),lod=0):
    """a round (or flat) bar along a line"""
    if isinstance(rad,(int,float)): rad=[rad]*len(pts)
    P,r=([Vector(p) for p in pts],rad) if n==1 else smoothline(pts,rad,n); k=len(P); vs=[];fs=[]; prev=None
    for i in range(k):
        d=((P[(i+1)%k]-P[i-1]) if cyc else (P[min(i+1,k-1)]-P[max(i-1,0)])).normalized()
        a=(Vector(up) if prev is None or cyc else prev); a=a-d*a.dot(d)
        if a.length<.05: a=Vector((1,0,0))-d*d.x
        a.normalize(); prev=a; b=d.cross(a)
        for j in range(seg): w=(j+.5)/seg*math.tau; vs.append(P[i]+(a*math.cos(w)*flat+b*math.sin(w))*r[i])
    for i in range(k if cyc else k-1):
        for j in range(seg): q=(j+1)%seg; h=(i+1)%k; fs.append((i*seg+j,i*seg+q,h*seg+q,h*seg+j))
    if not cyc: fs.append(tuple(range(seg))[::-1]); fs.append(tuple((k-1)*seg+j for j in range(seg)))
    return mesh(name,parent,vs,fs,m,lod=lod)
def shell(name,parent,rings,m,seg=20,fold=0,nf=9,ph=0,thick=0,cap=True,keep=1.,tear=0,seed=1,box_=0,lod=0):
    """rings (cx,cy,z,rx,ry) from top to bottom. fold: pleats that grow downwards. box_: squarer outline"""
    rnd=random.Random(seed); T=[rnd.random() for _ in range(seg)]; vs=[];fs=[]; N=len(rings)
    for k,(cx,cy,z,rx,ry) in enumerate(rings):
        f=k/(N-1)
        for i in range(seg):
            w=i/seg*math.tau; c,s=math.cos(w),math.sin(w); e=1+box_*.18*(math.sin(2*w)**2); q=e*(1+fold*f*math.sin(w*nf+ph)); vs.append((cx+c*rx*q,cy+s*ry*q,z-(tear*T[i] if k==N-1 else 0)))
    for k in range(N-1):
        for i in range(seg): j=(i+1)%seg; fs.append((k*seg+i,(k+1)*seg+i,(k+1)*seg+j,k*seg+j))
    if cap and not thick: fs.append(tuple(range(seg))); fs.append(tuple((N-1)*seg+i for i in range(seg))[::-1])
    return mesh(name,parent,vs,fs,m,keep,thick,lod)
def ringbar(name,parent,c,rx,ry,r,m,n=20,seg=5,tilt=0,flat=1,wob=0):
    return sweep(name,parent,[(c[0]+math.cos(i/n*math.tau)*rx,c[1]+math.sin(i/n*math.tau)*ry,c[2]+tilt*math.sin(i/n*math.tau)+wob*math.sin(i*2.4)) for i in range(n)],r,m,seg,cyc=True,flat=flat)
def drape(slot,name,parent,origin,a0,a1,top,bot,m,cols=10,rows=6,rip=.3,seed=1,fold=.022,nf=3.2,amp=.15,closed=False,thick=.011,bulge=.0,torn=1):
    """torn cloth hanging around the body: a slice (a0..a1 degrees, 0 = front, + = his left) of a widening cone.
    top/bot: (cx,cy,z,rx,ry) in the space of the joint that 'origin' is measured from. Same moving waves as rag() in the kit."""
    rnd=random.Random(seed); jag=[rnd.random() for _ in range(64)]; L=top[2]-bot[2]; O=Vector(origin)
    for lod,(C,Q) in((1,(cols,rows)),(2,(max(4,round(cols*.5)),max(2,round(rows*.5))))):
        vs=[];fs=[];dv=[]; n=C if closed else C+1
        for j in range(Q+1):
            t=j/Q
            for i in range(n):
                u=i/C; w=R(a0+(a1-a0)*u); g=u*14; gi=int(g)%63; cut=1-rip*(jag[gi]*(1-g%1)+jag[gi+1]*(g%1))*torn; tt=t*(1-(1-cut)*t**1.5)
                f=fold*(.35+t)*math.sin(u*nf*math.tau+seed); sx,cy=math.sin(w),-math.cos(w); b=bulge*math.sin(tt*math.pi)
                rx=mix(top[3],bot[3],tt)+f+b; ry=mix(top[4],bot[4],tt)+f+b; vs.append(Vector((mix(top[0],bot[0],tt)+sx*rx,mix(top[1],bot[1],tt)+cy*ry,mix(top[2],bot[2],tt)))-O); dv.append((Vector((sx,cy,0)),Vector((-cy,sx,0)),t,u))
        for j in range(Q):
            for i in range(C): k=j*n+i; h=j*n+(i+1)%n; fs.append((k,k+n,h+n,h))
        o=mesh('S%d %s'%(slot,name),parent,vs,fs,m,None,thick,lod)
        if 'keep' in o: del o['keep']
        o.shape_key_add(name='Basis')
        for nm,ph in(('Wave a',0),('Wave b',math.pi/2)):
            k=o.shape_key_add(name=nm); k.slider_min=-1
            for i,(no,ta,t,u) in enumerate(dv): k.data[i].co=Vector(vs[i])+no*amp*L*t**1.4*math.sin(t*4.2+u*2.2+ph)+ta*.035*L*t*math.sin(t*3+ph)
        SLOT[o]=slot
def arch(name,parent,rows,m,n=18,thick=.012,power=1,a=150,wob=0,keep=1.,lod=0):
    """hood shape: arches from front to back. rows (y,half width,top,bottom,lean of the top)"""
    vs=[];fs=[]; a0=a
    for k,(y,wx,zt,zb,le) in enumerate(rows):
        zc=zb+(zt-zb)*.55; a=mix(a0,180,min(1,k/3))
        for i in range(n+1):
            w=R(-a+2*a*i/n); s,c=math.sin(w),math.cos(w); S=abs(s)**power*(1 if s>0 else -1); C=abs(c)**power*(1 if c>0 else -1)
            vs.append((S*wx*(1-.16*max(0,c)**3),y-le*max(0,c)+wob*math.sin(i*2.1+k*1.3),zc+C*((zt-zc) if c>0 else (zc-zb))))
    for k in range(len(rows)-1):
        for i in range(n): q=k*(n+1)+i; fs.append((q,q+1,q+n+2,q+n+1))
    return mesh(name,parent,vs,fs,m,keep,thick,lod)
def frame(g,n): g=Vector(g).normalized(); n=Vector(n); n=(n-g*n.dot(g)).normalized(); return Matrix((g,n,g.cross(n))).transposed()
def orient(name,l1,l2,w1,w2):
    """turn a joint so that its own directions l1,l2 point along w1,w2 in the world"""
    o=J[name]; m=frame(w1,w2)@frame(l1,l2).transposed(); o.rotation_euler=(o.parent.matrix_world.to_3x3().normalized().inverted()@m).to_euler('XYZ',o.rotation_euler); upd()

# grip: G along the thing he holds (towards the thumb), E across it towards the finger tips, N the palm side
GA=R(50); G_=Vector((0,-math.sin(GA),-math.cos(GA))); E_=Vector((0,math.cos(GA),-math.sin(GA)))
def grip(s): n=Vector((-1 if s=='L' else 1,0,0)); return n,n*.03+Vector((0,0,-.078))
def hand(s,m,inf=0,tips=True,nm='Hand'):
    n,C=grip(s); W='Wrist.'+s; P=lambda a,b,c:C+G_*a+n*b+E_*c
    shell(nm+' palm',W,[(0,0,.012,.02+inf,.024+inf),(0,0,-.015,.022+inf,.03+inf),(-.002*n.x,.002,-.05,.021+inf,.042+inf),(-.002*n.x,.006,-.082,.018+inf,.042+inf),(-.002*n.x,.01,-.098,.011+inf,.034+inf)],m,10)
    for i in range(4):
        a=(1.5-i)*.0195; r=(.0098 if i<3 else .0085)+inf; L=[P(a,-.033,.0),P(a*.98,-.022,.026),P(a*.95,.008,.033),P(a*.92,.028,.014),P(a*.92,.026,-.008)]
        sweep(nm+' finger',W,L,[r*1.12,r*1.1,r,r*.92,r*.7],m,5 if inf else 6,up=tuple(G_),lod=1); sweep(nm+' finger',W,[L[0],L[1],L[2],L[4]],[r*1.2,r*1.2,r*1.1,r*.9],m,3,up=tuple(G_),lod=2)
    sweep(nm+' thumb',W,[(0.004*n.x,-.018,-.03),P(.038,.0,-.026),P(.043,.026,-.006),P(.036,.034,.014)],[r*1.5,r*1.45,r*1.2,r*.8],m,6)

# ================================================================ hero_core: what always shows
model('hero_core')
def head():
    nx,nz=34,26; vs=[];fs=[]; g=lambda x,c,s:math.exp(-((x-c)/s)**2)
    for k in range(nz+1):
        f=k/nz*math.pi; f=f-.10*math.sin(2*f)
        for i in range(nx):
            w=i/nx*math.tau; w=w-.62*math.sin(w)                                   # more points in the face (w=0 is the front)
            x,y,z=math.sin(f)*math.sin(w),-math.sin(f)*math.cos(w),math.cos(f); X,Y,Z=x*.083,y*.104,.078+z*.122
            low=max(0,min(1,(.055-Z)/.11)); fr=max(0,-y)**.6
            X*=1-.30*low; Y=Y*(1-.10*low) if Y<0 else Y*(1-.35*low)
            a=abs(X); d=0
            d+=.011*g(Z,.098,.011)*g(a,.026,.026)                                   # brow
            d-=.021*g(Z,.076,.013)*g(a,.031,.017)                                   # eyes lie deep
            d+=(.012+.020*max(0,min(1,(.088-Z)/.055)))*g(a,0,.0105)*max(0,min(1,(Z-.022)/.012))*max(0,min(1,(.108-Z)/.02)) # nose
            d+=.013*g(Z,.047,.013)*g(a,.052,.015); d-=.015*g(Z,.008,.020)*g(a,.045,.014)     # cheekbone and hollow cheek
            d+=.005*g(Z,.004,.006)*g(a,0,.02)-.006*g(Z,-.005,.0035)*g(a,0,.022)+.005*g(Z,-.013,.006)*g(a,0,.018) # mouth
            d+=.011*g(Z,-.038,.014)*g(a,0,.02)                                      # chin
            vs.append((X*(1+.06*g(Z,.047,.015)),Y-d*fr,Z))
    for k in range(nz):
        for i in range(nx): j=(i+1)%nx; fs.append((k*nx+i,(k+1)*nx+i,(k+1)*nx+j,k*nx+j))
    return mesh('Head','Head',vs,fs,SKIN,.62)
head()
for x in(1,-1):
    Bl('Eye','Head',(.031*x,-.079,.076),(.0125,.011,.0095),BONE,k=.06); Bl('Pupil','Head',(.030*x,-.0875,.0755),(.0055,.005,.006),HOLE,k=.04)
    sweep('Eyebrow','Head',[(.010*x,-.117,.094),(.030*x,-.113,.101),(.052*x,-.092,.097)],[.0045,.0055,.003],LEATHER,4); Bl('Ear','Head',(.084*x,.008,.062),(.010,.020,.028),SKIN,(0,0,.35*x),.05)
sweep('Moustache','Head',[(-.036,-.078,-.018),(-.018,-.099,.006),(0,-.106,.011),(.018,-.099,.006),(.036,-.078,-.018)],[.004,.0075,.006,.0075,.004],LEATHER,5)
bv=[];bf=[]; K=10
for j in range(4):
    t=j/3
    for i in range(K+1): # short beard: a shell under the jaw
        w=R(-96+192*i/K); e=abs(i/K-.5)*2; zt=-.014+.056*e**2.2; zb=-.073-.022*(1-e)+.085*e**3+.006*math.sin(i*2.6); q=math.sin(t*math.pi)*.012; bv.append((math.sin(w)*(.066*(1-.25*t*(1-e))+q),-math.cos(w)*(.098*(1-.10*t)+q)+.004,mix(zt,zb,t)))
for j in range(3):
    for i in range(K): k=j*(K+1)+i; bf.append((k,k+K+1,k+K+2,k+1))
mesh('Beard','Head',bv,bf,LEATHER,1,.012)
shell('Neck','Neck',[(0,-.028,.13,.045,.047),(0,-.018,.06,.045,.048),(0,-.005,0,.05,.052),(0,.005,-.06,.07,.06)],SKIN,10)
for x in(1,-1): sweep('Neck sinew','Neck',[(.036*x,-.052,.10),(.026*x,-.062,.04),(.012*x,-.056,-.02)],[.007,.009,.006],SKIN,4)
for s,x in(('L',1),('R',-1)):
    hand(s,SKIN); shell('Forearm','Elbow.'+s,[(0,0,.02,.03,.032),(0,.003,-.07,.037,.038),(0,.002,-.17,.029,.030),(0,0,-.25,.022,.025),(0,0,-.30,.021,.026)],SKIN,9)
    shell('Shin','Knee.'+s,[(0,-.005,.055,.04,.04),(0,-.012,.0,.047,.05),(0,.004,-.06,.04,.044),(0,.016,-.13,.044,.052),(0,.013,-.20,.038,.046),(0,.004,-.30,.027,.032),(0,.0,-.375,.028,.034),(0,.004,-.43,.026,.034)],SKIN,8); Bl('Kneecap','Knee.'+s,(0,-.038,0),(.032,.022,.036),SKIN,k=.07)
    vs=[];fs=[]; F=[(.048,.020,-.060,-.086,.0),(.040,.030,-.030,-.0925,.0),(.005,.033,-.008,-.0925,.0),(-.04,.034,-.028,-.086,-.002),(-.085,.041,-.052,-.0925,-.002),(-.118,.040,-.066,-.0925,-.002)] # foot: slices from heel to ball (y, half width, top, sole, shift)
    for y,w,zt,zb,sh in F:
        for i in range(9): a=i/9*math.tau; vs.append((sh*x+math.sin(a)*w,y,(zt+zb)/2+math.cos(a)*(zt-zb)/2*(1 if math.cos(a)>0 else 1)))
    for k in range(5):
        for i in range(9): j=(i+1)%9; fs.append((k*9+i,k*9+j,(k+1)*9+j,(k+1)*9+i))
    fs+= [tuple(range(9))[::-1],tuple(45+i for i in range(9))]; mesh('Foot','Ankle.'+s,vs,fs,SKIN)
    for i in range(5): q=(i-2)*.0165*-x-.002*x; r=[.0135,.0105,.010,.0095,.0085][i]; e=[-.158,-.160,-.154,-.146,-.136][i]; sweep('Toe','Ankle.'+s,[(q,-.105,-.075),(q*1.06,e+.022,-.077),(q*1.06,e,-.084)],[r,r*1.02,r*.65],SKIN,5,lod=1); sweep('Toe','Ankle.'+s,[(q,-.105,-.075),(q*1.06,e+.022,-.077),(q*1.06,e,-.084)],[r,r*1.02,r*.65],SKIN,3,lod=2)
    for k in(1,-1): Bl('Ankle bone','Ankle.'+s,(.027*k,.004,-.004),(.011,.014,.014),SKIN,k=.04)

# ================================================================ the robes
def body(m,sg=0):
    """torso, sleeves and thighs, the same shape under both chest pieces"""
    shell('Robe hips','Hips',[(0,.01,.11,.138,.112),(0,.01,.03,.142,.116),(0,.01,-.06,.140,.118),(0,.01,-.13,.115,.10)],m,16-sg)
    shell('Robe waist','Spine',[(0,-.005,.30,.132,.105),(0,-.005,.235,.158,.126),(0,-.005,.14,.157,.124),(0,-.005,.05,.150,.122),(0,-.005,-.04,.142,.116)],m,18-sg,.03,5)
    shell('Robe chest','Chest',[(0,.0,.375,.060,.062),(0,.005,.335,.095,.082),(0,.005,.29,.165,.108),(0,0,.22,.185,.126),(0,-.004,.13,.175,.132),(0,-.004,.03,.164,.127),(0,-.004,-.06,.142,.108)],m,20-sg,.02,7,1)
    for s in'LR':
        shell('Sleeve top','Shoulder.'+s,[(0,0,.075,.03,.035),(0,0,.052,.062,.066),(0,0,.0,.075,.078),(0,0,-.08,.064,.068),(0,.004,-.2,.056,.062),(0,.008,-.315,.056,.064),(0,.008,-.35,.035,.04)],m,12-sg//2,.05,4,s=='L')
        shell('Robe thigh','Hip.'+s,[(0,0,.06,.07,.08),(0,0,-.02,.086,.092),(0,0,-.2,.074,.080),(0,-.004,-.36,.064,.070),(0,-.004,-.46,.062,.066),(0,0,-.50,.045,.05)],m,10-sg//2)
def skirt(m,f,b,sd,seed,rip,n=(11,6,10,7,11,7),fw=48):
    top=(0,.01,.035); O={k:J[k].location for k in('Cloth front','Cloth back','Skirt.L','Skirt.R')}
    drape(2,'skirt left','Skirt.L',O['Skirt.L'],22,162,(*top,.150,.124),(0,.01,-sd,.245,.225),m,n[0],n[1],rip,seed,.02,3.1)
    drape(3,'skirt right','Skirt.R',O['Skirt.R'],-162,-22,(*top,.150,.124),(0,.01,-sd,.245,.225),m,n[0],n[1],rip,seed+1,.02,3.1)
    drape(0,'skirt front','Cloth front',O['Cloth front'],-fw,fw,(*top,.160,.134),(0,.0,-f,.270,.252),m,n[2],n[3],rip,seed+2,.016,2.1)
    drape(1,'skirt back','Cloth back',O['Cloth back'],128,232,(*top,.158,.132),(0,.02,-b,.275,.262),m,n[4],n[5],rip,seed+3,.02,2.6)
def sleeves(m,seed,rip,end=-.235,w=.076,d=.115,n=(12,4)):
    for s,q in(('L',5),('R',6)): drape(q,'sleeve '+s,'Elbow.'+s,(0,0,0),0,360,(0,.004,.035,.058,.062),(0,.045,end,w,d),m,*n,rip,seed+q,.006,4,.10,True)
model('robe_chest'); body(ROBE); skirt(ROBE,.60,.66,.62,11,.20); sleeves(ROBE,3,.25)
shell('Robe mantle','Chest',[(0,0,.350,.130,.118),(0,.002,.305,.188,.142),(0,.004,.235,.234,.172),(0,.004,.150,.254,.190)],ROBE,20,.05,7,.9,.011,cap=False,tear=.07,seed=12)
# collar edge, mended places, a torn under layer
for x in(1,-1): sweep('Robe seam','Chest',[(.055*x,-.07,.345),(.045*x,-.125,.27),(.0,-.142,.14),(-.035*x,-.134,.03),(-.05*x,-.126,-.04)],[.014,.015,.014,.013,.011],ROBE,5,2,flat=.7,up=(0,-1,0))
def patch(parent,c,n,w,h,m,seed):
    """a sewn-on piece that follows a round body: c centre of the body, n direction angle"""
    rr=random.Random(seed); vs=[];fs=[]
    for j in range(4):
        for i in range(4): a=R(n)+(i/3-.5)*w; z=c[4]+(.5-j/3)*h; e=.006 if 0<i<3 and 0<j<3 else -.004; vs.append((c[0]+math.sin(a)*(c[2]+e)+0,c[1]-math.cos(a)*(c[3]+e),z+rr.uniform(-.008,.008)))
    for j in range(3):
        for i in range(3): k=j*4+i; fs.append((k,k+4,k+5,k+1))
    mesh('Patch',parent,vs,fs,m,1,.008)
patch('Spine',(0,-.005,.157,.124,.115),152,.6,.12,CLOTH,2); patch('Spine',(0,-.005,.152,.124,.17),-48,.6,.09,CLOTH,4)

model('robe_head')
arch('Hood','Head',[(-.150,.094,.212,-.100,.026),(-.100,.114,.232,-.125,.012),(-.03,.126,.240,-.145,0),(.04,.126,.236,-.150,0),(.105,.104,.216,-.150,0),(.150,.070,.190,-.12,0),(.185,.030,.158,-.02,0),(.205,.006,.120,.09,0)],ROBE,18,.013,.92,152,.003)
sweep('Hood rim','Head',[(math.sin(R(a))*.096*(1-.16*max(0,math.cos(R(a)))**3),-.150-.026*max(0,math.cos(R(a))),.0716+(math.cos(R(a))*(.1404 if math.cos(R(a))>0 else .1716))) for a in range(-150,151,20)],.013,ROBE,5,up=(0,-1,0),flat=1.25)
shell('Hood collar','Chest',[(0,-.012,.42,.085,.085),(0,-.006,.385,.102,.104),(0,0,.345,.142,.122),(0,.004,.295,.190,.142),(0,.004,.235,.214,.158),(0,.004,.205,.218,.162)],ROBE,16,.05,6,.6,.012,tear=.05,seed=5)
ringbar('Hood fold','Chest',(0,-.008,.372),.116,.112,.021,ROBE,14,5,tilt=.018,wob=.003)
sweep('Hood point','Chest',[(0,.13,.33),(.01,.175,.27),(.005,.182,.16),(-.004,.172,.07)],[.034,.036,.024,.006],ROBE,6,2)

model('robe_gloves')
def wrapring(parent,z,rx,ry,h,m,tilt,cy=0,seg=7): # one turn of bandage
    ringbar('Wrap',parent,(0,cy,z),rx,ry,h,m,seg,4,tilt,flat=1.0)
for s,x in(('L',1),('R',-1)):
    for i,(z,r) in enumerate([(-.120,.033),(-.150,.031),(-.180,.029),(-.208,.027),(-.236,.0255)]): wrapring('Elbow.'+s,z,r,r+.002,.0155,STRING if i%3 else CLOTH,.010*(-1)**i)
    wrapring('Wrist.'+s,-.03,.026,.037,.012,STRING,.010,.001); wrapring('Wrist.'+s,-.052,.024,.041,.012,STRING,-.008,.004); sweep('Wrap end','Elbow.'+s,[(.022*x,.026,-.235),(.03*x,.05,-.25),(.026*x,.07,-.285),(.03*x,.066,-.32)],[.012,.013,.012,.006],STRING,4,flat=.35)
model('robe_boots')
for s,x in(('L',1),('R',-1)):
    for i,(z,rx,ry,c) in enumerate([(-.205,.041,.050,.013),(-.238,.0385,.046,.010),(-.271,.035,.042,.006),(-.304,.032,.038,.003),(-.337,.031,.037,.002),(-.370,.032,.038,.001)]): wrapring('Knee.'+s,z,rx,ry,.0165,CLOTH if i in(1,4) else STRING,.012*(-1)**i,c,8)
    for y,w,zt in((-.02,.036,-.018),(-.048,.038,-.034),(-.076,.042,-.046)): sweep('Foot wrap','Ankle.'+s,[(math.sin(i/8*math.tau)*(w+.004),y+.012*math.sin(i*1.9),(zt-.088)/2+math.cos(i/8*math.tau)*(zt+.090)/2) for i in range(8)],.0135,STRING if y<-.03 else CLOTH,4,cyc=True,up=(0,1,0),flat=1.2)
    sweep('Wrap end','Knee.'+s,[(.03*x,.035,-.20),(.045*x,.055,-.225),(.042*x,.062,-.27)],[.012,.013,.005],STRING,4,flat=.35)
model('robe_belt')
for k,(z,t) in enumerate(((.052,.010),(.022,-.006))): # twisted rope: two strands
    for h in(0,math.pi): n=27; sweep('Rope','Hips',[(math.cos(a)*(.160+.0095*math.cos(a*9+h)),.01+math.sin(a)*(.134+.0095*math.cos(a*9+h)),z+t*math.sin(a)+.0095*math.sin(a*9+h)) for a in(i/n*math.tau for i in range(n))],.0125,STRING,3,cyc=True)
Bl('Knot','Hips',(.045,-.140,.035),(.032,.024,.030),STRING,k=.08)
for k,(x,l) in enumerate(((.002,.30),(.030,.23))):
    sweep('Rope end','Cloth front',[(.045,-.070,.03),(.045+x,-.092,-.05),(.05+x,-.108,-.05-l*.5),(.045+x*1.4,-.135,-.04-l)],[.011,.0115,.011,.010],STRING,5,2); Bl('Rope knot','Cloth front',(.045+x*1.4,-.136,-.045-l),(.018,.018,.020),STRING,k=.05); sweep('Rope brush','Cloth front',[(.045+x*1.4,-.136,-.05-l),(.045+x*1.5,-.142,-.095-l)],[.010,.017],STRING,5)

# ================================================================ the gear set
def nail(name,parent,a,b,r,m=IRON,seg=5): return La(name,parent,a,b,[(0,r*1.1),(1,r*.08)],m,seg)
def stud(name,parent,p,d,r,h,m=BRASS,seg=4): p,d=Vector(p),Vector(d).normalized(); return La(name,parent,p-d*h*.5,p+d*h,[(0,r*1.1),(1,r*.45)],m,seg)
def link(parent,c,r,w,m,side,h=1.35): # chain link
    v=[(math.cos(i/6*math.tau)*r,math.sin(i/6*math.tau)*r*h) for i in range(6)]; return sweep('Link',parent,[(c[0]+(a if side else 0),c[1]+(0 if side else a),c[2]+b) for a,b in v],w,m,3,cyc=True,up=(.3,.3,.1))
model('gear_weapon'); n,C=grip('R'); W='Wrist.R'; P=lambda a,b=0,c=0:C+G_*a+Vector((1,0,0))*b+E_*c
TIP=.60
La('Rod iron',W,P(-.20),P(.50),[(0,.008),(1,.008)],IRON,6)
La('Rod grip',W,P(-.062),P(.062),[(0,.0155),(.1,.0165),(.3,.0145),(.5,.016),(.7,.0145),(.9,.0165),(1,.0155)],LEATHER,9)
for a,b,r in((.085,.215,.0165),(.235,.350,.0155),(.368,.462,.0145)): La('Knuckle bone',W,P(a),P(b),[(0,r*1.1),(.06,r*1.75),(.16,r*1.6),(.32,r*.95),(.5,r*.82),(.68,r*.95),(.84,r*1.5),(1,r*1.2)],BONE,7,.82)
for a,r in((.074,.021),(.225,.020),(.359,.019),(-.072,.021)): La('Rod band',W,P(a-.009),P(a+.009),[(0,r),(.5,r*1.2),(1,r)],IRON,7)
La('Rod tail',W,P(-.08),P(-.150),[(0,.0145),(.2,.024),(.35,.020),(.6,.013),(.85,.018),(1,.010)],BONE,9); nail('Rod spike',W,P(-.142),P(-.200),.011)
La('Rod head',W,P(.455),P(.515),[(0,.016),(.3,.027),(.6,.032),(1,.021)],IRON,8)
for i in range(5):
    w=i/5*math.tau+.3; u=lambda a,r:P(a,math.cos(w)*r,math.sin(w)*r); m=BONE if i%5 in(0,2,3) else IRON
    sweep('Claw',W,[u(.495,.022),u(.535,.052),u(.590,.060),u(.640,.038),u(.672+.02*(i==0),.012)],[.0105,.0125,.0105,.008,.002],m,4,up=tuple(G_)); Bl('Claw knuckle',W,u(.540,.055),(.0155,.0155,.0155),m,k=.025)
Bl('Core',W,P(TIP),(.030,.030,.030),GHOST,k=.10)
for i in range(3): w=i*2.1+.8; sweep('Wisp',W,[P(.54,math.cos(w)*.018,math.sin(w)*.018),P(TIP,math.cos(w+.9)*.034,math.sin(w+.9)*.034),P(.655,math.cos(w+1.8)*.012,math.sin(w+1.8)*.012)],[.002,.006,.001],GHOST,4,up=tuple(G_))
sweep('Charm cord',W,[P(.225,-.02,0),P(.21,-.040,.02),P(.19,-.044,.055)],.0032,STRING,4); Bl('Charm tooth',W,P(.183,-.044,.072),(.007,.007,.020),BONE,k=.05)
RODTIP=P(TIP)

model('gear_off'); W='Wrist.L'; n,CL_=grip('L'); rotL=Matrix((Vector((1,0,0)),-G_,-E_)).transposed() # the lantern's own space: z up along the chain, -y along the grip
lm=Matrix.Translation(CL_)@rotL.to_4x4()
def inlan(fn,*a,**k): # build at the hand in lantern space, then bake the turn into the mesh
    i=len(SETS['gear_off']); fn(*a,**k)
    for o in SETS['gear_off'][i:]:
        m=lm@(Matrix.LocRotScale(o.location,o.rotation_euler,o.scale)); o.matrix_parent_inverse=Matrix(); o.location,q,o.scale=m.decompose(); o.rotation_euler=q.to_euler()
def lantern():
    La('Handle',W,(0,-.055,0),(0,.055,0),[(0,.011),(.15,.013),(.5,.014),(.85,.013),(1,.011)],LEATHER,7)
    for y in(1,-1): sweep('Bail',W,[(0,.050*y,0),(0,.066*y,-.006),(0,.062*y,-.035),(0,.030*y,-.066),(0,0,-.074)],[.006,.006,.0055,.005,.005],IRON,5)
    link(W,(0,0,-.088),.011,.0042,IRON,True); link(W,(0,0,-.108),.011,.0042,IRON,False); ringbar('Top ring',W,(0,0,-.131),.013,.013,.0045,IRON,8,4)
    La('Roof',W,(0,0,-.128),(0,0,-.196),[(0,.010),(.12,.018),(.35,.034),(.75,.073),(.88,.086),(1,.084)],IRON,8); La('Roof trim',W,(0,0,-.192),(0,0,-.206),[(0,.078),(.5,.081),(1,.074)],BRASS,8)
    La('Floor',W,(0,0,-.325),(0,0,-.362),[(0,.070),(.2,.080),(.55,.080),(.8,.060),(1,.036)],IRON,8); nail('Foot spike',W,(0,0,-.355),(0,0,-.392),.016)
    for i in range(6): w=(i+.5)/6*math.tau; c,s=math.cos(w),math.sin(w); sweep('Bar',W,[(c*.067,s*.067,-.200),(c*.077,s*.077,-.262),(c*.067,s*.067,-.330)],[.0062,.007,.0062],IRON,4)
    ringbar('Middle hoop',W,(0,0,-.262),.077,.077,.0048,IRON,12,4)
    for i in range(4): w=i/4*math.tau; c,s=math.cos(w),math.sin(w); nail('Roof nail',W,(c*.078,s*.078,-.190),(c*.112,s*.112,-.168),.0085)
    La('Candle',W,(0,0,-.328),(0,0,-.283),[(0,.030),(.7,.028),(1,.021)],BONE,8)
    La('Flame',W,(0,0,-.286),(0,0,-.205),[(0,.012),(.22,.028),(.45,.026),(.75,.012),(1,.001)],FLAME,8)
inlan(lantern); LANT=lm@Vector((0,0,-.255))

model('gear_head')
arch('Iron cowl','Head',[(-.138,.080,.190,-.072,.034),(-.095,.102,.222,-.088,.012),(-.03,.114,.236,-.092,0),(.04,.115,.234,-.094,0),(.10,.095,.212,-.094,0),(.138,.060,.170,-.07,0),(.150,.020,.120,.02,0)],IRON,14,.010,.80,152)
CR=[(0,-.184,.196),(0,-.125,.236),(0,-.04,.256),(0,.045,.252),(0,.112,.222),(0,.156,.165),(0,.166,.09)]
sweep('Crest','Head',CR,[.009,.013,.015,.015,.014,.012,.007],STEEL,4,flat=1.7)
sweep('Brow band','Head',[(math.sin(R(a))*.083*(1-.16*max(0,math.cos(R(a)))**3),-.142-.034*max(0,math.cos(R(a))),.0721+(math.copysign(abs(math.cos(R(a)))**.8,math.cos(R(a)))*(.1179 if math.cos(R(a))>0 else .1441))) for a in range(-145,146,17)],.0115,STEEL,4,up=(0,-1,0),flat=1.5)
sweep('Nose guard','Head',[(0,-.180,.180),(0,-.176,.130),(0,-.160,.078),(0,-.152,.046)],[.013,.010,.011,.006],STEEL,4,flat=.7,up=(0,-1,0))
for x in(1,-1):
    for i,(y,z,w,l) in enumerate(((-.085,.175,.080,.050),(-.015,.196,.083,.070),(.060,.188,.080,.058))): d=Vector((x*.85,.12+.22*i,.60)).normalized(); p=Vector((w*x,y,z)); nail('Cowl nail','Head',p-d*.012,p+d*l,.0125); stud('Nail head','Head',p,d,.019,.010)
    sweep('Temple strap','Head',[(.100*x,-.105,.07),(.118*x,-.03,.085),(.116*x,.045,.08),(.085*x,.112,.07),(.0,.152,.066)],.010,BRASS,4,flat=1.5,up=(0,0,1))
    stud('Cheek rivet','Head',(.084*x,-.120,.0),(x,-.3,0),.011,.010)
for i,(z,rx,ry,cy) in enumerate(((.085,.093,.100,.004),(.045,.108,.112,.008),(.005,.128,.124,.010))): shell('Neck lame','Neck' if i<2 else 'Chest',[(0,cy,z+(0 if i<2 else .365),rx*.93,ry*.93),(0,cy,z-.028+(0 if i<2 else .365),rx,ry),(0,cy,z-.046+(0 if i<2 else .365),rx*1.02,ry*1.02),(0,cy,z-.046+(0 if i<2 else .365),rx*.9,ry*.9)],IRON,14,cap=False)
shell('Mail skirt','Chest',[(0,0,.350,.130,.118),(0,.004,.300,.178,.138),(0,.004,.245,.200,.152)],CLOTH,14,.04,9,0,.010,tear=.04,seed=3)

model('gear_chest'); body(ROBE,4); skirt(ROBE,.66,.72,.66,31,.24,(9,4,8,5,8,5)); sleeves(ROBE,23,.28,-.215,.080,.125,(9,3))
# shroud: grave cloth over the shoulders, hanging from iron hoops
shell('Shroud','Chest',[(0,-.004,.365,.150,.135),(0,0,.335,.178,.150),(0,.004,.295,.218,.170),(0,.004,.235,.236,.184),(0,.004,.170,.232,.186)],CLOTH,20,.055,7,.4,0,cap=False,tear=.075,seed=8)
ringbar('Hoop','Chest',(0,-.004,.368),.156,.140,.0125,IRON,16,4,flat=1.4); ringbar('Hoop','Chest',(0,.002,.318),.208,.168,.0125,IRON,16,4,flat=1.4)
for a in(28,82,150,210,278,332):
    w=R(a); c,s=math.sin(w),-math.cos(w); sweep('Hoop strap','Chest',[(c*.158,s*.142,.378),(c*.190,s*.160,.350),(c*.214,s*.176,.312),(c*.232,s*.186,.270)],[.012,.013,.013,.008],LEATHER,4,flat=.45,up=(c,s,.5)); stud('Stud','Chest',(c*.222,s*.180,.322),(c,s,.6),.014,.012)
def coffin(name,parent,y,z,w,h,d,m,tilt,sgn): # coffin-lid plate: the mark of the set
    out=[(-.28,-.5),(.28,-.5),(.5,.22),(.30,.5),(-.30,.5),(-.5,.22)]; vs=[(a*w,0,b*h) for a,b in out]+[(a*w*.80,sgn*d,b*h*.86) for a,b in out]+[(0,sgn*d*1.5,-.40*h),(0,sgn*d*1.5,.40*h)]
    fs=[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)]+[(6,7,12),(7,8,13,12),(8,9,13),(9,10,13),(10,11,13),(11,6,12,13)]+[(5,4,3,2,1,0)]
    if sgn>0: fs=[f[::-1] for f in fs]
    c,s=math.cos(R(tilt)),math.sin(R(tilt)); vs=[(x,y+a*c-b*s,z+a*s+b*c) for x,a,b in vs]; return mesh(name,parent,vs,fs,m,bevel=.004)
coffin('Chest plate','Chest',-.132,.115,.185,.250,.026,IRON,4,-1); coffin('Back plate','Cape top',.078,-.150,.200,.30,.026,IRON,4,1)
for pa,y,z,h,tl in(('Chest',-.172,.13,.15,4),('Cape top',.117,-.135,.19,4)):
    Bx('Grave mark',pa,(0,y,z),(.016,.012,h),BRASS,(tl,0,0),bevel=0); Bx('Grave mark',pa,(0,y,z+h*.2),(.075,.014,.016),BRASS,(tl,0,0),bevel=0)
for i,(z,rx,ry) in enumerate(((.145,.169,.140),(.060,.163,.135))): ringbar('Rib hoop','Spine',(0,-.005,z),rx,ry,.0125,IRON,14,3,flat=1.7)
for x in(1,-1): sweep('Side strap','Spine',[(.165*x,-.01,.28),(.176*x,-.005,.17),(.170*x,-.005,.04),(.160*x,-.005,-.02)],[.014,.014,.014,.012],LEATHER,4,flat=.5,up=(x,0,0))
for s,x in(('L',1),('R',-1)):
    S='Shoulder.'+s
    for i,(dx,z,rx,ry,h) in enumerate(((.012,.030,.098,.104,.070),(.028,-.030,.092,.098,.052),(.034,-.082,.083,.088,.045))):
        vs=[];fs=[]; nn=8; jj=3 if i==0 else 2
        for j in range(jj+1):
            f=R(84)*(j/jj if i==0 else (.45,.75,1)[j])
            for k in range(nn+1): w=R(-118+236*k/nn); rr_=math.sin(f)*(1+.0*j); vs.append((x*(dx+math.cos(w)*rx*rr_),math.sin(w)*ry*rr_,z+math.cos(f)*h+(-.012 if j==jj else 0)))
        for j in range(jj):
            for k in range(nn): q=j*(nn+1)+k; fs.append((q,q+nn+1,q+nn+2,q+1) if x>0 else (q,q+1,q+nn+2,q+nn+1))
        mesh('Shoulder plate',S,vs,fs,IRON if i else STEEL,1,0)
    for k,(ay,l) in enumerate(((-38,.075),(0,.105),(38,.085))): d=Vector((x*math.cos(R(ay))*.72,math.sin(R(ay))*.72,.70)).normalized(); p=Vector((x*.012,0,.030))+Vector((d.x*.096,d.y*.100,d.z*.070)); nail('Shoulder nail',S,p-d*.012,p+d*l,.0145); stud('Nail head',S,p,d,.021,.012)
    ringbar('Sleeve ring','Elbow.'+s,(0,.012,-.075),.069,.083,.0095,IRON,10,3)
    0 and sweep('Sleeve cloth','Shoulder.'+s,[(x*.074,.0,-.10),(x*.080,.01,-.19),(x*.072,.018,-.29)],[.034,.036,.014],CLOTH,5,flat=.35,up=(x,0,0))
    drapeO=J['Skirt.'+s].location; g_=lambda a,r,z:Vector((math.sin(R(a))*r*x,.01-math.cos(R(a))*r*.90,z))-drapeO
    for a,ln in((62,2),): # rings sewn on the skirt, with a short chain
        for k in range(ln): link('Skirt.'+s,tuple(g_(a,.188+.012*k,-.075-.036*k)),.014,.005,IRON,k%2==0)
drape(4,'cape','Cape top',(0,.125,.3),112,248,(0,-.005,.32,.205,.170),(0,.125,-.44,.30,.175),CLOTH,11,6,.34,44,.018,4.2,.13)
for a in(-30,-10,10,30): ringbar('Cape ring','Cape top',(math.sin(R(a))*.215,.056+(math.cos(R(a))-.87)*.16,.008),.020,.013,.006,IRON,6,3)

model('gear_gloves')
for s,x in(('L',1),('R',-1)):
    hand(s,LEATHER,.0045,nm='Glove'); n,C=grip(s); P=lambda a,b,c:C+G_*a+n*b+E_*c
    shell('Cuff','Elbow.'+s,[(0,.002,-.105,.052,.056),(0,.002,-.118,.054,.058),(0,.001,-.19,.040,.044),(0,0,-.255,.031,.035),(0,0,-.292,.029,.034)],LEATHER,12); 
    for z,r in((-.125,.0545),(-.275,.0325)): ringbar('Cuff band','Elbow.'+s,(0,.001,z),r,r+.004,.0085,IRON,10,3,flat=1.5)
    sweep('Arm bar','Elbow.'+s,[(-.052*n.x,0,-.125),(-.042*n.x,0,-.19),(-.034*n.x,0,-.27)],[.012,.013,.010],IRON,4,flat=.5,up=(n.x,0,0))
    Bx('Hand plate','Wrist.'+s,(-.026*n.x,.004,-.055),(.012,.062,.052),IRON,bevel=.005)
    sweep('Knuckle bar','Wrist.'+s,[P(.040,-.040,.006),P(0,-.045,.010),P(-.040,-.040,.006)],[.010,.0125,.010],STEEL,5)
    for i in range(4): a=(1.5-i)*.0195; nail('Knuckle','Wrist.'+s,P(a,-.040,.010),P(a,-.064,.026),.0095,STEEL,4)
model('gear_boots')
for s,x in(('L',1),('R',-1)):
    K='Knee.'+s; A='Ankle.'+s
    shell('Boot leg',K,[(0,.004,-.040,.060,.066),(0,.004,-.055,.062,.068),(0,.010,-.14,.055,.064),(0,.008,-.22,.048,.057),(0,.003,-.31,.041,.048),(0,0,-.375,.042,.050),(0,.004,-.44,.038,.046)],LEATHER,12)
    vs=[];fs=[]; F=[(.062,.030,-.035,-.0925),(.045,.041,.0,-.0925),(.0,.044,.012,-.0925),(-.045,.043,-.014,-.0925),(-.095,.051,-.038,-.0925),(-.140,.048,-.046,-.0925),(-.172,.030,-.058,-.0905)]
    for y,w,zt,zb in F:
        for i in range(10): a=(i+.5)/10*math.tau; c=math.cos(a); vs.append((math.sin(a)*w*(1 if c>-.5 else 1.12),y,zb if c<-.5 else zb+(zt-zb)*(.32+.68*max(0,c)) if c>0 else zb+(zt-zb)*.32))
    for k in range(6):
        for i in range(10): j=(i+1)%10; fs.append((k*10+i,k*10+j,(k+1)*10+j,(k+1)*10+i))
    fs+=[tuple(range(10))[::-1],tuple(60+i for i in range(10))]; mesh('Boot foot',A,vs,fs,LEATHER)
    Bl('Toe iron',A,(0,-.135,-.074),(.054,.048,.036),IRON,k=.08); Bx('Boot heel',A,(0,.040,-.079),(.076,.052,.027),IRON,bevel=.005)
    vs=[];fs=[]
    for j,(z,w,y) in enumerate(((-.005,.030,-.074),(-.050,.052,-.070),(-.15,.047,-.062),(-.26,.039,-.054),(-.345,.034,-.050))): # shin plate
        for i in range(5): a=R(-62+31*i); vs.append((math.sin(a)*w*1.13,y+.004-math.cos(a)*.016*(1 if i!=2 else 1.5)+.036*(1-math.cos(a)),z))
    for j in range(4):
        for i in range(4): q=j*5+i; fs.append((q,q+5,q+6,q+1))
    mesh('Shin plate',K,vs,fs,IRON,1,.008)
    for z,rx,ry,cy in((-.09,.061,.069,.007),(-.20,.051,.060,.008),(-.31,.043,.050,.003)): ringbar('Boot strap',K,(0,cy,z),rx,ry,.0095,LEATHER,10,3,flat=1.7); stud('Boot buckle',K,(x*(rx+.004),cy,z),(x,0,0),.017,.009,seg=4)
model('gear_belt')
shell('Coffin strap','Hips',[(0,.01,.085,.158,.133),(0,.01,.080,.166,.141),(0,.01,.010,.171,.146),(0,.01,.002,.163,.138)],LEATHER,24)
for z in(.079,.011): ringbar('Strap edge','Hips',(0,.01,z),.168,.143,.0075,BRASS,18,3)
coffin('Buckle','Hips',-.137,.045,.090,.125,.016,IRON,0,-1); coffin('Buckle heart','Hips',-.156,.045,.052,.080,.008,BRASS,0,-1)
sweep('Low strap','Hips',[(math.cos(a)*.180,.01+math.sin(a)*.155,.0-.045*math.cos(a)) for a in(i/20*math.tau for i in range(16))],.017,LEATHER,4,cyc=True,flat=1.5)
sweep('Strap end','Cloth front',[(-.065,-.070,.03),(-.072,-.092,-.06),(-.075,-.110,-.16),(-.072,-.130,-.26)],[.020,.022,.022,.016],LEATHER,4,flat=.35,up=(0,-1,0)); Bx('Strap iron','Cloth front',(-.072,-.130,-.262),(.040,.016,.040),IRON,(12,0,0),.004)
for a in(48,-48,90,-90): w=R(a); stud('Belt stud','Hips',(math.sin(w)*.172,.01-math.cos(w)*.147,.045),(math.sin(w),-math.cos(w),0),.020,.013,IRON)
Bx('Pouch','Skirt.L',(.045,-.092,-.045),(.095,.055,.095),LEATHER,(0,0,62),.014); Bx('Pouch flap','Skirt.L',(.048,-.094,-.012),(.102,.060,.044),LEATHER,(0,0,62),.012); stud('Pouch button','Skirt.L',(.072,-.107,-.030),(.88,-.47,0),.012,.010)
ringbar('Key ring','Skirt.R',(-.062,.0,-.030),.004,.030,.006,IRON,6,3,tilt=0)
sweep('Key ring','Skirt.R',[(-.066,math.cos(i/8*math.tau)*.034,-.060+math.sin(i/8*math.tau)*.034) for i in range(8)],.006,IRON,3,cyc=True,up=(1,0,0))
for i,(y,l,m) in enumerate(((-.030,.115,IRON),(.0,.140,BRASS),(.030,.105,IRON))): # keys
    z=-.095+abs(y)*.5; X=-.076-.010*i; sweep('Key',  'Skirt.R',[(X,y,z),(X-.020,y*1.5,z-l)],.0062,m,5); sweep('Key bow','Skirt.R',[(X+.002,y+math.cos(k/6*math.tau)*.015,z+.006+math.sin(k/6*math.tau)*.015) for k in range(6)],.0055,m,3,cyc=True,up=(1,0,0)); Bx('Key bit','Skirt.R',(X-.017,y*1.5+.013,z-l+.017),(.007,.024,.026),m,bevel=0)

# small things that the cut down version does without
for n,L in SETS.items():
    for o in L:
        b=o.name.split('.0')[0]
        if b in('Stud','Nail head','Cape ring','Sleeve ring','Cheek rivet','Boot buckle','Key bit','Wisp','Charm tooth','Charm cord','Ankle bone','Wrap end','Neck sinew','Pouch button','Hoop strap','Roof trim','Claw knuckle','Side strap','Moustache' if 0 else 'Belt stud') or (b=='Link' and n=='gear_chest'): o['lod']=1
# ================================================================ one pose = one row of numbers, clips = splines through poses
IDLE=dict(hip=(0,0,.885),hr=(3,0,-5),sp=(7,0,2),ch=(9,0,-2),ne=(-2,0,2),he=(-5,0,3),
 R=(-.290,-.270,1.000),Rp=(-.22,.80,-.55),rod=(-.14,-.70,.66),palm=(1,-.1,.1),
 L=(.345,-.300,1.065),Lp=(.28,.80,-.50),lan=(0,0,-1),lg=(-.25,-1,0),
 fL=(.105,-.070,0,0,12),fR=(.115,.085,0,0,-22),cape=(0,0,0),add=(0,0,0,0),amp=(.16,),lim=(0,))
KEYS=list(IDLE); SIZE=[len(IDLE[k]) for k in KEYS]
def row(d): return np.array([x for k in KEYS for x in d[k]],float)
def unrow(v):
    d={};i=0
    for k,n in zip(KEYS,SIZE): d[k]=tuple(v[i:i+n]); i+=n
    return d
def P_(b=IDLE,**k): d=dict(b); d.update(k); return d
def spline(ts,rows,t):
    """passes through every key, never overshoots, speed has no jumps, stands still at both ends"""
    T=np.array(ts,float);Y=np.array(rows,float); t=min(max(t,T[0]),T[-1]); h=np.diff(T)[:,None]; d=np.diff(Y,axis=0)/h; m=np.zeros_like(Y)
    for i in range(1,len(T)-1):
        a,b=d[i-1],d[i]; w1=2*h[i]+h[i-1]; w2=h[i]+2*h[i-1]
        with np.errstate(all='ignore'): m[i]=np.where(a*b>0,(w1+w2)/(w1/np.where(a==0,1,a)+w2/np.where(b==0,1,b)),0)
    i=min(int(np.searchsorted(T,t,side='right'))-1,len(T)-2); H=h[i,0]; u=(t-T[i])/H
    return (2*u**3-3*u*u+1)*Y[i]+(u**3-2*u*u+u)*H*m[i]+(3*u*u-2*u**3)*Y[i+1]+(u**3-u*u)*H*m[i+1]
def smax(xs,k=22.): m=max(xs); return m+math.log(sum(math.exp((x-m)*k) for x in xs))/k
REACH=[0]
def soft(x,k=18.): return math.log1p(math.exp(max(-40,min(40,x*k))))/k if x*k<40 else x   # max(0,x) without a corner
def arm(s,target,pole,l1=.31,l2=.29):
    """reach() of the kit for an arm, with a real hinge: the forearm never spins around, whatever way it points"""
    p=J['Shoulder.'+s].matrix_world.translation.copy(); d=target-p; L=min(d.length,(l1+l2)*.998); u=d.normalized(); k=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(0,l1*l1-k*k)); q=(pole-u*pole.dot(u)).normalized(); ax=u.cross(q)
    for n,v in(('Shoulder.',u*k+q*h),('Elbow.',u*(L-k)-q*h)): v.normalize(); aim_joint(n+s,v,-ax.cross(v))
def stand(q,x,y,lift,pitch,yaw,lean):
    """leg() of the kit, but the knee bends down instead of forward when he lies on his belly"""
    k=1 if q=='L' else -1; a=R(yaw); f=Vector((math.sin(a),-math.cos(a),0)); g=f*math.cos(lean)-Vector((0,0,1))*math.sin(lean); reach('Hip.'+q,'Knee.'+q,Vector((x*k,y,.093+lift)),.43,.41,g+Vector((.12*k,0,0)),g)
    b=R(pitch); aim_joint('Ankle.'+q,Vector((0,0,-1))*math.cos(b)-f*math.sin(b),f*math.cos(b)-Vector((0,0,1))*math.sin(b))
def pose(d,w=0.,reset=True):
    """put the whole skeleton in pose d; w = moment of the cloth waves (radians)"""
    if reset: base()
    J['Root'].rotation_euler=(0,0,0); J['Hips'].location=d['hip']; rot('Hips',*d['hr']); rot('Spine',*d['sp']); rot('Chest',*d['ch']); rot('Neck',*d['ne']); rot('Head',*d['he']); upd()
    for s in'LR':
        x,y,l,p,yaw=d['f'+s]; stand(s,x,y,l,p,yaw,R(d['hr'][0]))
        T=Vector(d[s]); pole=Vector(d[s+'p']); REACH[0]=max(REACH[0],(T-J['Shoulder.'+s].matrix_world.translation).length); arm(s,T,pole)
    orient('Wrist.R',G_,(1,0,0),d['rod'],d['palm']); orient('Wrist.L',E_,G_,d['lan'],d['lg'])
    skirts(d); wave(w,d['amp'][0])
DROOP=[0]*8 # a lifted panel bends over and lets its hem hang
def wave(w,amp):
    for o,q in SLOT.items(): k=o.data.shape_keys.key_blocks; a=amp*(.45 if q in(5,6) else 1); g=DROOP[q]; k['Wave a'].value=a*math.cos(w-q*.8)+g*.83; k['Wave b'].value=a*math.sin(w-q*.8)-g*.56
def skirts(d):
    """the hanging cloth gives way to the legs: every panel turns just far enough to stay outside knee, shin and foot"""
    M=J['Hips'].matrix_world.inverted(); lean=R(d['hr'][0]); hang=lean*.8
    def pts(s):
        h,k,a=[(M@J[n+'.'+s].matrix_world.translation) for n in('Hip','Knee','Ankle')]; f=(M.to_3x3()@J['Ankle.'+s].matrix_world.to_3x3()@Vector((0,-1,0))); hl=a-f*.06+(M.to_3x3()@J['Ankle.'+s].matrix_world.to_3x3()@Vector((0,0,-.05)))
        return h,k,a,[(h.lerp(k,.6),.082),(k,.080),(k.lerp(a,.35),.080),(k.lerp(a,.7),.068),(a,.072),(hl,.065),(a+f*.12,.05)]
    def need(joint_,sgn,slope,length):
        o=J[joint_].location; out=[]
        for s in'LR':
            for p,r in pts(s)[3]:
                q=p-o; f=q.y*sgn; dn=-q.z; D=math.hypot(f,dn); w=1-ease((D-length+.08)/.24)
                out.append((math.atan2(f,dn)+math.asin(min(.9,r/max(D,r*1.2)))-slope)*w-(1-w)*.6)
        return out
    a=d['add']; lim=d['lim'][0]                                     # lim: lying down, cloth is pressed flat
    f=smax(need('Cloth front',-1,R(13),.64)+[hang-R(a[0])]); b=smax(need('Cloth back',1,R(12),.70)+[-hang+R(a[1])])
    hz=J['Hips'].matrix_world.translation.z-.03; low=lambda Lp:math.acos(max(.12,min(1,hz/Lp)))                 # near the floor the hem slides outwards
    f=smax([f,low(.63)-R(13)+lean],14); b=smax([b,low(.71)-R(12)-lean],14)
    f=mix(f,-R(a[0]),lim); b=mix(b,R(a[1]),lim)
    J['Cloth front'].rotation_euler=(-f,0,0); J['Cloth back'].rotation_euler=(b,0,0)
    for s,x,e in(('L',1,a[2]),('R',-1,a[3])):
        h,k,an,_=pts(s); th=math.atan2(-(k-h).y,-(k-h).z); out=math.atan2((k-h).x*x,.2+soft(-(k-h).z-.2)); out=smax([soft(out,30)*.9,(low(.66)-R(8))*(1-lim)],20); J['Skirt.'+s].rotation_euler=(-(.62*th+.10*f-.10*b)+R(e),-x*out,0)
    li=1-lim; DROOP[0]=1.5*li*math.sin(min(1.5,soft(f-hang))); DROOP[1]=.85*li*math.sin(min(1.5,soft(b+hang)))
    upd(); CT=J['Cape top'].matrix_world; c=J['Chest'].matrix_world.inverted(); q=[]
    for r,u in((.20,.0),(.45,.0),(.72,.0)): p=c@(J['Cloth back'].matrix_world@Vector((0,.034+.215*r+.02,.015-.66*r)))-J['Cape top'].location; D=math.hypot(p.y,p.z); w=1-ease((D-.66)/.14); q.append((math.atan2(p.y,-p.z)+.10/max(D,.2)-R(7))*w-(1-w)*.6)
    for jn,v in(('Spine',(0,.140,.165)),('Spine',(0,.135,.035)),('Hips',(0,.165,.045))): p=c@(J[jn].matrix_world@Vector(v))-J['Cape top'].location; D=math.hypot(p.y-.04,p.z); q.append(math.atan2(p.y-.04,-p.z)+.072/D-R(10))
    cl=R(sum(d[k][0] for k in('hr','sp','ch'))); cp=smax(q+[R(d['cape'][0])-cl*.75]); cp=mix(cp,R(d['cape'][0]),lim); J['Cape top'].rotation_euler=(cp,R(d['cape'][1]),R(d['cape'][2])); DROOP[4]=.9*li*math.sin(min(1.5,soft(cp+cl))); upd()

# ---------------------------------------------------------------- idle
def idle_d(t):
    w=t*math.tau; s,c=math.sin(w),math.cos(w); b=.5-.5*c; l=math.sin(w-.7); I=IDLE # b: breath in
    return P_(hip=(.008*s,0,.885+.006*b),hr=(3,.5*s,-5),sp=(7-1.2*b,0,2),ch=(9-3.0*b,0,-2+.6*s),ne=(-2+1.0*b,0,2),he=(-5+1.8*math.sin(w-.9),0,3+1.5*l),
        R=(I['R'][0]-.004*b,I['R'][1]-.003*b,I['R'][2]+.014*b),rod=(-.14+.02*l,-.70,.66+.035*l),L=(I['L'][0]+.004*b,I['L'][1],I['L'][2]+.015*b),lan=(.030*l,.035*math.sin(w-1.2),-1),cape=(1.5*l,0,1.2*s),add=(1+1*l,1-1*l,1*s,1*s))
def idle(t): pose(idle_d(t),t*math.tau)
D0=row(idle_d(0)); I0=unrow(D0)
def clip(keys,waves=1.):
    ts=[k[0] for k in keys]; rows=[row(k[1]) for k in keys]
    def f(t): pose(unrow(spline(ts,rows,t)),t*math.tau*waves)
    return f
# ---------------------------------------------------------------- run
GC=.38; S2_=.74; RUN=S2_/GC; BF,BH=.135,.0925  # share of the cycle that a foot stands, ground it covers then, ground per cycle, ball of the foot from the ankle
def stance(p):
    u=p/GC; x=max(0,(u-.42)/.58); b=38*x*x; r=math.radians(b); y=-.455+S2_*u; return np.array([y+BF*math.cos(r)-BH*math.sin(r),BF*math.sin(r)+BH*math.cos(r),b])
def footrun(p):
    p%=1
    if p<=GC: return stance(p)
    e=1e-4; K=[(GC,stance(GC),(stance(GC)-stance(GC-e))/e),(.56,np.array([.40,.40,82.])),(.71,np.array([.03,.38,46.])),(.87,np.array([-.425,.155,-2.])),(1.,stance(0),(stance(e)-stance(0))/e)]
    i=max(j for j in range(4) if p>=K[j][0]-1e-12); tan=lambda j:K[j][2] if len(K[j])>2 else (K[j+1][1]-K[j-1][1])/(K[j+1][0]-K[j-1][0])
    H=K[i+1][0]-K[i][0]; u=(p-K[i][0])/H; return (2*u**3-3*u*u+1)*K[i][1]+(u**3-2*u*u+u)*H*tan(i)+(3*u*u-2*u**3)*K[i+1][1]+(u**3-u*u)*H*tan(i+1)
def run_d(t):
    w=t*math.tau; c=math.cos(w); s=math.sin(w); b=math.cos(2*(w-math.tau*(GC+.5)/2)); b2=math.cos(2*(w-math.tau*(GC+.5)/2)-.9); fl=footrun(t); fr=footrun(t+.5); a=math.cos(w-.25)
    y=lambda f:(f[0],f[1]-.093,f[2])
    return P_(hip=(.016*math.sin(w+.2),-.02,.845+.024*b),hr=(9,3.0*math.sin(w+.3),-9*c),sp=(9+1.5*b2,-1.5*s,7*c),ch=(7+2.0*b2,-2.0*s,10*a),ne=(-6,0,-4*a),he=(-12-2.0*b2,0,-3.5*c),
        R=(-.315-.012*a,-.315-.115*a,1.035+.055*a+.018*b2),Rp=(-.28,.80,-.45),rod=(-.16,-.80,.55+.14*math.cos(w-.8)),palm=(1,-.1,.1),
        L=(.370-.01*a,-.360+.060*a,1.085+.022*b2-.012*a),Lp=(.32,.80,-.45),lan=(.07*math.sin(w-.6),.20-.10*math.cos(w-1.1)-.04*math.cos(2*w-1),-1),lg=(-.25,-1,-.1),
        fL=(.075,*y(fl),3),fR=(.075,*y(fr),-3),cape=(40+5*math.cos(2*w+1.2),3*s,5*math.sin(w-.6)),add=(-2,27+4*math.cos(2*w),7,7),amp=(.42,))
RC=['Cloth front','Cloth back','Skirt.L','Skirt.R','Cape top']; FT=[]
def run(t):
    if not FT: fit()
    pose(run_d(t),2*t*math.tau)
    q=np.real(FT[0][0]+2*sum(FT[0][h]*np.exp(2j*math.pi*h*t) for h in range(1,6)))
    for i,n in enumerate(RC): J[n].rotation_euler=q[i*3:i*3+3]
    DROOP[:]=q[15:]; wave(2*t*math.tau,run_d(t)['amp'][0]); upd()
def fit():
    rows=[]
    for i in range(64): pose(run_d(i/64)); rows.append([x for n in RC for x in J[n].rotation_euler]+list(DROOP))
    FT.append(np.fft.fft(np.array(rows),axis=0)[:6]/64); pose(run_d(0))
# ---------------------------------------------------------------- cast: straight jab, the hips and legs stay as in idle
CAST=.35; THROW=.45
def U(**k): return P_(I0,**k)
cast=clip([(0,I0),
 (.14,U(sp=(5,0,-5),ch=(4,0,-15),ne=(0,0,8),he=(-2,0,14),R=(-.365,-.06,1.17),Rp=(-.6,.75,-.2),rod=(-.06,-.83,.55),L=(.385,-.30,1.09),lan=(0,-.06,-1),cape=(0,0,-3),amp=(.2,))),
 (CAST,U(sp=(12,0,12),ch=(13,0,24),ne=(-6,0,-14),he=(-9,0,-19),R=(-.135,-.700,1.325),Rp=(-.55,.45,-.65),rod=(.02,-1,.13),palm=(1,-.1,0),L=(.400,-.14,1.04),lan=(0,.12,-1),cape=(7,0,5),amp=(.32,))),
 (.47,U(sp=(11.5,0,11),ch=(12,0,22),ne=(-6,0,-13),he=(-8.5,0,-17),R=(-.145,-.675,1.325),Rp=(-.55,.45,-.65),rod=(.02,-1,.24),palm=(1,-.1,0),L=(.395,-.16,1.045),lan=(0,-.05,-1),cape=(5,0,4),amp=(.28,))),
 (1,I0)])
throw=clip([(0,I0),
 (.25,U(sp=(-3,0,-12),ch=(-7,-5,-26),ne=(4,0,15),he=(3,0,23),R=(-.455,.175,1.600),Rp=(-.85,-.05,-.45),rod=(-.10,.50,.86),palm=(.5,-1,.2),L=(.31,-.42,1.16),Lp=(.8,.5,-.35),lan=(0,-.12,-1),cape=(6,0,-6),amp=(.25,))),
 (.36,U(sp=(3,0,-3),ch=(1,-4,-6),ne=(0,0,4),he=(-1,0,7),R=(-.40,-.12,1.80),Rp=(-.85,-.10,-.30),rod=(-.05,.10,1.),palm=(.9,-.6,.0),L=(.34,-.33,1.12),Lp=(.7,.6,-.35),lan=(0,.04,-1),cape=(6,0,0),amp=(.3,))),
 (THROW,U(sp=(11,0,9),ch=(13,0,16),ne=(-5,0,-9),he=(-9,0,-12),R=(-.25,-.50,1.64),Rp=(-.85,.15,-.35),rod=(.05,-.75,.65),palm=(1,-.2,.0),L=(.39,-.18,1.06),Lp=(.55,.7,-.35),lan=(0,.14,-1),cape=(9,0,5),amp=(.36,))),
 (.62,U(sp=(17,0,14),ch=(19,0,23),ne=(-9,0,-13),he=(-14,0,-17),R=(-.075,-.60,1.10),Rp=(-.75,.5,-.2),rod=(.16,-.95,-.10),palm=(1,.0,.1),L=(.405,-.10,1.03),lan=(0,.05,-1),cape=(10,0,5),amp=(.34,))),
 (1,I0)])
# ---------------------------------------------------------------- dash, hurt, death
DA=P_(hip=(0,-.02,.64),hr=(34,0,-6),sp=(16,0,4),ch=(13,0,8),ne=(-16,0,0),he=(-26,0,-4),R=(-.21,-.93,.93),Rp=(-.8,.3,-.4),rod=(.03,-1,.10),palm=(1,-.1,0),L=(.455,-.005,.845),Lp=(.90,-.20,.50),lan=(.18,.80,-.60),lg=(-.1,-.60,-.80),
 fL=(.09,-.36,.10,-4,2),fR=(.10,.62,.14,66,-4),cape=(62,0,3),add=(-30,62,30,40),amp=(.5,))
DB_=P_(DA,hip=(0,-.02,.655),hr=(36,0,-5),R=(-.21,-.95,.92),lan=(.15,.85,-.54),fL=(.09,-.34,.13,2,2),fR=(.10,.63,.18,70,-4),cape=(68,0,-3),add=(-32,66,34,44))
dash=clip([(0,I0),(.2,DA),(.8,DB_),(1,I0)],2)
hurt=clip([(0,I0),
 (.28,P_(I0,hip=(.015,.045,.855),hr=(-5,0,6),sp=(-8,3,7),ch=(-8,4,11),ne=(6,0,-5),he=(13,-6,-13),R=(-.29,-.27,1.19),Rp=(-.8,.6,-.3),rod=(.22,-.62,.75),L=(.35,-.24,1.16),Lp=(.8,.6,-.3),lan=(.14,-.24,-1),cape=(-3,0,5),add=(5,2,0,0),amp=(.4,))),
 (.55,P_(I0,hip=(.008,.02,.862),hr=(4,0,0),sp=(5,1,3),ch=(7,1,3),ne=(0,0,0),he=(0,-2,-2),R=(-.315,-.245,1.08),rod=(.02,-.76,.60),L=(.365,-.26,1.10),lan=(-.06,.14,-1),cape=(3,0,-1),amp=(.3,))),(1,I0)])
KN=P_(I0,hip=(0,-.06,.515),hr=(6,0,-4),sp=(14,2,0),ch=(16,2,-3),ne=(6,0,0),he=(16,3,-3),R=(-.40,-.20,.60),Rp=(-.6,.75,.1),rod=(-.25,-.95,.12),L=(.42,-.22,.66),Lp=(.6,.75,.1),lan=(.05,.10,-1),
 fL=(.12,.33,.066,70,4),fR=(.12,.35,.066,70,-4),cape=(4,0,0),add=(0,2,0,0),amp=(.3,))
LIE=P_(I0,hip=(0,-.44,.190),hr=(87,0,-3),sp=(1,0,-3),ch=(-3,0,-5),ne=(5,0,8),he=(3,12,26),R=(-.40,-1.17,.100),Rp=(-.9,.35,.35),rod=(-.30,-.95,.0),palm=(.0,.15,-1),L=(.50,-.68,.135),Lp=(.65,-.65,.45),lan=(.55,.84,.0),lg=(.84,-.55,.0),
 fL=(.145,.405,.012,156,10),fR=(.13,.415,.012,156,-14),cape=(-5,0,2),add=(15,-9,9,9),amp=(.10,),lim=(1,))
death=clip([(0,I0),
 (.13,P_(I0,hip=(.01,.03,.83),hr=(-3,0,2),sp=(-5,0,4),ch=(-6,0,6),ne=(5,0,0),he=(12,0,-6),R=(-.36,-.20,1.06),L=(.40,-.24,1.06),lan=(.05,-.15,-1),fL=(.11,-.01,0,0,10),fR=(.115,.10,0,4,-18),amp=(.3,))),
 (.28,P_(I0,hip=(.01,-.07,.66),hr=(6,0,0),sp=(9,0,2),ch=(10,0,2),ne=(2,0,0),he=(6,0,-3),R=(-.385,-.21,.80),L=(.42,-.23,.83),lan=(.02,-.05,-1),fL=(.115,.20,.064,45,7),fR=(.12,.24,.067,47,-10),amp=(.4,))),
 (.42,KN),(.54,P_(KN,hip=(0,-.085,.505),hr=(12,0,-4),sp=(19,2,-1),ch=(21,2,-4),he=(19,3,-3),R=(-.41,-.33,.50),rod=(-.28,-.95,.02),L=(.43,-.30,.585),lan=(.04,.06,-1),add=(0,4,0,0))),
 (.68,P_(KN,hip=(0,-.22,.40),hr=(46,0,-4),sp=(14,0,-2),ch=(10,0,-5),ne=(0,0,4),he=(-2,6,10),R=(-.40,-.86,.250),Rp=(-.85,.5,.35),rod=(-.30,-.95,.02),palm=(.6,.1,-.75),L=(.47,-.56,.43),Lp=(.75,.2,.5),lan=(.25,.45,-.75),lg=(.3,-1,-.5),fL=(.13,.36,.060,104,7),fR=(.125,.38,.060,104,-8),cape=(8,0,2),add=(4,4,0,0),amp=(.5,),lim=(.4,))),
 (.82,P_(LIE,hip=(0,-.425,.205),hr=(83,0,-3),ch=(-5,0,-5),R=(-.40,-1.15,.110),L=(.495,-.665,.150),lan=(.52,.84,-.05),cape=(3,0,2),add=(14,-2,9,9),amp=(.4,))),
 (.90,P_(LIE,hip=(0,-.438,.194),hr=(86,0,-3),cape=(-3,0,2),amp=(.2,))),(1,LIE)],1.5)
CLIPS=[('idle',32,True,idle),('run',32,True,run),('cast',24,False,cast),('throw',30,False,throw),('dash',16,False,dash),('hurt',12,False,hurt),('death',36,False,death)]

# ================================================================ export
def channels(name):
    """the 8 cloth channels are shared: in each file channel k moves the cloth of slot k"""
    by={}
    for o in SETS[name]:
        if o in SLOT: by[(SLOT[o])]=o
    for o,q in SLOT.items(): by.setdefault(q,o)
    CLOTHS[:]=[by[q] for q in sorted(by)]
def put_out(name,clips=None):
    under={'hero_core':['robe_head'],'robe_head':['hero_core','robe_chest'],'gear_head':['hero_core','gear_chest'],'robe_belt':['robe_chest'],'gear_belt':['gear_chest'],'robe_chest':['robe_head'],'gear_chest':['gear_head']}.get(name,[])
    for q,lod,suf in((1.,2,''),(.4,1,'_low')):
        objs=[o for o in SETS[name] if o['lod']!=lod]; channels(name)
        for o in objs:
            if o in SLOT: i=[SLOT[c] for c in CLOTHS].index(SLOT[o]); CLOTHS[i]=o
        also=[o for n in under for o in SETS[n] if o['lod']!=2 and (name!='hero_core' or o.name.startswith('Hood'))]
        idle(0); export(OUT+name+suf+'.json',objs,BONES,clips,q,ao_also=also)
        if name=='hero_core': # the hood may shade the face, not swallow it
            import base64; p=OUT+name+suf+'.json'; j=json.load(open(p)); A=np.frombuffer(base64.b64decode(j['v']),[('a','V7'),('b','V0')] if 0 else [('p','<i2',3),('bone','u1'),('mat','u1'),('n','i1',3),('ao','u1'),('rest','V8')]).copy(); h=A['bone']==list(J).index('Head'); A['ao'][h]=(255*.42+A['ao'][h]*.58).astype('u1'); j['v']=base64.b64encode(A.tobytes()).decode(); json.dump(j,open(p,'w'))
if MODE=='all':
    only=sys.argv[2:]
    for n in SETS:
        if not only or n in only: put_out(n,CLIPS if n=='hero_core' else None)
    pass
    json.dump({'runCycle':round(RUN,4),'rodTip':[round(a,4) for a in RODTIP],'lantern':[round(a,4) for a in LANT],'castHit':CAST,'throwRelease':THROW},open(HERE+'INFO.json','w'))
    # ------------------------------------------------------------ hero.blend: the full set, running
    for n in SETS:
        c=bpy.data.collections.new(n); col.children.link(c)
        for o in list(SETS[n]):
            if o['lod']==2: SETS[n].remove(o); SLOT.pop(o,None); bpy.data.objects.remove(o); continue
            c.objects.link(o); col.objects.unlink(o)
        if n.startswith('robe_'): c.hide_render=True; c.hide_viewport=True
    CLOTHS.clear(); sc.render.fps=50; sc.frame_start=1; sc.frame_end=32
    for i in range(33):
        run(i/32)
        for o in BONES: o.keyframe_insert('rotation_euler',frame=i+1)
        J['Hips'].keyframe_insert('location',frame=i+1)
        for o in SLOT:
            for k in('Wave a','Wave b'): o.data.shape_keys.key_blocks[k].keyframe_insert('value',frame=i+1)
    sc.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=HERE+'hero.blend'); print('saved, longest arm reach',round(REACH[0],3))
