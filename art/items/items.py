"""Inventory item renders. python3 items.py key1 key2 ... (or 'all')  -> <key>.png, 128 px per grid cell"""
import sys
exec(open('/home/claude/v3/kit.py').read())
OUT='/home/claude/v3/art/items/'
SAMPLES=int(os.environ.get('SAMP','40'))
for o in list(bpy.data.objects):
    if o.type in('LIGHT','EMPTY'): bpy.data.objects.remove(o)
J.clear()

# ------------------------------------------------------------ extra materials
def pm(name,base,rough=.5,metal=0,emis=None,es=0,trans=0,alpha=1,coat=0,ss=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*base,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emis: b.inputs['Emission Color'].default_value=(*emis,1); b.inputs['Emission Strength'].default_value=es
    b.inputs['Transmission Weight'].default_value=trans; b.inputs['Alpha'].default_value=alpha; b.inputs['Coat Weight'].default_value=coat; b.inputs['Subsurface Weight'].default_value=ss
    return m
LINEN=mat('LINEN',(.46,.40,.29),(.12,.095,.065),.85,0,9,.6)
SACK=mat('SACK',(.40,.29,.15),(.09,.06,.035),.95,0,30,1.2)
CHAIN=mat('CHAIN',(.36,.35,.34),(.10,.05,.03),.4,.9,55,1.5)
DCLOTH=mat('DCLOTH',(.10,.10,.12),(.025,.022,.03),.8,0,10,.6)
WAX=pm('WAX',(.80,.72,.52),.45,ss=.5)
BLOODB=pm('BLOODB',(.3,.0,.0),.08,0,(.6,.0,.0),.7,coat=1)
PEARL=pm('PEARL',(.012,.011,.016),.08,0,coat=1)
HEXM=mat('HEXM',(.40,.18,.62),(.07,.03,.12),.35,.9,9,.4)
GLASS=pm('GLASS',(.85,.92,1),.03,0,trans=1)
TEARG=pm('TEARG',(.75,.9,1),.02,0,(.4,.7,1),.6,trans=1)
SMOKE=pm('SMOKE',(.55,.45,.3),.2,0,trans=.85)
GCLOTH=pm('GCLOTH',(.12,.3,.3),.6,0,(.2,.9,.75),.35,alpha=.42)
GEMV=pm('GEMV',(.25,.05,.45),.08,0,(.6,.15,1),3)
GEMR=pm('GEMR',(.4,.01,.02),.08,0,(1,.05,.03),2.5)
NAILM=pm('NAILM',(.32,.26,.16),.35)
LACE=pm('LACE',(.012,.01,.012),.55,alpha=.85)
BWAX=pm('BWAX',(.012,.01,.014),.25,coat=.6)
VFLAME=pm('VFLAME',(0,0,0),.5,0,(.55,.12,1),9)
def lacev():
    m=pm('LACEV',(.015,.012,.014),.55,0,(1,.3,.03),0,alpha=.88); t=m.node_tree; n=t.nodes; b=n['Principled BSDF']
    tc=n.new('ShaderNodeTexCoord'); sx=n.new('ShaderNodeSeparateXYZ'); mr=n.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=-.55; mr.inputs['From Max'].default_value=-.8; mr.inputs['To Max'].default_value=5
    t.links.new(tc.outputs['Object'],sx.inputs[0]); t.links.new(sx.outputs['Z'],mr.inputs['Value']); t.links.new(mr.outputs['Result'],b.inputs['Emission Strength']); return m
LACEV=lacev()
DUST=mat('DUST',(.70,.64,.52),(.36,.31,.24),.95,0,40,1.5)
TIN=mat('TIN',(.50,.50,.47),(.13,.12,.11),.35,.95,8,.4)
EMBER=pm('EMBER',(.05,.01,0),.8,0,(1,.25,.03),5)

# ------------------------------------------------------------ helpers
N=[0]
def nm(): N[0]+=1; return 'o%d'%N[0]
def V(*a): return Vector(a)
def cyl(a,b,r,m,seg=20,prof=None,flat=1): return lathe(nm(),'R',a,b,prof or [(0,r),(1,r)],m,seg,flat)
def sph(loc,s,m,rot=(0,0,0)): return ball(nm(),'R',loc,s if hasattr(s,'__len__') else (s,s,s),m,rot)
def bx(loc,s,m,rot=(0,0,0),bev=.015): return box(nm(),'R',loc,s,m,rot,bev)
def tb(pts,r,m,cyc=False,taper=None): return tube(nm(),'R',pts,r,m,cyc,taper)
def tor(loc,Ra,r,m,rot=(0,0,0),seg=28):
    bpy.ops.mesh.primitive_torus_add(major_radius=Ra,minor_radius=r,major_segments=seg,minor_segments=10); o=bpy.context.object; o.location=loc; o.rotation_euler=rot; return put(o,nm(),'R',m)
def cone(loc,r1,r2,d,m,rot=(0,0,0),v=18):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r1,radius2=r2,depth=d); o=bpy.context.object; o.location=loc; o.rotation_euler=rot; return put(o,nm(),'R',m)
def band(loc,rx,ry,h,m,th=.02,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=1,depth=1,end_fill_type='NOTHING'); o=bpy.context.object; o.location=loc; o.scale=(rx,ry,h); o.rotation_euler=rot; put(o,nm(),'R',m)
    s=o.modifiers.new('t','SOLIDIFY'); s.thickness=th; s.offset=0; return o
def poly(pts,step):
    P=[Vector(p) for p in pts]; out=[]; acc=0
    for a,b in zip(P,P[1:]):
        L=(b-a).length; t=acc
        while t<L: out.append((a+(b-a)*(t/L),(b-a).normalized())); t+=step
        acc=t-L
    return out
def chain(pts,s=.05,m=IRON,th=None):
    th=th or s*.3
    for i,(p,d) in enumerate(poly(pts,s*1.55)):
        u=V(0,0,1) if abs(d.z)<.9 else V(1,0,0); n1=d.cross(u).normalized(); n2=d.cross(n1)
        z=n1 if i%2 else n2; M=Matrix((d,z.cross(d),z)).transposed()
        bpy.ops.mesh.primitive_torus_add(major_radius=s*.6,minor_radius=th,major_segments=14,minor_segments=6); o=bpy.context.object
        o.matrix_world=Matrix.Translation(p)@M.to_4x4()@Matrix.Diagonal((1.45,1,1,1)); put(o,nm(),'R',m)
def ellipse(cx,cy,cz,rx,ry,n=24,a0=0,a1=math.tau,wob=0,seed=1):
    r=random.Random(seed); return [(cx+rx*math.cos(a0+(a1-a0)*i/n),cy+ry*math.sin(a0+(a1-a0)*i/n),cz+wob*(r.random()-.5)) for i in range(n+1)]
def plight(loc,c,e,r=.05):
    d=bpy.data.lights.new('PL','POINT'); d.energy=e; d.color=c; d.shadow_soft_size=r; o=bpy.data.objects.new('PL',d); col.objects.link(o); o.location=loc; o.parent=J['R']; return o
def flame(loc,s=1,m=None):
    m=m or FLAME; o=lathe(nm(),'R',loc,V(*loc)+V(0,0,.16*s),[(0,.0),(.12,.035*s),(.35,.045*s),(.7,.025*s),(1,0)],m,12); return o
def candle(base,h,r,m=WAX,lit=True,ghost=False):
    x,y,z=base; cyl((x,y,z),(x,y,z+h),r,m,16,[(0,r*1.05),(.85,r),(.95,r*.92),(1,r*.75)])
    rr=random.Random(int(x*100+z*37))
    for k in range(3):  # drips
        a=rr.random()*6.28; L=h*(.2+rr.random()*.4); px,py=x+math.cos(a)*r*.95,y+math.sin(a)*r*.95
        cyl((px,py,z+h-L),(px,py,z+h*.98),r*.22,m,8,[(0,r*.05),(.15,r*.25),(1,r*.2)])
    cyl((x,y,z+h),(x,y,z+h+.035),.007,HOLE,6)
    if lit: flame((x,y,z+h+.02),r/.06*.55 if r<.06 else .7,GHOST if ghost else FLAME); plight((x,y-.03,z+h+.09),(.4,1,.8) if ghost else (1,.55,.2),6*(r/.05))
def skull(c,s,m=BONE,eyes=EYE,jaw=True):
    c=V(*c); sph(c+V(0,0,.05*s),(s,s*1.05,s*.95),m); sph(c+V(0,-.32*s,-.38*s),(s*.72,s*.62,s*.55),m)
    sph(c+V(-.62*s,-.15*s,-.3*s),(s*.2,s*.45,s*.25),m); sph(c+V(.62*s,-.15*s,-.3*s),(s*.2,s*.45,s*.25),m)
    for x in(-.33,.33):
        sph(c+V(x*s,-.80*s,-.14*s),(s*.22,s*.15,s*.2),HOLE)
        if eyes: sph(c+V(x*s,-.84*s,-.14*s),s*.075,eyes)
    sph(c+V(0,-.93*s,-.42*s),(s*.07,s*.05,s*.12),HOLE)
    for i in range(6): bx(c+V((i-2.5)*.1*s,-.86*s,-.64*s),(s*.085,s*.08,s*.13),m,bev=.004)
    if jaw: sph(c+V(0,-.42*s,-.88*s),(s*.55,s*.5,s*.2),m)
def finger(base,d,segs,m=BONE,r=.03,curl=0):
    p=V(*base); d=V(*d).normalized(); L=[.32,.24,.18]
    for i in range(segs):
        q=p+d*L[i%3]*r/.03*.3; bone(nm(),'R',p,q,r*(1-.12*i),1.5); p=q; d=(d+V(0,-curl,0)).normalized()
    return p
def key(top,s,m):
    t=V(*top); tor(t,.06*s,.016*s,m,(R(90),0,0)); cyl(t-V(0,0,.06*s),t-V(0,0,.42*s),.016*s,m,10)
    bx(t+V(.035*s,0,-.36*s),(.06*s,.02*s,.04*s),m,bev=.003); bx(t+V(.035*s,0,-.405*s),(.05*s,.02*s,.03*s),m,bev=.003)
def coffin(c,s,m,rot=(0,0,0),lid=None,d=.3):
    # hexagonal prism, long axis Z
    pts=[(0,1),(.42,.68),(.3,-1),(-.3,-1),(-.42,.68)]
    me=bpy.data.meshes.new('cf'); vs=[(x*s,y*d*s,z*s) for y in(-1,1) for x,z in pts]
    fs=[(0,1,2,3,4)[::-1],(5,6,7,8,9)]+[(i,(i+1)%5,(i+1)%5+5,i+5) for i in range(5)]
    me.from_pydata(vs,[],fs); o=bpy.data.objects.new('cf',me); col.objects.link(o); o.location=c; o.rotation_euler=rot; put(o,nm(),'R',m,False,.01*s/.3)
    if lid: cyl(V(*c)+V(0,-d*s*1.02,-.1*s),V(*c)+V(0,-d*s*1.02,.55*s),.03*s,lid,6,flat=.4)
    if lid: cyl(V(*c)+V(-.2*s,-d*s*1.02,.3*s),V(*c)+V(.2*s,-d*s*1.02,.3*s),.03*s,lid,6,flat=.4)
    return o


import bmesh
def hull(pts,m,bev=.01,loc=(0,0,0)):
    me=bpy.data.meshes.new('h'); bm=bmesh.new()
    for p in pts: bm.verts.new(p)
    bmesh.ops.convex_hull(bm,input=bm.verts); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('h',me); col.objects.link(o); o.location=loc; put(o,nm(),'R',m,False,bev); return o
def coffin2(c,s,m,d=.3,trim=None,cross=None):
    c=V(*c); O=[(0,1),(.45,.62),(.3,-1),(-.3,-1),(-.45,.62)]
    O=[(-.28,1),(.28,1),(.45,.55),(.3,-1),(-.3,-1),(-.45,.55)]
    hull([c+V(x*s,y*d*s,z*s) for y in(-1,1) for x,z in O],m,.012*s/.3)
    if trim: hull([c+V(x*s*.82,-d*s-.01*s/.3+y*.02*s,z*s*.86) for y in(-1,1) for x,z in O],trim,.005)
    if cross:
        bx(c+V(0,-d*s-.07*s,.1*s),(.12*s,.06*s,1.1*s),cross,bev=.01*s); bx(c+V(0,-d*s-.07*s,.45*s),(.6*s,.06*s,.12*s),cross,bev=.01*s)
def finger2(base,d,inward,r,n=3,L=(.34,.26,.2),curl=.35,m=BONE,nail=None):
    p=V(*base); d=V(*d).normalized(); inward=V(*inward).normalized()
    for i in range(n):
        rr=r*(1-.13*i); q=p+d*L[i]
        cyl(p,q,0,m,14,[(0,rr*1.15),(.2,rr*.85),(.6,rr*.8),(1,rr*1.0)] if i<n-1 else [(0,rr*1.1),(.3,rr*.8),(.8,rr*.7),(1,rr*.35)])
        sph(p,rr*1.3,m)
        p=q; d=(d+inward*curl).normalized()
    if nail: sph(p-d*L[-1]*.3-inward*rr*.55,(rr*.75,rr*.75,rr*.75),nail)
    return p

# ------------------------------------------------------------ shared shapes
def torso(m,prof=None,flat=.55,top=1.0,neck=True):
    cyl((0,0,-1.05),(0,0,top),0,m,28,prof or [(0,.36),(.22,.34),(.42,.32),(.66,.41),(.82,.46),(.92,.42),(.97,.25),(1,.15)],flat)
    for x in(-1,1): sph((.44*x,0,.68),(.2,.19,.17),m)
    if neck: sph((0,0,top-.01),(.13,.07,.03),HOLE)
def sleeves(m,r0=.15,r1=.19,L=.75,ang=24,torn=False):
    for x in(-1,1):
        a=V(.48*x,0,.72); b=a+V(math.sin(R(ang))*x,0,-math.cos(R(ang)))*L
        cyl(a,b,0,m,18,[(0,r0),(.5,(r0+r1)/2),(1,r1)],.85); sph(b,(r1*.9,r1*.75,.02),HOLE)
def glove(o,m,cuff=None,fing=FLAT if False else None,s=1,rot=0,bonef=False,wrap=None,cuffm=None):
    o=V(*o); M=Matrix.Rotation(R(rot),3,'Y'); P=lambda x,y,z:o+M@V(x*s,y*s,z*s)
    sph(P(0,0,0),(.26*s,.12*s,.3*s),m,(0,R(rot),0))
    tips=[]
    for i,x in enumerate((-.17,-.06,.06,.17)):
        L=(.38,.46,.44,.36)[i]; a=P(x,-.01,.22); b=P(x*1.15,-.07,.22+L); c=P(x*1.15,-.13,.22+L*1.12)
        if bonef: finger(a,(b-a),3,BONE,.032*s,.15)
        else: tb([a,b,c],.055*s,m,taper=[1,.95,.75])
        tips.append(c)
    if bonef: finger(P(-.26,-.03,.0),V(-.6,-.3,.8),2,BONE,.034*s,.1)
    else: tb([P(-.24,-.02,-.02),P(-.38,-.08,.18),P(-.40,-.14,.32)],.06*s,m,taper=[1,.9,.7])
    cm=cuffm or m; cyl(P(0,0,-.18),P(0,0,-.62),0,cm,22,[(0,.25*s),(.6,.29*s),(1,.33*s)],.72); sph(P(0,0,-.62),(.3*s,.2*s,.02*s),HOLE)
    return P
def boot(o,m,s=1,h=1.0,sole=LEATHER,cuff=None):
    o=V(*o); P=lambda x,y,z:o+V(x*s,y*s,z*s)
    cyl(P(0,0,.12),P(0,0,h),0,m,22,[(0,.2*s),(.4,.19*s),(.8,.21*s),(1,.24*s)],.9)
    sph(P(-.02,0,.16),(.22*s,.2*s,.2*s),m); sph(P(-.24,0,.11),(.33*s,.19*s,.14*s),m)
    bx(P(-.2,0,-.01),(.78*s,.34*s,.06*s),sole); bx(P(.08,0,-.04),(.2*s,.3*s,.08*s),sole)
    sph(P(0,0,h),(.23*s,.2*s,.02*s),HOLE)
    return P

# ------------------------------------------------------------ items
def wand_bent():
    r=random.Random(3); pts=[V(.05*math.sin(i*1.7)+r.uniform(-.03,.03),0,-1.2+i*.2) for i in range(13)]
    pts[-1]+=V(.12,0,0); pts[-2]+=V(.06,0,0)
    tb(pts,.07,DEADWOOD,taper=[1.3-.06*i for i in range(13)])
    tb([V(.08*math.cos(t*.9),.08*math.sin(t*.9),-.6+t*.07) for t in range(22)],.012,BRASS)
    for z in(-1.0,-.9,-.8,-.7): tor((pts[1+int((z+1.2)/.2)].x,0,z),.052,.014,LEATHER)
    p=pts[-1]; sph(p+V(.02,0,.03),.05,BONE); sph(p+V(.03,-.02,.1),.06,GHOST); plight(p+V(0,-.2,.1),(.3,1,.8),25)
    for k in range(4): bone(nm(),'R',p+V(0,0,-.15),p+V(math.cos(k*1.6)*.12,math.sin(k*1.6)*.06,.08),.012,1.6)
def rod_knuckle():
    z=-1.2
    cyl((0,0,-1.3),(0,0,-1.18),0,BRASS,16,[(0,.03),(.3,.07),(1,.05)])
    while z<.55: bone(nm(),'R',(0,0,z),(0,0,z+.17),.026,1.9); z+=.19
    for i in range(5): cyl((0,0,-1.05+i*.06),(0,0,-1.02+i*.06),.045,LEATHER,12)
    cyl((0,0,.5),(0,0,.62),0,IRON,16,[(0,.05),(1,.09)])
    for k in range(9):
        a=k*2.4; zz=.75+.12*math.sin(k*1.3)
        sph((math.cos(a)*.1,math.sin(a)*.1,zz),(.07,.07,.08),BONE)
    sph((0,-.06,.8),.05,EYE); plight((0,-.25,.85),(1,.2,.05),12)
    tb(ellipse(0,0,.72,.15,.15,20,wob=.04),.008,IRON); tb(ellipse(0,0,.86,.13,.13,20,wob=.05),.008,IRON)
def staff_ossuary():
    r=random.Random(5); pts=[V(r.uniform(-.03,.03),r.uniform(-.02,.02),-2+i*.3) for i in range(12)]
    tb(pts,.085,DEADWOOD,taper=[1.1]+[1]*10+[1.2])
    for z in(-1.1,-1.0,-.9,-.8): tor((0,0,z),.07,.02,LEATHER)
    skull((0,0,1.65),.26)
    for k in range(7):
        a=k*.9-2.7; bone(nm(),'R',(math.sin(a)*.1,math.cos(a)*.08,1.2),(math.sin(a)*.38,-math.cos(a)*.15+.15,1.9+.1*math.cos(k)),.022,1.5)
    tb(ellipse(0,0,1.3,.12,.12,20,wob=.05),.014,STRING)
    for x,L in((-.14,.35),(.16,.45)):
        tb([(x,-.05,1.3),(x*1.1,-.06,1.3-L)],.005,STRING); bone(nm(),'R',(x*1.1,-.06,1.3-L),(x*1.1,-.06,1.3-L-.16),.018,1.6)
    rag(nm(),'R',(0,-.08,1.15),.22,.6,ROBE,seed=4,cols=8,rows=8)
    plight((0,-.6,1.6),(1,.2,.05),40)
def lantern(ghost=False,cracked=True):
    fm=IRON
    cyl((0,0,-.55),(0,0,-.42),0,fm,6,[(0,.36),(.5,.4),(1,.34)]); cyl((0,0,.42),(0,0,.72),0,fm,6,[(0,.38),(.3,.36),(1,.05)])
    for k in range(6):
        a=k*math.tau/6; p=(math.cos(a)*.34,math.sin(a)*.34)
        cyl((p[0],p[1],-.43),(p[0],p[1],.43),.025,fm,8)
    cyl((0,0,-.42),(0,0,.42),.31,SMOKE,6)
    tor((0,0,.86),.14,.022,fm,(R(90),0,0)); cyl((0,0,.7),(0,0,.74),.05,fm,8)
    candle((0,0,-.42),.45,.09,WAX,True,ghost)
    if ghost:
        sph((0,0,.1),.22,GHOST); plight((0,-.1,.1),(.3,1,.75),60); skull((0,-.33,-.62),.14,BONE,GHOST,False)
    else: plight((0,0,.25),(1,.55,.2),70)
    if cracked:
        for k in range(5): bx((-.28+k*.03,-.3,-.1+k*.12),(.18,.01,.01),GLASS,(0,R(40+k*30),0),0)
def lantern_cracked(): lantern(False,True)
def lantern_grave(): lantern(True,False); [tb([(-.42,0,-.3),(-.5,-.05,-.6),(-.45,0,-.85)],.012,STRING)]
def reliquary():
    bx((0,0,-.2),(.9,.5,.6),BRASS,bev=.03); bx((0,0,-.52),(1.0,.58,.08),BRASS)
    cyl((0,0,.1),(0,0,.45),0,BRASS,4,[(0,.5),(1,.02)],.6)
    for x in(-.45,.45):
        cyl((x,-.25,-.55),(x,-.25,.28),.035,BRASS,8); cone((x,-.25,.38),.05,0,.2,BRASS)
    bx((0,-.26,-.2),(.5,.02,.42),GLASS,bev=0); bx((0,-.2,-.2),(.52,.02,.44),HOLE,bev=0)
    finger((-.18,-.15,-.35),(1,0,.3),3,BONE,.035,0); sph((0,-.17,-.12),.07,CRYSTAL); plight((0,-.4,-.15),(.6,.3,1),20)
    for x in(-.25,.25): bx((x,-.27,-.2),(.04,.03,.5),BRASS,bev=.005)
    bx((0,-.27,-.2),(.54,.03,.04),BRASS,bev=.005); cyl((0,0,.45),(0,0,.62),.025,BRASS,6); bx((0,0,.58),(.16,.04,.04),BRASS)
    chain([(-.5,-.1,-.4),(-.62,-.15,-.7),(-.5,-.2,-.95)],.06)
def hood_sack():
    sph((0,0,.1),(.55,.52,.62),SACK); cyl((0,0,-.25),(0,0,-.95),0,SACK,28,[(0,.48),(.5,.6),(1,.78)],.8)
    tb(ellipse(0,0,-.32,.48,.40,28,wob=.06),.04,STRING,True)
    tb([(-.05,-.42,-.32),(-.12,-.5,-.6),(-.08,-.48,-.75)],.03,STRING); tb([(.05,-.42,-.32),(.15,-.48,-.65)],.03,STRING)
    for x in(-.2,.2): sph((x,-.47,.18),(.11,.1,.08),HOLE); tb(ellipse(x,-.49,.18,.13,.1,14),.008,STRING,True)
    for i in range(6): tb([(-.17+i*.07,-.53,-.02),(-.15+i*.07,-.55,-.1)],.008,STRING)
    tb([(-.2,-.55,-.06),(.22,-.55,-.06)],.006,STRING)
    tb([(0,-.2,.68),(.05,-.4,.6),(.02,-.52,.3)],.006,STRING)
def cowl_iron():
    sph((0,.02,.12),(.5,.5,.6),CHAIN); cyl((0,0,-.3),(0,0,-.95),0,CHAIN,28,[(0,.46),(.6,.62),(1,.85)],.75)
    sph((0,-.33,.02),(.3,.2,.36),HOLE)
    tb(ellipse(0,-.33,.02,.31,.21,30,0,math.tau),.035,IRON,True)
    cyl((0,0,.36),(0,0,.5),0,IRON,28,[(0,.505),(1,.47)],1.0)
    for k in range(8): a=-math.pi/2+(k-3.5)*.32; sph((math.cos(a)*.5,math.sin(a)*.5,.43),.025,BRASS)
    tb([(0,-.5,.43),(0,-.48,.05)],.03,IRON,taper=[1,.6])
    tb(ellipse(0,0,-.93,.85,.64,32),.025,RUST,True)
def helm_sexton():
    cyl((0,0,-.05),(0,0,.62),0,IRON,32,[(0,.46),(.4,.45),(.75,.36),(.92,.22),(1,.04)])
    cyl((0,0,-.12),(0,0,-.03),0,RUST,40,[(0,.88),(.5,.9),(1,.5)],.9)
    for k in range(14): a=k*math.tau/14; sph((math.cos(a)*.45,math.sin(a)*.45,.02),.03,BRASS)
    cyl((0,-.05,.0),(0,-.05,.62),.035,RUST,8,flat=1)
    cyl((0,0,.6),(0,0,.66),.08,IRON,12); candle((0,0,.64),.22,.06,WAX,True)
    tb([(.7,-.1,-.08),(.75,-.12,-.25)],.008,IRON); cyl((.75,-.12,-.42),(.75,-.12,-.25),0,BRASS,16,[(0,.1),(.6,.07),(1,.03)])
    sph((.75,-.12,-.44),.025,IRON)
def rags_burial():
    torso(LINEN)
    sleeves(LINEN,.15,.2,.6,28)
    for i in range(9):
        z=-.9+i*.21; tb(ellipse(0,0,z,.43,.27,24,-.3,math.tau-.3,wob=.12,seed=i),.025,LINEN if i%2 else SACK)
    for k,x in enumerate((-.28,-.1,.1,.3)): rag(nm(),'R',(x,-.24,-1.0),.18,.55+k%2*.25,LINEN,seed=k+2,cols=6,rows=8)
    for k,x in enumerate((-.3,0,.3)): rag(nm(),'R',(x,.2,-1.0),.25,.6,SACK,seed=k+9,cols=6,rows=8)
    tb([(.42,-.15,.5),(.5,-.25,.0),(.48,-.3,-.4)],.02,STRING)
    for k in range(3): sph((-.15+k*.15,-.26,.35-k*.15),.035,DIRT)
def shroud_ringed():
    torso(DCLOTH,[(0,.62),(.25,.5),(.45,.38),(.66,.41),(.82,.46),(.92,.42),(.97,.25),(1,.15)])
    sleeves(DCLOTH,.15,.24,.75,26)
    cyl((0,0,.8),(0,0,1.05),0,DCLOTH,24,[(0,.4),(1,.3)],.65)
    for row in range(8):
        z=.6-row*.2; n=7
        for k in range(n):
            a=-math.pi/2+(k-(n-1)/2)*.28; rr=.42+(.0 if z>0 else -(z)*.15)
            if z<-.4: rr=.4+(-z-.4)*.35
            tor((math.cos(a)*rr,math.sin(a)*rr*.6-.02,z),.05,.011,IRON,(R(90),0,a+math.pi/2))
    tb([(-.4,-.3,.2),(.4,-.3,.2)],.02,LEATHER)
    for k,x in enumerate((-.4,-.15,.15,.4)): rag(nm(),'R',(x,-.32,-1.05),.26,.3+.12*(k%2),DCLOTH,seed=k,cols=6,rows=6)
    bx((0,-.33,.2),(.12,.04,.12),BRASS)
def plate_crypt():
    torso(IRON,[(0,.36),(.15,.40),(.38,.33),(.66,.42),(.82,.47),(.92,.42),(.97,.25),(1,.16)],.6)
    sph((0,-.12,.35),(.4,.2,.5),IRON); tb([(0,-.31,-.1),(0,-.33,.35),(0,-.3,.78)],.025,IRON)
    skull((0,-.33,.38),.16,IRON,EYE); tb(ellipse(0,-.34,.38,.24,.06,30),.02,BRASS,True)
    for z in(.95,1.02): cyl((0,0,z-.06),(0,0,z),0,IRON,28,[(0,.3),(1,.26)],.75)
    for x in(-1,1):
        for k in range(4): sph((.52*x+.04*x*k,0,.78-k*.11),(.3-k*.025,.27-k*.025,.14),RUST if k%2 else IRON,(0,R(-18*x),0))
        tb(ellipse(.52*x,0,.86,.29,.26,24,math.pi*.95,math.pi*2.05) if False else [(.25*x,-.25,.9),(.52*x,-.3,.96),(.8*x,-.2,.78)],.02,BRASS)
        for k in range(3): cone((.52*x,-.05,.98),.045,.0,.2,IRON,(0,R(-30*x),0))
        cyl((.66*x,0,.5),(.8*x,0,.0),0,CHAIN,16,[(0,.15),(1,.16)],.85); sph((.8*x,0,.0),(.14,.12,.02),HOLE)
        for k in range(4):
            bx((.22*x+.02*x*k,-.27,-1.02-k*.17),(.36,.06,.2),RUST if k%2 else IRON,(R(-8),R(-6*x),0),.025)
            for rx in(-.12,.12): sph((.22*x+.02*x*k+rx,-.31,-1.02-k*.17),.022,BRASS)
    bx((0,-.31,-.88),(.9,.05,.1),LEATHER,bev=.02); bx((0,-.34,-.88),(.12,.04,.13),BRASS,bev=.01)
    rag(nm(),'R',(0,-.32,-.95),.22,.9,ROBE,seed=3,cols=6,rows=10)
    plight((0,-.7,.4),(1,.2,.05),6)

def wraps_bandage():
    for o,s in(((.38,.35,.08),.95),((0,0,0),1)):
        P=glove(o,LINEN,s=s)
        for i in range(10): tb(ellipse(o[0],o[1],o[2]-.6+i*.07,.3*s,.21*s,16,i,i+6.28,wob=.05,seed=i),.018*s,LINEN if i%2 else SACK)
    tb([(.0,-.2,-.5),(-.1,-.3,-.8),(.0,-.3,-1.0)],.03,LINEN)
def gloves_digger():
    for o,s in(((.38,.35,.08),.95),((0,0,0),1)):
        glove(o,LEATHER,s=s)
        sph((o[0]-.05,o[1]-.12,o[2]-.02),(.12,.03,.1),DIRT); sph((o[0]+.1,o[1]-.12,o[2]+.2),(.08,.02,.06),DIRT)
        tb(ellipse(o[0],o[1],o[2]-.3,.28*s,.2*s,20),.025,BRASS,True)
        bx((o[0]+.07,o[1]-.1*s,o[2]+.05),(.15,.03,.15),SACK,bev=.01)
def gauntlets_bone():
    for o,s in(((.38,.35,.08),.95),((0,0,0),1)):
        glove(o,LEATHER,s=s,bonef=True,cuffm=IRON)
        for k in range(4): sph((o[0]-.17+k*.11,o[1]-.12,o[2]+.2),.05,BONE)
        sph((o[0],o[1]-.11,o[2]),(.2,.04,.18),BONE)
        for k in range(3): bone(nm(),'R',(o[0]-.25,o[1]-.24,o[2]-.25-k*.13),(o[0]+.25,o[1]-.24,o[2]-.25-k*.13),.02,1.4)
def boots_mud():
    for o,s in(((.35,.4,.12),.95),((0,0,0),1)):
        boot(o,LEATHER,s)
        cyl((o[0],o[1],o[2]+.0),(o[0],o[1],o[2]+.35),0,DIRT,22,[(0,.24*s),(1,.215*s)],.95)
        sph((o[0]-.24,o[1],o[2]+.1),(.35*s,.21*s,.13*s),DIRT)
        tb(ellipse(o[0],o[1],o[2]+.92,.22*s,.2*s,20,wob=.05),.02,STRING,True)
def boots_mourner():
    for o,s in(((.35,.4,.12),.95),((0,0,0),1)):
        boot(o,DCLOTH,s,1.15,OBSIDIAN)
        cyl((o[0],o[1],o[2]+.95),(o[0],o[1],o[2]+1.18),0,LEATHER,22,[(0,.25*s),(1,.29*s)],.95)
        for z in(.35,.6): tb(ellipse(o[0],o[1],o[2]+z,.215*s,.2*s,20,-2.2,1.4),.02,LEATHER); bx((o[0]-.02,o[1]-.2*s,o[2]+z),(.08,.03,.07),BRASS)
        rag(nm(),'R',(o[0]+.18,o[1]-.05,o[2]+1.1),.08,.6,ROBE,seed=2,cols=4,rows=6)
def greaves_iron():
    for o,s in(((.35,.4,.12),.95),((0,0,0),1)):
        boot(o,CHAIN,s,1.1)
        cyl((o[0],o[1]-.02,o[2]+.3),(o[0],o[1]-.02,o[2]+1.0),0,IRON,22,[(0,.2*s),(.5,.25*s),(1,.24*s)],.95)
        sph((o[0],o[1]-.1,o[2]+1.0),(.18*s,.12*s,.13*s),IRON)
        for k in range(3): sph((o[0]-.12-k*.12,o[1],o[2]+.18-k*.02),(.2*s,.2*s,.12*s),RUST if k==1 else IRON)
        tb([(o[0],o[1]-.26*s,o[2]+.35),(o[0],o[1]-.26*s,o[2]+.95)],.02,IRON)
def belt_rope():
    tb(ellipse(0,0,0,1,.55,40,wob=.04),.07,STRING,True)
    tb(ellipse(0,0,0,1,.55,40,.1,6.38,wob=.04,seed=3),.05,SACK,True)
    sph((0,-.56,0),.13,STRING); tb([(0,-.56,0),(-.08,-.62,-.3),(-.04,-.6,-.48)],.05,STRING,taper=[1,1,.6]); tb([(0,-.56,0),(.1,-.6,-.25),(.12,-.62,-.4)],.05,STRING,taper=[1,1,.6])
def belt_coffin():
    band((0,0,0),1,.55,.16,LEATHER,.03)
    for a in(-2.1,-1.0,-.5,.5,1.0,2.1,2.6,3.6): sph((math.cos(a)*1.01,math.sin(a)*.56,0),.03,BRASS)
    coffin((0,-.62,0),.3,WOOD,(R(90),0,R(90)),BRASS,.15)
    tb([(.4,-.5,0),(.5,-.6,-.25)],.02,STRING); key((.5,-.6,-.27),.7,BRASS)
def belt_keys():
    chain(ellipse(0,0,0,1,.55,48),.075,IRON)
    for i,a in enumerate((-2.4,-2.0,-1.7,-1.4,-1.15,-.8,-.5)):
        p=V(math.cos(a)*1.0,math.sin(a)*.55,-.03); key(p+V(0,0,-.08),1.1+.25*(i%3),BRASS if i%2 else RUST)
def amulet(cordm=STRING,chainm=None):
    pts=[(math.sin(t)*.5,0,.42+math.cos(t)*.6) for t in [-2.75+i*5.5/40 for i in range(41)]]
    pts=[(0,0,-.14)]+pts+[(0,0,-.14)]
    if chainm: chain(pts,.06,chainm)
    else: tb(pts,.02,cordm)
def amu_tooth():
    amulet(STRING); tor((0,0,-.12),.06,.02,STRING,(R(90),0,0))
    tb([(0,0,-.18),(.04,-.02,-.45),(.0,-.03,-.68),(-.1,-.04,-.82)],.11,BONE,taper=[1,.9,.55,.05])
def amu_saint():
    amulet(None,TIN)
    cyl((0,0,-.85),(0,0,-.2),0,TIN,20,[(0,.2),(.1,.17),(.6,.12),(.85,.1),(1,.06)],.6)
    sph((0,0,-.12),(.09,.08,.1),TIN); tor((0,.03,-.07),.14,.018,BRASS,(R(90),0,0))
    for x in(-1,1): tb([(.09*x,-.03,-.35),(.04*x,-.1,-.45),(0,-.11,-.4)],.03,TIN)
    sph((0,-.12,-.42),.05,CRYSTAL); plight((0,-.3,-.4),(.6,.3,1),3)
def amu_pearl():
    amulet(None,BRASS); sph((0,0,-.5),.27,PEARL)
    for k in range(5): a=k*math.tau/5+.3; tb([(0,.05,-.2),(math.cos(a)*.2,math.sin(a)*.12-.02,-.35),(math.cos(a)*.24,math.sin(a)*.18-.04,-.52)],.02,BRASS,taper=[1,1,.5])
    cyl((0,0,-.22),(0,0,-.1),.06,BRASS,12)
def ring(m,R_=.36,r=.07):
    tor((0,0,0),R_,r,m,(R(90),0,0),40)
def ring_wire():
    for ph in(0,2.1,4.2):
        pts=[((.36+.04*math.cos(t*9+ph))*math.cos(t),.04*math.sin(t*9+ph),(.36+.04*math.cos(t*9+ph))*math.sin(t)) for t in [i*math.tau/120 for i in range(120)]]
        tb(pts,.025,STEEL if ph else RUST,True)
def ring_coffin():
    o=tor((0,0,0),.33,.06,IRON,(R(90),0,0),40); o.scale=(1,1,1.6)
    for x in(-1,1): tb([(x*.3,0,.2),(x*.24,-.12,.42),(x*.18,-.22,.55)],.03,IRON,taper=[1,1,.6])
    coffin2((0,-.2,.62),.34,WOOD,.22,BRASS,pm('BONEB',(.9,.82,.62),.4,0,(1,.9,.7),.4))
    sph((0,-.3,.5),.04,EYE); plight((0,-.6,.6),(1,.3,.1),3)

def ring_bishop():
    o=tor((0,0,0),.37,.06,BRASS,(R(90),0,0),48); o.scale=(1,1,2.2)
    cyl((0,0,.38),(0,0,.5),0,BRASS,8,[(0,.12),(1,.2)]); sph((0,0,.56),(.18,.18,.13),GEMV)
    for k in range(6): a=k*math.tau/6; cone((math.cos(a)*.19,math.sin(a)*.19,.56),.025,.005,.14,BRASS,(0,0,0),6)
    plight((0,-.4,.6),(.6,.2,1),8)
def u_rosary():
    pts=[(math.sin(t)*.42,.04*math.sin(t*3),.42+math.cos(t)*.42) for t in [math.pi*.86-i*(math.pi*1.72/16) for i in range(17)]]
    tb(pts,.01,STRING)
    for i,p in enumerate(pts): sph(p,.075 if i%4 else .1,BLOODB if i%4 else BONE)
    for i,z in enumerate((-.06,-.2)): sph((0,0,z),.075,BLOODB)
    tb([(0,0,.07),(0,0,-.3)],.01,STRING); tor((0,0,-.33),.04,.012,BRASS,(R(90),0,0))
    bx((0,0,-.62),(.07,.06,.5),BONE,bev=.015); bx((0,0,-.5),(.3,.06,.07),BONE,bev=.015); sph((0,-.04,-.5),.04,BLOODB)
    plight((0,-.4,-.2),(1,.05,.02),25); plight((0,-.4,.5),(1,.05,.02),12)

def u_mitts():
    for o,s in(((.38,.35,.08),.95),((0,0,0),1)):
        glove(o,LEATHER,s=s,cuffm=IRON)
        chain([(o[0]+.3*math.cos(t),o[1]+.22*math.sin(t),o[2]-.6+t*.06) for t in [i*.35 for i in range(36)]],.07,IRON)
    bx((.1,-.3,-.8),(.16,.08,.14),BRASS,bev=.02); tor((.1,-.3,-.7),.05,.012,IRON,(R(90),0,0)); sph((.1,-.345,-.81),(.025,.01,.04),EMBER)
    for k in range(4): sph((-.2+k*.13,-.25,-.4+k*.07),.02,EMBER)
    plight((.1,-.6,-.6),(1,.3,.05),25)
def u_heel():
    for o,s in(((.35,.4,.12),.95),((0,0,0),1)):
        boot(o,LEATHER,s,1.0,OBSIDIAN)
        bx((o[0]+.08,o[1],o[2]-.04),(.22*s,.31*s,.09*s),EMBER); sph((o[0]+.08,o[1]-.05,o[2]-.04),(.1,.1,.05),LAVA)
        for k in range(3): flame((o[0]+.05+k*.05,o[1]-.12,o[2]+.02),.9+k*.3)
        for z in(.3,.55,.8): tb(ellipse(o[0],o[1],o[2]+z,.215*s,.205*s,20,-2.4,1.0),.02,IRON)
        cyl((o[0],o[1],o[2]+.95),(o[0],o[1],o[2]+1.1),0,RUST,22,[(0,.24*s),(1,.27*s)],.95)
    plight((.1,-.5,.15),(1,.35,.05),50); plight((.4,-.2,.4),(1,.35,.05),25)
def u_crown():
    band((0,0,0),.55,.55,.16,BRASS,.05); tb(ellipse(0,0,-.08,.57,.57,40),.025,RUST,True); tb(ellipse(0,0,.08,.57,.57,40),.02,RUST,True)
    n=10
    for k in range(n):
        a=k*math.tau/n+.15; b=V(math.cos(a)*.56,math.sin(a)*.56,.1); out=V(math.cos(a),math.sin(a),0)
        finger2(b,out*.25+V(0,0,1),-out,.05,3,(.32,.24,.2),.38,BONE,NAILM)
        if k%2==0: sph(V(math.cos(a)*.6,math.sin(a)*.6,0),.055,GHOST)
    plight((0,0,.35),(.3,1,.8),35); plight((0,-.8,0),(.3,1,.8),8)

def u_wick():
    cyl((0,0,-2.0),(0,0,.2),0,BRASS,16,[(0,.07),(.03,.09),(.06,.05),(.5,.045),(.52,.07),(.54,.045),(.95,.05),(1,.09)])
    for k in range(4): tor((0,0,-1.6+k*.08),.055,.015,LEATHER)
    cone((0,0,-2.08),.04,.0,.15,IRON)
    arms=[(-.75,.55),(-.5,.75),(-.25,.95),(0,1.05),(.25,.95),(.5,.75),(.75,.55)]
    for i,(x,z) in enumerate(arms):
        if x: tb([(0,0,.2),(x*.5,0,.15),(x,0,z-.25),(x,0,z-.05)],.025,BRASS)
        else: cyl((0,0,.2),(0,0,z-.05),.035,BRASS,12)
        cyl((x,0,z-.08),(x,0,z),0,BRASS,14,[(0,.03),(1,.09)])
        candle((x,0,z),.22+.1*((i*7)%3)/2,.05,WAX,True)
    for x in(-.37,.37): cyl((x,-.1,.4),(x,-.1,.48),0,BRASS,14,[(0,.03),(1,.08)]); candle((x,-.1,.48),.15,.045,WAX,True)
    tb([(0,0,.2),(-.37,-.1,.3),(-.37,-.1,.41)],.02,BRASS); tb([(0,0,.2),(.37,-.1,.3),(.37,-.1,.41)],.02,BRASS)
    skull((0,-.06,.25),.09,BRASS,EYE,False)
def u_shroud():
    sph((0,0,.95),(.33,.3,.38),GCLOTH); sph((0,-.17,.9),(.2,.15,.26),HOLE)
    for x in(-.08,.08): sph((x,-.27,.93),.03,GHOST)
    for k in range(9):
        a=k*math.tau/9; rag(nm(),'R',(math.cos(a)*.25,math.sin(a)*.18,.72),.42,1.5+.4*((k*5)%3)/2,GCLOTH,bend=.15,seed=k,cols=8,rows=12,flare=.6)
    for x in(-1,1): rag(nm(),'R',(.45*x,-.05,.55),.25,1.0,GCLOTH,seed=x+5,cols=6,rows=10,flare=.5)
    tb([(-.4,-.15,.2),(0,-.25,.25),(.4,-.15,.2)],.015,IRON); chain([(.3,-.2,.2),(.4,-.25,-.2),(.35,-.25,-.6)],.06,RUST)
    plight((0,-.6,.6),(.3,1,.8),30); plight((0,.6,.2),(.3,1,.8),40)
def cur_wax():
    o=cyl((0,.05,0),(0,-.12,0),0,WAX,40,[(0,.42),(.5,.46),(.85,.44),(1,.38)]); d=o.modifiers.new('d','DISPLACE'); t=bpy.data.textures.new('n','CLOUDS'); t.noise_scale=.25; d.texture=t; d.strength=.06
    for k in range(9): a=k*.7+.3; sph((math.cos(a)*.44,-.02,math.sin(a)*.44),(.09,.08,.07),WAX)
    tb(ellipse(0,-.125,0,.3,.3,30),.02,WAX,True)
    o=None; skull((0,-.13,.05),.15,WAX,None,True)
    for x in(-.1,.1): tb([(x,.06,-.3),(x*1.4,.06,-.6),(x*1.2+.05,.04,-.8)],.03,ROBE)

def cur_hex():
    cyl((0,0,-.05),(0,0,.05),0,HEXM,48,[(0,.5),(.2,.54),(.8,.54),(1,.5)])
    cyl((0,0,.05),(0,0,.06),.43,HEXM,48); tb(ellipse(0,0,.065,.4,.4,40),.018,HEXM,True)
    st=[(math.cos(math.pi/2+k*4*math.pi/5)*.32,math.sin(math.pi/2+k*4*math.pi/5)*.32,.075) for k in range(6)]
    tb(st,.022,CRYSTAL); tb(ellipse(0,0,.075,.34,.34,40),.012,CRYSTAL,True)
    plight((0,-.3,.4),(.6,.25,1),10)
def cur_tear():
    cyl((0,0,-.55),(0,0,.6),0,TEARG,32,[(0,0),(.08,.25),(.25,.36),(.45,.3),(.7,.15),(.9,.05),(1,0)])
    sph((0,0,-.25),.12,GHOST if False else pm('TCORE',(0,0,0),.5,0,(.5,.8,1),8)); plight((0,-.3,-.2),(.5,.8,1),15)


def u_anchor():
    cyl((0,0,-1.2),(0,0,1.5),0,RUST,20,[(0,.08),(.5,.065),(1,.06)])
    tor((0,0,1.62),.12,.035,RUST,(R(90),0,0)); cyl((-.42,0,1.25),(.42,0,1.25),0,IRON,14,[(0,.06),(.5,.045),(1,.06)])
    for i in range(6): tor((0,0,.85+i*.06),.075,.022,LEATHER)
    arm=[(-.75,0,-.65),(-.6,0,-1.05),(-.3,0,-1.28),(0,0,-1.32),(.3,0,-1.28),(.6,0,-1.05),(.75,0,-.65)]
    tb(arm,.075,RUST)
    for x in(-1,1):
        hull([(x*.75+dx,dy,-.65+dz) for dx,dy,dz in((0,-.04,.25),(0,.04,.25),(-.17*x,-.04,-.12),(-.17*x,.04,-.12),(.13*x,-.04,-.15),(.13*x,.04,-.15),(0,0,-.3))],RUST,.02)
        for k in range(4): cone((x*(.3+.12*k),-.02,-1.32+.04*k*k*.5),.04,0,.16,IRON,(0,R(180+20*x*k),0))
    cone((0,0,-1.42),.06,0,.22,IRON,(R(180),0,0))
    r=random.Random(4)
    for k in range(22):
        t=r.random(); p=V(*arm[int(t*6)])+V(0,-.06,0)+V(r.uniform(-.05,.05),0,r.uniform(-.05,.05)) if k<12 else V(r.uniform(-.06,.06),-.06,r.uniform(-1.2,-.4))
        cone(p,.03+r.random()*.02,.012,.04,STONE,(R(90),0,0),8)
    for k in range(5):
        x=r.uniform(-.6,.6); z=-1.0-abs(x)*.2+.3; tb([(x,-.05,z+.25),(x+.05,-.09,z),(x-.03,-.1,z-.3),(x+.04,-.08,z-.5)],.018,MOSS,taper=[1,1,.8,.3])
    for z in(.0,.45):
        tb(ellipse(0,0,z,.2,.2,24),.015,IRON,True)
    for k in range(8): a=k*math.tau/8; tb([(math.cos(a)*.2,math.sin(a)*.2,0),(math.cos(a)*.24,math.sin(a)*.24,.22),(math.cos(a)*.2,math.sin(a)*.2,.45)],.013,IRON)
    sph((0,0,.22),.13,GHOST); plight((0,-.4,.22),(.6,1,.85),45)
def u_furnace():
    amulet(None,IRON)
    cyl((0,0,-.25),(0,0,-.15),0,IRON,16,[(0,.25),(1,.08)]); cyl((0,0,-.95),(0,0,-.85),0,IRON,16,[(0,.1),(1,.25)])
    for k in range(8): a=k*math.tau/8; tb([(math.cos(a)*.24,math.sin(a)*.24,-.27),(math.cos(a)*.3,math.sin(a)*.3,-.55),(math.cos(a)*.24,math.sin(a)*.24,-.85)],.022,IRON)
    sph((0,0,-.56),.16,LAVA); sph((0,0,-.56),.21,EMBER); flame((0,0,-.48),1.3)
    cone((0,0,-1.03),.06,0,.15,IRON,(R(180),0,0)); plight((0,-.45,-.55),(1,.35,.05),25)
def u_veil():
    for k in range(9):
        a=math.pi*(.1+.8*k/8); p=V(math.cos(a)*.45,math.sin(a)*.2-.1,.45+math.sin(a)*.12)
        cone(p+V(0,0,.12),.04,.0,.3+.15*math.sin(a),OBSIDIAN)
    tb([(math.cos(math.pi*(.05+.9*i/20))*.47,math.sin(math.pi*(.05+.9*i/20))*.22-.1,.42+math.sin(math.pi*(.05+.9*i/20))*.12) for i in range(21)],.035,OBSIDIAN)
    for k in range(3): sph((-.16+k*.16,-.33,.55+(.05 if k==1 else 0)),.045 if k!=1 else .06,GEMR)
    sph((0,.08,.05),(.42,.4,.48),LACE)
    for k in range(7):
        a=math.pi*(-.15+1.3*k/6); x=math.cos(a)*.42
        rag(nm(),'R',(x*.95,-math.sin(a)*.3+.05,.45),.32,1.1+.2*(k%2),LACEV,bend=-.08,seed=k,cols=8,rows=12,flare=.5)
    r=random.Random(2)
    for k in range(7):
        pass
    for k in range(10): sph((r.uniform(-.5,.5),-.4,r.uniform(-.95,-.75)),.01,LAVA)
    plight((0,-.6,-.7),(1,.3,.05),30); plight((0,-.6,.5),(1,.2,.1),6)
def u_spade():
    z=.0
    for i in range(4): bone(nm(),'R',(0,0,.0+i*.38),(0,0,.36+i*.38),.04,1.7)
    bone(nm(),'R',(-.28,0,1.62),(.28,0,1.62),.04,1.7); cyl((0,0,1.5),(0,0,1.62),.05,IRON,10)
    for i in range(14): tb(ellipse(0,0,.35+i*.045,.065,.065,14,i,i+6.3,wob=.04,seed=i),.02,LINEN)
    rag(nm(),'R',(0,-.07,.9),.1,.4,LINEN,seed=4,cols=4,rows=6)
    cyl((0,0,-.22),(0,0,.05),0,RUST,16,[(0,.17),(1,.05)])
    O=[(-.38,-.25),(.38,-.25),(.4,-.7),(.32,-.85),(.36,-.95),(.28,-1.12),(.12,-1.2),(.05,-1.13),(-.04,-1.22),(-.2,-1.16),(-.3,-1.05),(-.36,-.9),(-.33,-.78),(-.4,-.68)]
    vs=[(x,y,z) for y in(-.03,.03) for x,z in O]; n=len(O)
    fs=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    me=bpy.data.meshes.new('sp'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('sp',me); col.objects.link(o); put(o,nm(),'R',RUST,False,.012)
    for x in(-.2,.2): sph((x,-.035,-.3),.02,IRON)
    bx((0,-.04,-.45),(.08,.01,.18),DIRT,bev=0)
def u_nail():
    hull([(x,y,.55) for x in(-.07,.07) for y in(-.07,.07)]+[(x,y,-.5) for x in(-.04,.04) for y in(-.04,.04)]+[(0,0,-.75)],RUST,.008)
    bx((0,0,.6),(.32,.32,.1),IRON,bev=.025)
    st=[(math.cos(math.pi/2+k*4*math.pi/5)*.11,math.sin(math.pi/2+k*4*math.pi/5)*.11,.66) for k in range(6)]
    tb(st,.013,CRYSTAL); tb(ellipse(0,0,.66,.125,.125,24),.008,CRYSTAL,True)
    o=tor((0,0,.0),.11,.025,IRON,(R(12),0,0)); tor((0,0,.06),.11,.02,STEEL,(R(-8),0,0))
    plight((0,-.3,.9),(.6,.2,1),12)

def u_wisps():
    cyl((0,0,-.55),(0,0,-.42),0,IRON,8,[(0,.36),(.5,.4),(1,.34)]); cyl((0,0,.42),(0,0,.66),0,IRON,8,[(0,.38),(.3,.36),(1,.05)])
    for k in range(10):
        a=k*math.tau/10; tb([(math.cos(a)*.34,math.sin(a)*.34,-.43),(math.cos(a)*.39,math.sin(a)*.39,0),(math.cos(a)*.34,math.sin(a)*.34,.43)],.018,IRON)
    for z in(-.15,.15): tb(ellipse(0,0,z,.385,.385,30),.012,RUST,True)
    tor((0,0,.8),.14,.022,IRON,(R(90),0,0))
    r=random.Random(9)
    for k in range(16):
        a=r.random()*6.28; rr=r.random()**.5*.26; p=V(math.cos(a)*rr,math.sin(a)*rr,r.uniform(-.35,.35)); s_=.035+r.random()*.04
        sph(p,s_,GHOST); tb([p,p+V(r.uniform(-.05,.05),r.uniform(-.03,.03),-.08-s_)],s_*.5,GHOST,taper=[1,.1])
    plight((0,-.1,0),(.3,1,.75),70); plight((0,-.6,0),(.3,1,.75),15)
def cur_dust():
    o=sph((.08,.1,.15),(.32,.3,.34),SACK); tor((.08,.1,.42),.13,.03,STRING)
    cyl((.08,.1,.42),(.08,.1,.6),0,SACK,16,[(0,.12),(1,.2)]); sph((.08,.1,.6),(.17,.15,.03),HOLE)
    o=sph((-.12,-.22,-.12),(.38,.3,.12),DUST); d=o.modifiers.new('d','DISPLACE'); t=bpy.data.textures.new('n','CLOUDS'); t.noise_scale=.15; d.texture=t; d.strength=.06
    bone(nm(),'R',(-.3,-.3,-.05),(-.1,-.38,-.02),.018,1.6); sph((.05,-.35,-.06),(.04,.03,.03),BONE)
    tb([(.12,-.12,.42),(.25,-.25,.3),(.28,-.3,.1)],.014,STRING)
def cur_veil():
    LC=pm('LACEC',(.015,.01,.025),.4,0,coat=.4); LC.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.35; LC.node_tree.nodes['Principled BSDF'].inputs['Sheen Tint'].default_value=(.6,.3,1,1)
    LE=pm('LACEE',(.32,.3,.36),.6)
    SIL=pm('SILV',(.85,.85,.9),.18,1)
    for k in range(3):
        z=.06*k; rot=(R(6*k),0,R(-12+11*k)); M=Euler(rot).to_matrix()
        bx(V(.03*k,-.01*k,z),(.8-.1*k,.6-.08*k,.03),LC,rot,.02)
        a=M@V(-(.8-.1*k)/2,-(.6-.08*k)/2,0)+V(.03*k,-.01*k,z); b=M@V((.8-.1*k)/2,-(.6-.08*k)/2,0)+V(.03*k,-.01*k,z)
        for j in range(9):
            p=a.lerp(b,(j+.5)/9); sph(p,(.05,.03,.02),LE)
        tb([a,b],.012,LE)
    cyl((-.42,-.2,.2),(.38,.08,.22),.018,SIL,10); sph((-.44,-.21,.2),.06,PEARL); cone((.42,.09,.22),.018,0,.08,SIL,(0,R(90),R(20)))

def cur_candle():
    candle((0,0,-.5),.75,.17,BWAX,False)
    o=lathe(nm(),'R',(0,0,.27),(0,0,.62),[(0,0),(.15,.07),(.4,.085),(.75,.04),(1,0)],VFLAME,16)
    sph((0,-.02,.36),(.025,.025,.05),HOLE); plight((0,-.25,.45),(.6,.15,1),18)
    cyl((0,0,-.55),(0,0,-.47),0,IRON,24,[(0,.3),(1,.27)])


def flask(liq,es=2.5,col_=(1,.1,.05),liq2=None,metal=0):
    prof=[(0,.0),(.02,.3),(.12,.36),(.35,.37),(.55,.33),(.68,.2),(.74,.12),(.92,.11),(.96,.13),(1,.12)]
    cyl((0,0,-.9),(0,0,.6),0,GLASS,32,prof)
    L=pm('LQ%d'%N[0],liq,.08 if not metal else .15,metal,col_,es)
    lp=[(0,.0),(.02,.27),(.12,.335),(.35,.345),(.55,.31),(.68,.18),(1,.1)]
    if liq2:
        cyl((0,0,-.86),(0,0,-.35),0,L,32,[(0,0),(.05,.27),(.3,.335),(1,.345)])
        L2=pm('LQ2%d'%N[0],liq2[0],.08,0,liq2[1],es); cyl((0,0,-.35),(0,0,.25),0,L2,32,[(0,.345),(.33,.31),(.55,.18),(1,.1)])
        plight((0,-.6,-.6),col_,12); plight((0,-.6,0),liq2[1],12)
    else:
        cyl((0,0,-.86),(0,0,.25),0,L,32,lp); plight((0,-.6,-.3),col_,18 if not metal else 6)
    cyl((0,0,.5),(0,0,.78),0,pm('CORK',(.35,.24,.13),.9),16,[(0,.1),(1,.13)])
    tor((0,0,.36),.13,.025,LEATHER); tb(ellipse(0,0,-.3,.37,.37,40),.03,LEATHER,True)
    tb([(.12,-.05,.36),(.3,-.12,.1),(.38,-.1,-.3)],.025,LEATHER); bx((0,-.38,-.3),(.1,.03,.1),BRASS,bev=.01)
def flask_life(): flask((.3,.0,.0),.9,(1,.02,.0))
def flask_mana(): flask((.0,.03,.3),.9,(.05,.2,1))
def flask_hybrid(): flask((.3,.0,.0),.9,(1,.02,.0),((.0,.03,.3),(.05,.2,1)))
def flask_quicksilver(): flask((.6,.62,.66),.1,(.7,.8,1),metal=1)
def gem(c,s,m,n=8,tab=.55,crown=.3,pav=.55):
    pts=[]
    for i in range(n):
        a=i*math.tau/n; pts.append((c[0]+math.cos(a)*s,c[1]+math.sin(a)*s,c[2])); pts.append((c[0]+math.cos(a+math.pi/n)*s*tab,c[1]+math.sin(a+math.pi/n)*s*tab,c[2]+crown*s))
    pts.append((c[0],c[1],c[2]-pav*s*1.6))
    return hull(pts,m,.004)
def gem_skill():
    G=pm('GEMT',(.05,.55,.38),.03,0,(.05,.8,.45),.12,trans=.85,alpha=.75)
    gem((0,0,0),.5,G,8)
    skull((0,0,-.05),.17,pm('GSK',(.3,.5,.4),.5,0,(.6,1,.8),1.2),HOLE,True)
    plight((0,-.5,.4),(.2,1,.7),15)
def gem_support():
    G=pm('GEMS',(.15,.22,.35),.04,0,(.3,.45,.8),.1,trans=.8,alpha=.8)
    gem((0,0,0),.36,G,6); RN=pm('RUNE',(0,0,0),.5,0,(.55,.75,1),3)
    tb([(-.08,-.02,.12),(0,-.02,-.12),(.08,-.02,.12)],.014,RN); tb([(-.07,-.02,0),(.07,-.02,0)],.014,RN); plight((0,0,0),(.5,.7,1),3); plight((0,-.5,.4),(.6,.7,1),8)

# key: (w,h, elevation deg, tilt deg about view axis, fn)
ITEMS={
'wand_bent':(1,3,10,-8,wand_bent),'rod_knuckle':(1,3,10,8,rod_knuckle),'staff_ossuary':(2,3,8,-28,staff_ossuary),
'lantern_cracked':(2,2,14,0,lantern_cracked),'lantern_grave':(2,2,14,0,lantern_grave),'reliquary':(2,2,18,0,reliquary),
'hood_sack':(2,2,10,0,hood_sack),'cowl_iron':(2,2,10,0,cowl_iron),'helm_sexton':(2,2,16,0,helm_sexton),
'rags_burial':(2,3,6,0,rags_burial),'shroud_ringed':(2,3,6,0,shroud_ringed),'plate_crypt':(2,3,6,0,plate_crypt),
'wraps_bandage':(2,2,8,-14,wraps_bandage),'gloves_digger':(2,2,8,-14,gloves_digger),'gauntlets_bone':(2,2,8,-14,gauntlets_bone),
'boots_mud':(2,2,8,0,boots_mud),'boots_mourner':(2,2,8,0,boots_mourner),'greaves_iron':(2,2,8,0,greaves_iron),
'belt_rope':(2,1,38,0,belt_rope),'belt_coffin':(2,1,38,0,belt_coffin),'belt_keys':(2,1,38,0,belt_keys),
'amu_tooth':(1,1,8,0,amu_tooth),'amu_saint':(1,1,8,0,amu_saint),'amu_pearl':(1,1,8,0,amu_pearl),
'ring_wire':(1,1,30,0,ring_wire),'ring_coffin':(1,1,20,0,ring_coffin),'ring_bishop':(1,1,25,0,ring_bishop),
'u_rosary':(1,1,8,0,u_rosary),'u_mitts':(2,2,8,-14,u_mitts),'u_heel':(2,2,8,0,u_heel),'u_crown':(2,2,22,0,u_crown),
'u_wick':(2,3,8,-12,u_wick),'u_shroud':(2,3,6,0,u_shroud),
'cur_wax':(1,1,8,0,cur_wax),'cur_hex':(1,1,40,0,cur_hex),'cur_tear':(1,1,8,15,cur_tear),
'u_anchor':(2,3,8,-22,u_anchor),'u_furnace':(1,1,8,0,u_furnace),'u_veil':(2,2,8,0,u_veil),'u_spade':(2,3,8,-22,u_spade),'u_nail':(1,1,30,-38,u_nail),'u_wisps':(2,2,14,0,u_wisps),
'flask_life':(1,2,8,0,flask_life),'flask_mana':(1,2,8,0,flask_mana),'flask_hybrid':(1,2,8,0,flask_hybrid),'flask_quicksilver':(1,2,8,0,flask_quicksilver),'gem_skill':(1,1,28,12,gem_skill),'gem_support':(1,1,28,-10,gem_support),
'cur_dust':(1,1,22,0,cur_dust),'cur_veil':(1,1,40,0,cur_veil),'cur_candle':(1,1,10,0,cur_candle),
}

# ------------------------------------------------------------ lights + camera
KEY=float(os.environ.get('KEY','260')); RIM=float(os.environ.get('RIM','700'))
def AL(loc,e,c,size):
    d=bpy.data.lights.new('LT','AREA'); d.energy=e; d.color=c; d.size=size; o=bpy.data.objects.new('LT',d); col.objects.link(o); o.location=loc
    o.rotation_euler=(V(0,0,0)-V(*loc)).to_track_quat('-Z','Y').to_euler()
AL((-3,-3.5,3.5),KEY,(1,.78,.55),2); AL((3,3.5,2.5),RIM,(.5,.65,1),1.5); AL((-3.5,2.5,.5),RIM*.35,(.6,.7,1),1.5); AL((3.5,-3,-1),KEY*.12,(.8,.7,.9),4)
wd.node_tree.nodes['Background'].inputs[1].default_value=.25
cam.data.clip_end=100; sc.view_settings.exposure=float(os.environ.get('EXPO','0'))
engine(128,SAMPLES); sc.cycles.max_bounces=6; sc.cycles.transmission_bounces=6
def clear():
    for o in list(bpy.data.objects):
        if o.name.startswith('LT') or o==cam: continue
        bpy.data.objects.remove(o)
    J.clear(); CLOTHS.clear(); joint('R',None,(0,0,0))
def frame(w,h,elev,tilt,pad=.9):
    J['R'].rotation_euler=(0,R(tilt),0); upd(); dg=bpy.context.evaluated_depsgraph_get()
    el=R(elev); fwd=V(0,math.cos(el),-math.sin(el)); right=V(1,0,0); up=right.cross(fwd); P=[]
    for o in bpy.data.objects:
        if o.type in('MESH','CURVE'):
            e=o.evaluated_get(dg); me=e.to_mesh(); Mw=e.matrix_world; P+=[Mw@v.co for v in me.vertices]; e.to_mesh_clear()
    xs=[p.dot(right) for p in P]; ys=[p.dot(up) for p in P]; zs=[p.dot(fwd) for p in P]
    cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2; cz=(min(zs)+max(zs))/2; bw,bh=max(xs)-min(xs),max(ys)-min(ys)
    J['R'].location=-(right*cx+up*cy+fwd*cz)  # recentre on origin so the lights sit right
    cam.location=-fwd*12; cam.rotation_euler=fwd.to_track_quat('-Z','Y').to_euler()
    W,H=w*128,h*128; mx=max(W,H); cam.data.ortho_scale=max(bw*mx/W,bh*mx/H)/pad
    sc.render.resolution_x=W; sc.render.resolution_y=H
keys=sys.argv[1:] or ['all']
if keys==['all']: keys=list(ITEMS)
for k in keys:
    w,h,el,tl,fn=ITEMS[k]; clear(); random.seed(7); fn(); frame(w,h,el,tl, .86 if w*h<=1 else .9)
    sc.render.filepath=OUT+k+'.png'; bpy.ops.render.render(write_still=True); print('done',k,flush=True)
