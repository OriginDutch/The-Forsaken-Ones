# enemy batch 2, misc: fungal, frost undead, construct, serpentfolk.
# usage: flock /tmp/blender.lock python3 enemies2_misc.py <key> [hero] [game] [export]
# keys: sporeling sporeling_pack puffcap frost_wight scarecrow rime_golem tide_priestess
import sys
KEY=sys.argv[1]
exec(open('/home/claude/v3/kit.py').read())
exec(open('/home/claude/v3/art/foes/common.py').read())
HAZE.update({'sporeling':(.3,1,.7),'sporeling_pack':(.3,1,.7),'puffcap':(.35,1,.6),'frost_wight':(.4,.65,1),'scarecrow':(1,.55,.2),
             'rime_golem':(.4,.7,1),'tide_priestess':(.2,.85,.8)})
V=Vector

# ------------------------------------------------------------------ helpers (copied in spirit from batch 1)
def grabbed(prev): return [o for o in bpy.data.objects if o.name not in prev and o.type in('MESH','CURVE')]
def xform(objs,M):
    upd()
    for o in objs: o.matrix_world=M@o.matrix_world
def place(objs,loc,yaw=0): xform(objs,Matrix.Translation(V(loc))@Matrix.Rotation(R(yaw),4,'Z'))
def rock(name,loc,size,m=STONE,seed=0,rot=(0,0,0),sub=1,smooth=False):
    o=ico(name,loc,size,m,sub,rot); q=random.Random(seed)
    for v in o.data.vertices: v.co*=q.uniform(.82,1.12)
    o.data.polygons.foreach_set('use_smooth',[smooth]*len(o.data.polygons)); return o
def shard(name,a,b,r,m=ICE,seg=5):
    return lathe(name,'R',a,b,[(0,r*.7),(.08,r),(.62,r*.95),(1,0)],m,seg)
def icicle(top,l,r,m=ICE,lean=(0,0)):
    x,y,z=top; return lathe('Icicle','R',(x,y,z),(x+lean[0],y+lean[1],z-l),[(0,r),(.3,r*.7),(1,0)],m,5)
def ctube(name,pts,r,m,taper=None):
    P=[V(p) for p in pts]; T=taper or [1]*len(P)
    for i in range(len(P)-1): lathe(name,'R',tuple(P[i]),tuple(P[i+1]),[(0,r*T[i]),(1,r*T[i+1])],m,5)
def head(c,s=1.,skin=None,mouth=0.,eyes=True,eye_m=None):
    skin=skin or SKIN; x,y,z=c
    lb('Head',(x,y,z),(.088*s,.1*s,.112*s),skin); lb('Jaw',(x,y-.03*s,z-.065*s),(.074*s,.08*s,.055*s),skin)
    lb('Cheeks',(x,y-.06*s,z-.02*s),(.08*s,.05*s,.045*s),skin,seg=10,rings=6)
    lb('Nose',(x,y-.1*s,z-.012*s),(.016*s,.024*s,.032*s),skin,(R(-15),0,0),seg=8,rings=5)
    lb('Brow',(x,y-.074*s,z+.034*s),(.072*s,.03*s,.02*s),skin,seg=10,rings=6)
    if eyes:
        for k in(1,-1): lb('Socket',(x+.034*k*s,y-.085*s,z+.006*s),(.022*s,.012*s,.015*s),HOLE,seg=8,rings=5); lb('Eye',(x+.034*k*s,y-.094*s,z+.006*s),(.008*s,.004*s,.007*s),eye_m or STRING,seg=6,rings=4)
    lb('Mouth',(x,y-.098*s,z-.06*s),(.03*s,.01*s,.006*s+.018*s*mouth),HOLE,seg=8,rings=5)
def arm(sh,el,wr,mu,mf,r=1.,hand=None):
    limb('Upper arm',sh,el,.064*r,.05*r,mu,10); limb('Forearm',el,wr,.052*r,.038*r,mf,10)
    lb('Elbow',el,(.05*r,.05*r,.05*r),mu,seg=10,rings=6); lb('Deltoid',tuple(V(sh).lerp(V(el),.15)),(.075*r,.075*r,.08*r),mu,seg=10,rings=6)
    if hand is not False:
        d=(V(wr)-V(el)).normalized(); h=V(wr)+d*.04*r; lb('Hand',tuple(h),(.046*r,.04*r,.052*r),hand or SKIN,seg=10,rings=6); return h
    return V(wr)
def claw(wr,d,n,l,r,m,spread=.35,m2=None):
    """splayed fingers from a wrist along direction d"""
    d=V(d).normalized(); s=d.cross(V((0,0,1))).normalized()
    for i in range(n):
        u=(i-(n-1)/2)*spread; e=(d+s*u+V((0,0,-.25))).normalized(); a=V(wr); b=a+e*l
        limb('Finger',tuple(a),tuple(b),r,r*.6,m,5); cone('Nail',tuple(b),tuple(b+e*l*.45),r*.7,m2 or m,5)

# =====================================================================================================
def sporeling(s=1.,seed=1,cap=TILE):
    """knee-high fungal runt: a fat stalk body under a big cap, glowing gills, root feet"""
    q=random.Random(seed); S=lambda *p:tuple(c*s for c in p)
    # root feet: two stumps splaying into rootlets
    for x in(1,-1):
        limb('Leg',S(.07*x,0,.22),S(.1*x,-.03,.05),.068*s,.058*s,PLASTER,8)
        for f in range(3): a=R(-90+(f-1)*40+20*x); limb('Rootlet',S(.1*x,-.03,.04),S(.1*x+.09*math.cos(a)*1.0,-.03+.09*math.sin(a),.01),.02*s,.008*s,BARK,5)
    # stalk body: pot-bellied, leaning forward a bit, a skirt ring (annulus) under the cap
    lathe('Body','R',S(0,.02,.12),S(0,-.03,.5),[(0,.07),(.25,.13),(.55,.13),(.85,.09),(1,.075)],PLASTER,14)
    lathe('Ring','R',S(0,-.02,.38),S(0,-.025,.34),[(0,.1),(.6,.12),(1,.105)],BONE,14)
    for i in range(7): a=i/7*math.tau; rg('Ring tatter',S(math.sin(a)*.1,-.022-math.cos(a)*.1,.36),.05*s,.07*s,BONE,seed*9+i,(R(-10),0,a+math.pi),2,2,.4)
    # face on the stalk just under the cap: two deep glow pits, a wide toothy slit
    for x in(1,-1): lb('Socket',S(.05*x,-.118,.41),S(.034,.016,.028),HOLE,(0,R(-20*x),0),seg=8,rings=5); lb('Eye',S(.05*x,-.128,.41),S(.017,.006,.014),GHOST,seg=6,rings=4)
    lb('Brow ridge',S(0,-.105,.44),S(.11,.035,.022),PLASTER,seg=10,rings=6)
    lb('Mouth',S(0,-.122,.355),S(.065,.016,.022),HOLE,seg=10,rings=6)
    for i in range(6): x=-.05+.02*i; cone('Tooth',S(x,-.128,.375),S(x,-.13,.35),.007*s,BONE,4); cone('Tooth',S(x+.01,-.128,.335),S(x+.01,-.13,.355),.006*s,BONE,4)
    # stubby arms with root claws, reaching forward
    for x,el,wr in((1,(.17,-.08,.3),(.16,-.2,.2)),(-1,(-.18,-.04,.32),(-.2,-.17,.24))):
        limb('Arm',S(.11*x,-.02,.36),S(*el),.045*s,.04*s,PLASTER,8); limb('Arm',S(*el),S(*wr),.04*s,.032*s,PLASTER,8)
        for f in range(3): e=V(wr)+V(((f-1)*.035,-.07,-.04)); cone('Claw',S(*wr),tuple(e*s),.013*s,BARK,5)
    # the cap: broad, lumpy, slightly drooping at the front, glowing spots; gills glow faintly under the rim
    cz=.5
    cp=lathe('Cap','R',S(0,0,cz),S(0,-.02,cz+.21),[(0,.07),(.04,.26),(.1,.3),(.3,.29),(.55,.23),(.8,.15),(.93,.08),(1,.0)],cap,22)
    for v in cp.data.vertices:  # dent, wobble and droop the rim
        a=math.atan2(v.co.y,v.co.x); low=v.co.z<(cz+.06)*s
        v.co.z+=s*(.028*math.sin(a*3+seed)+.012*math.sin(a*7+seed*2))*(1 if low else .35)
        if low and v.co.y<0: v.co.z-=s*.012*(-v.co.y/(.3*s))
    lathe('Gill glow','R',S(0,0,cz-.012),S(0,0,cz-.002),[(0,.17),(1,.235)],GHOST,16)
    lathe('Gill dark','R',S(0,0,cz-.01),S(0,0,cz+.01),[(0,.07),(1,.17)],DIRT,16)
    for i in range(30): a=i/30*math.tau; bx('Gill',S(math.cos(a)*.18,math.sin(a)*.18,cz-.0),S(.13,.006,.03),BARK,(0,0,a),.002)
    prof=[(.04,.26),(.1,.3),(.3,.29),(.55,.23),(.8,.15),(.93,.08),(1,.0)]
    def capsurf(t,ang,out=0.):
        for (t0,r0),(t1,r1) in zip(prof,prof[1:]):
            if t0<=t<=t1: u=(t-t0)/(t1-t0); r=r0+(r1-r0)*u; break
        z=cz+.21*t; dz=-.02*t; n=V((math.cos(ang)*.21*.6,math.sin(ang)*.21*.6,(.3-r)+.08)).normalized()
        return V((math.cos(ang)*(r+out),math.sin(ang)*(r+out)+dz,z))*s,n
    for i in range(14):
        t=.2+.6*((i*.37)%1); ang=i*2.39+seed; p_,n=capsurf(t,ang,-.004)
        m_=GHOST if i%3==0 else PLASTER; sz=(.016+.022*((i*.61)%1))*s
        lb('Wart',tuple(p_),(sz,sz,sz*.45),m_,n.to_track_quat('Z','Y').to_euler(),seg=8,rings=5)
    for i in range(5):  # dark rot blotches and a split in the cap
        t=.15+.55*((i*.53)%1); ang=i*1.9+seed*.7; p_,n=capsurf(t,ang,-.006); sz=(.04+.03*((i*.29)%1))*s
        lb('Rot',tuple(p_),(sz,sz*.8,sz*.2),BARK if i%2 else DIRT,n.to_track_quat('Z','Y').to_euler(),seg=10,rings=6)
    for i in range(4):  # glowing spore drips hanging off the rim
        ang=-math.pi/2+(i-1.5)*.7+.2*seed; p_,n=capsurf(.06,ang,-.01); lathe('Drip','R',tuple(p_),tuple(p_+V((0,0,-.05*s))),[(0,.01*s),(.7,.008*s),(1,0)],GHOST,5)
    # baby mushrooms sprouting from the back and a shoulder
    for p,h,r in(((-.06,.11,.28),.08,.035),((.05,.12,.22),.06,.028),((.12,.05,.33),.05,.022)):
        a=S(*p); b=S(p[0]+.02,p[1]+.03,p[2]+h); limb('Sprout',a,b,.012*s,.01*s,PLASTER,6)
        lathe('Sprout cap','R',b,(b[0],b[1],b[2]+r*.9*s),[(0,r*s),(.5,r*.8*s),(1,0)],cap,8)
    # mycelium threads trailing on the ground behind it
    for k in(1,-1): ctube('Mycelium',[S(.05*k,.05,.02),S(.12*k,.2,.006),S(.07*k,.34,.004)],.008*s,BONE,[1,.7,.3])

if KEY=='sporeling':
    H=.85; sporeling(1.0)
    finish(KEY,H,.4,glows=[((0,-.2,.35),1.2,(.3,1,.7))])

if KEY=='sporeling_pack':
    H=.85
    for i,(x,y,yaw,s,cap) in enumerate([(0,0,0,1,TILE),(.55,.3,-20,.85,TILE),(-.55,.25,25,.9,BARK),(.25,.75,-5,.8,TILE),(-.2,-.55,10,.75,BARK),(.75,-.35,-30,.7,TILE)]):
        prev={o.name for o in bpy.data.objects}; sporeling(s,i+1,cap); place(grabbed(prev),(x,y,0),yaw)
    finish(KEY,1.2,1.0,glows=[((0,-.5,.4),2,(.3,1,.7))],el=30)

# =====================================================================================================
if KEY=='puffcap':
    H=1.5; q=random.Random(11); C=V((0,0,.8)); RB=(.5,.48,.46)
    # root legs: six gnarled roots, bent like a crab's, tips dug into the soil
    for i in range(6):
        a=R(30+60*i)+q.uniform(-.15,.15); d=V((math.cos(a),math.sin(a),0)); top=C+d*.32+V((0,0,-.22))
        p1=C+d*.55+V((0,0,-.36)); p2=C+d*.66+V((q.uniform(-.05,.05),0,-.62)); foot=C+d*.72+V((0,0,0)); foot.z=.02
        tb('Root leg',[tuple(top),tuple(p1),tuple(p2),tuple(foot)],.075,BARK,[1.3,1,.7,.35])
        lb('Root knot',tuple(p1),(.065,.065,.06),BARK,seg=8,rings=5)
        for f in range(2): b=a+(f-.5)*.9; ctube('Rootlet',[tuple(foot+V((0,0,.04))),(foot.x+math.cos(b)*.13,foot.y+math.sin(b)*.13,.0)],.022,BARK,[1,.3])
    # the puffball: a fat lumpy sphere, sagging at the bottom
    pb=lb('Puffball',tuple(C),RB,SAND,seg=24,rings=16)
    for v in pb.data.vertices:
        n=v.co.normalized(); v.co*=1+.06*math.sin(n.x*7+1)*math.sin(n.y*6)+.04*math.sin(n.z*9)
        if v.co.z<0: v.co.z*=.8
    lb('Underbelly',(0,0,.5),(.36,.34,.14),BARK,seg=16,rings=8)
    lb('Moss skirt',(0,0,.55),(.42,.4,.12),MOSS,seg=16,rings=8)
    def surf(th,ph,out=0.):
        n=V((math.sin(th)*math.cos(ph),math.sin(th)*math.sin(ph),math.cos(th))); return C+V((n.x*RB[0],n.y*RB[1],n.z*RB[2]*(1 if n.z>0 else .8)))*(1+out),n
    # peeling outer skin plates (pale), cracked away to show the tan flesh
    for i in range(11):
        th=.35+1.5*((i*.41)%1); ph=i*2.2; p_,n=surf(th,ph,.0); sz=q.uniform(.1,.16)
        lb('Skin plate',tuple(p_),(sz,sz*.8,.025),PLASTER,n.to_track_quat('Z','Y').to_euler(),seg=10,rings=6)
    # spiky warts all over
    for i in range(30):
        th=.15+1.7*((i*.618)%1); ph=i*2.399; p_,n=surf(th,ph,-.01); l=q.uniform(.03,.06)
        cone('Wart',tuple(p_),tuple(p_+n*l),l*.45,BONE if i%3 else STONE,5)
    # spore vents: chimneys on the crown, glowing inside, haze drifting up
    vents=[]
    for i,(th,ph,h) in enumerate(((.15,0,.2),(.55,R(70),.15),(.6,R(200),.13),(.7,R(300),.11),(.5,R(130),.1))):
        p_,n=surf(th,ph,-.04); t=p_+n*h; vents.append((t,n))
        lathe('Vent','R',tuple(p_),tuple(t),[(0,.11),(.5,.075),(.85,.07),(1,.085)],BARK,10)
        lathe('Vent lip','R',tuple(t-n*.01),tuple(t+n*.015),[(0,.085),(1,.08)],PLASTER,10)
        lb('Vent hole',tuple(t),(.06,.06,.02),HOLE,n.to_track_quat('Z','Y').to_euler(),seg=10,rings=6)
        lb('Vent glow',tuple(t-n*.005),(.04,.04,.025),GHOST,n.to_track_quat('Z','Y').to_euler(),seg=8,rings=5)
    # the maw: a torn fissure across the front, glowing spores in its throat, ragged bark lips
    lb('Maw',(.03,-.43,.8),(.26,.1,.09),HOLE,(0,R(-8),0),seg=14,rings=8)
    lb('Maw glow',(.03,-.38,.79),(.17,.06,.04),GHOST,(0,R(-8),0),seg=10,rings=6)
    for i in range(11):
        x=-.21+.045*i+.03; up=.88-.014*x*10*0; cone('Fang',(x,-.47,.865-.035*x),(x*.92,-.5,.79-.035*x+q.uniform(-.02,.02)),.017,BONE,4)
        cone('Fang',(x+.02,-.47,.74-.035*x),(x*.92+.02,-.5,.8-.035*x),.014,BONE,4)
    for k in(1,-1): tb('Lip',[(-.27,-.42,.8+.06*k),(-.1,-.48,.8+.1*k),(.12,-.48,.8+.09*k-.02),(.32,-.4,.79+.05*k)],.025,BARK,[.4,1,1,.4])
    # dangling feeler roots from under the body
    for i in range(6): a=i/6*math.tau+.3; ctube('Feeler',[(math.cos(a)*.3,math.sin(a)*.3,.55),(math.cos(a)*.36,math.sin(a)*.36,.38),(math.cos(a)*.33,math.sin(a)*.33+.03,.24)],.02,BARK,[1,.7,.2])
    # baby puffballs budding on the side
    for p_ in(surf(1.2,R(160))[0],surf(1.4,R(20))[0],surf(1.0,R(250))[0]): lb('Bud',tuple(p_),(.07,.07,.065),SAND,seg=10,rings=6)
    # spore haze: soft puffs just leaving the vents, glowing motes hanging around the crown
    for j,(t,n) in enumerate(vents):
        lb('Spore puff',tuple(t+n*.04),(.06,.06,.035),MOSS,n.to_track_quat('Z','Y').to_euler(),seg=10,rings=6)
    t,n=vents[0]  # a cloud just coughed out of the crown vent, drifting back
    for k,(dx,dy,dz,r) in enumerate(((0,.02,.12,.09),(.08,.08,.2,.11),(-.07,.12,.24,.1),(.02,.2,.32,.13),(.12,.24,.36,.09),(-.1,.26,.38,.1))):
        lb('Spore cloud',tuple(t+V((dx,dy,dz))),(r,r,r*.8),MOSS if k<2 else MARBLE,seg=10,rings=6)
    for i in range(22):
        a=i*2.4; r=.2+.55*((i*.37)%1); lb('Spore',(math.cos(a)*r,math.sin(a)*r,.95+.6*((i*.71)%1)),(.011,.011,.011),GHOST,seg=6,rings=4)
    # rot mottling and splits in the hide
    for i in range(10):
        th=1.2+.9*((i*.43)%1); ph=i*1.7; p_,n=surf(th,ph,-.02); sz=q.uniform(.1,.17)
        lb('Rot',tuple(p_),(sz,sz*.8,.03),DIRT if i%2 else MOSS,n.to_track_quat('Z','Y').to_euler(),seg=10,rings=6)
    for i in range(4):
        ph=R(40+90*i); pts=[tuple(surf(th,ph+.25*math.sin(th*6),.005)[0]) for th in(.3,.6,.9,1.2)]; tb('Split',pts,.012,HOLE,[.3,1,1,.3])
    finish(KEY,H,.8,glows=[((0,-.6,.85),3,(.3,1,.6)),((0,0,1.55),4,(.3,1,.6))])

# =====================================================================================================
if KEY=='frost_wight':
    H=1.75; q=random.Random(21); FLESH=MARBLE
    # legs: torn trousers, bare black-toed feet, one leg dragging behind
    for x,hip,kn,an in((1,(.1,0,.88),(.15,-.16,.5),(.15,-.1,.09)),(-1,(-.1,.02,.88),(-.14,.12,.48),(-.16,.3,.1))):
        limb('Thigh',hip,kn,.085,.065,CLOTH,10); limb('Shin',kn,an,.06,.045,FLESH,10); lb('Knee',kn,(.065,.065,.065),FLESH,seg=10,rings=6)
        rg('Trouser rag',(kn[0],kn[1]-.03,kn[2]+.02),.12,.16,CLOTH,int(x+5),(0,0,0),2,2,.4)
        lb('Foot',(an[0],an[1]-.07,.04),(.055,.11,.04),FLESH); lb('Shin wrap',tuple(V(kn).lerp(V(an),.6)),(.06,.06,.12),CLOTH,seg=10,rings=6)
        for f in range(4): lb('Black toe',(an[0]-.03+.02*f,an[1]-.17,.03),(.014,.02,.014),OBSIDIAN,seg=6,rings=4)
        tb('Foot wrap',[(an[0]-.06,an[1]-.05,.05),(an[0],an[1]-.1,.08),(an[0]+.06,an[1]-.05,.05)],.015,CLOTH)
        icicle((kn[0],kn[1]-.07,kn[2]-.02),.09,.012,ICE)
    lb('Hips',(0,0,.9),(.15,.11,.1),CLOTH)
    # gaunt torso bent forward: sunken belly, ribs pressing through frozen skin
    lb('Belly',(0,-.05,1.05),(.13,.1,.12),FLESH,(R(20),0,0)); lb('Chest',(0,-.13,1.27),(.18,.13,.14),FLESH,(R(35),0,0))
    for i in range(4):
        for k in(1,-1): ctube('Rib',[(.03*k,-.24,1.33-.055*i),(.13*k,-.22,1.31-.055*i),(.17*k,-.12,1.29-.055*i)],.011,FLESH)
    lb('Hunch',(0,.02,1.38),(.2,.15,.12),FLESH,(R(35),0,0))
    for i in range(6): lb('Spine nub',(0,.12-.035*i,1.44-.08*i),(.025,.022,.02),FLESH,seg=8,rings=5)
    # ice crust growing over the left shoulder and back
    for i in range(9):
        a=V((-.2+q.uniform(-.06,.06),.05+q.uniform(-.08,.1),1.4+q.uniform(-.1,.06))); d=V((q.uniform(-.8,-.1),q.uniform(-.2,.8),q.uniform(.3,1))).normalized()
        shard('Ice spike',tuple(a-d*.03),tuple(a+d*q.uniform(.1,.22)),q.uniform(.025,.045),ICE,5)
    rock('Ice crust',(-.18,.02,1.38),(.13,.12,.09),ICE,3)
    # torn fur mantle over the shoulders, frozen stiff, icicles on its hem
    shell('Mantle',(0,-.02,1.36),(.3,.24,.17),LEATHER,lambda v:v.z<-.2 or (v.y<-.6 and abs(v.x)<.45),.02,16,10)
    for i in range(22):
        a=(i/22)*math.tau; ca=math.cos(a)
        if ca>.62: continue
        p=V((math.sin(a)*.3,-.02-ca*.24,1.36)); o=V((math.sin(a),-ca,0)); l=.12+.05*((i*.37)%1)
        cone('Fur',tuple(p-o*.03+V((0,0,.04))),tuple(p+o*l*.8+V((0,0,-l))),.04,DEADWOOD if i%2 else BARK,5)
        if i%3==0: icicle(tuple(p+o*.06+V((0,0,-.07))),.1+.05*(i%2),.012)
    for i in range(11): a=R(-90+18*i); cone('Collar fur',(math.sin(a)*.17,-.02-math.cos(a)*.11+.05,1.47),(math.sin(a)*.26,.0-math.cos(a)*.14+.12,1.56),.045,DEADWOOD if i%2 else BARK,5)
    for k in(1,-1): rg('Pelt',(.2*k,.08,1.4),.22,.6,LEATHER,30+k,(R(12),0,math.pi+R(20*k)),4,5,.4)
    rg('Mantle tail',(0,.2,1.3),.3,.55,LEATHER,9,(R(15),0,math.pi),4,5,.3)
    lathe('Belt rope','R',(0,-.01,.95),(0,-.01,.99),[(0,.155),(.5,.165),(1,.155)],STRING,12,.8)
    rg('Loin rag',(0,-.13,.96),.18,.3,CLOTH,4,(R(-10),0,0),3,3,.3)
    # head: hollow-cheeked, frost-white, hair and beard frozen into icicles, cold glowing eyes
    hc=(0,-.36,1.45); lathe('Neck','R',(0,-.2,1.4),(0,-.33,1.42),[(0,.05),(1,.045)],FLESH,8)
    head(hc,1.0,FLESH,.7,True,GHOST)
    for k in(1,-1): lb('Hollow cheek',(.055*k,-.445,1.415),(.025,.012,.03),DIRT,seg=8,rings=5)
    lb('Frostbitten nose',(0,-.47,1.44),(.018,.02,.022),OBSIDIAN,seg=8,rings=5)
    for i in range(7): x=-.045+.015*i; icicle((x,-.44,1.375),.06+.05*((i*.7)%1),.009,ICE,(0,-.01))
    for i in range(9):
        a=R(-110+27.5*i); icicle((math.sin(a)*.095,-.34+.07*math.cos(a)*-1+.05,1.5),.12+.07*((i*.37)%1),.016,ICE,(math.sin(a)*.03,.05))
    shell('Frozen hair',(0,-.35,1.47),(.1,.11,.115),ICE,lambda v:v.y<-.35 and v.z<.6,.015,14,9)
    lb('Frost cap',(0,-.35,1.55),(.07,.07,.03),SNOW,seg=10,rings=6)
    # arms: long, reaching, frostbitten black claws dripping icicles
    for x,sh,el,wr in((1,(.2,-.12,1.38),(.34,-.32,1.18),(.3,-.55,1.08)),(-1,(-.2,-.12,1.38),(-.32,-.2,1.06),(-.3,-.42,.92))):
        limb('Upper arm',sh,el,.055,.042,FLESH,10); limb('Forearm',el,wr,.042,.035,FLESH,10); lb('Elbow',el,(.045,.045,.045),FLESH,seg=8,rings=5)
        lb('Hand',wr,(.045,.05,.03),DIRT,seg=10,rings=6); lb('Frostbite',tuple(V(el).lerp(V(wr),.75)),(.045,.045,.06),DIRT,seg=8,rings=5)
        for t in(.25,.45): lathe('Wrap','R',tuple(V(el).lerp(V(wr),t-.04)),tuple(V(el).lerp(V(wr),t+.04)),[(0,.045),(.5,.05),(1,.044)],CLOTH,8)
        claw(wr,V(wr)-V(el),4,.07,.013,OBSIDIAN,.3,ICE)
        icicle(tuple(V(el)+V((0,0,-.04))),.11,.014); icicle(tuple(V(sh).lerp(V(el),.5)+V((0,0,-.04))),.08,.012)
        rg('Sleeve rag',tuple(V(sh).lerp(V(el),.3)),.12,.22,LEATHER,int(x+11),(0,0,0),3,3,.4)
    # frost on the ground where it stands
    for p_,sz in(((.2,-.1,1.42),.06),((-.05,.12,1.42),.08),((.25,-.4,1.15),.04)): lb('Frost',p_,(sz,sz,sz*.5),SNOW,seg=10,rings=6)
    # the ice-crust grows bigger: a jagged frozen growth bursting from the back
    for i in range(6):
        d=V((q.uniform(-.6,.3),q.uniform(.4,1),q.uniform(.4,1))).normalized(); a_=V((-.08,.1,1.36))
        shard('Back ice',tuple(a_),tuple(a_+d*q.uniform(.25,.38)),q.uniform(.04,.06),ICE,6)
    finish(KEY,H,.6,glows=[((0,-.55,1.5),2,(.4,.8,1))])

# =====================================================================================================
def crow(c,yaw=0,s=1.,wings=0.):
    """a carrion crow perched, facing -Y before yaw"""
    prev={o.name for o in bpy.data.objects}
    lb('Crow body',(0,.02,.06),(.05,.085,.05),OBSIDIAN,(R(-25),0,0),seg=10,rings=6); lb('Crow head',(0,-.06,.12),(.035,.04,.035),OBSIDIAN,seg=10,rings=6)
    cone('Beak',(0,-.09,.12),(0,-.15,.105),.014,DEADWOOD,5)
    for k in(1,-1): lb('Crow eye',(.022*k,-.08,.13),(.007,.006,.007),EYE,seg=6,rings=4)
    prism('Tail',[(-.03,0),(.03,0),(.045,.1),(-.045,.1)],.01,OBSIDIAN,(1,0,0),(0,.9,-.4),(0,.08,.05))
    for k in(1,-1):
        if wings: prism('Wing',[(0,0),(.17,.02),(.2,.07),(.12,.09),(0,.06)],.012,OBSIDIAN,(k,0,0),(0,.4,.9*wings),(.03*k,0,.08))
        else: lb('Wing',(.04*k,.03,.065),(.025,.08,.035),OBSIDIAN,(R(-20),0,0),seg=8,rings=5)
        ctube('Crow leg',[(.015*k,.0,.02),(.015*k,-.005,-.02)],.006,DEADWOOD)
    objs=grabbed(prev); xform(objs,Matrix.Translation(V(c))@Matrix.Rotation(R(yaw),4,'Z')@Matrix.Scale(s,4))

if KEY=='scarecrow':
    H=2.25; q=random.Random(31)
    # the post, driven into a mound of earth, with a crooked crossbar
    bx('Post',(0,.06,1.0),(.09,.09,2.0),WOOD,(R(-4),0,0),.015)
    for i in range(5): a=i*1.3; rock('Clod',(math.cos(a)*.14,.05+math.sin(a)*.12,.03),(.11,.09,.06),DIRT,60+i,smooth=True)
    for i in range(9): a=i*.7; cone('Stubble',(math.cos(a)*.22,.05+math.sin(a)*.2,0),(math.cos(a)*.26+.03,.05+math.sin(a)*.24,.14+.05*(i%2)),.012,HAY,4)
    bx('Crossbar',(0,.1,1.52),(1.2,.07,.07),WOOD,(0,R(4),0),.012)
    for x in(1,-1): tb('Lashing',[(.06*x,.03,1.57),(-.06*x,.03,1.47)],.012,STRING); tb('Lashing',[(.5*x,.06,1.56),(.5*x,.06,1.47),(.52*x,.14,1.5)],.01,STRING)
    # body: stuffed sack torso hung on the post, bound with rope, straw bursting from a split
    lb('Sack body',(0,-.03,1.22),(.22,.15,.3),SAND); lb('Sack belly',(0,-.06,1.0),(.2,.14,.16),SAND)
    for z in(1.38,1.05): lathe('Rope band','R',(0,-.03,z-.012),(0,-.03,z+.012),[(0,.215),(.5,.222),(1,.215)],LEATHER,12,.72)
    lb('Split',(.08,-.17,1.18),(.06,.03,.1),HOLE,seg=10,rings=6)
    for i in range(7): cone('Straw',(.08+q.uniform(-.03,.03),-.17,1.18+q.uniform(-.07,.07)),(.12+q.uniform(-.05,.08),-.27,1.12+q.uniform(-.1,.1)),.012,HAY,4)
    for i in range(10): cone('Straw',(q.uniform(-.12,.12),-.02+q.uniform(-.08,.08),.88),(q.uniform(-.2,.2),q.uniform(-.15,.1),.55+q.uniform(-.1,.1)),.016,HAY,4)
    # a rotten long coat, buttoned once, tails torn
    shell('Coat',(0,-.02,1.25),(.255,.185,.31),CLOTH,lambda v:v.z<-.95 or (v.y<-.55 and abs(v.x)<.2 and v.z>-.6),.02,16,10)
    for i in range(9): a=(i/9)*math.tau; rg('Coat tail',(math.sin(a)*.22,-.02-math.cos(a)*.15,.98),.17,.55+.15*(i%2),CLOTH,40+i,(R(-6),0,a+math.pi),3,5,.35)
    for z in(1.3,1.15): lb('Button',(0,-.19,z),(.02,.012,.02),BONE,seg=8,rings=5)
    bx('Patch',(-.11,-.2,1.28),(.11,.02,.12),ROBE,(R(-12),0,R(8)),.006); bx('Patch',(.15,.05,1.32),(.1,.02,.1),LEATHER,(0,0,R(-40)),.006)
    for i in range(4): bx('Patch stitch',(-.11+(-.055 if i<2 else .055),-.212,1.25+.06*(i%2)),(.008,.01,.03),STRING,bevel=.002)
    # head: a stuffed sack, stitched grin, two burnt eye holes that glow, a battered hat
    hz=1.72; lb('Sack head',(0,-.04,hz),(.14,.13,.16),SAND); lb('Sack neck tie',(0,-.04,hz-.14),(.08,.07,.035),STRING,seg=10,rings=6)
    for i in range(6): a=i/6*math.tau; cone('Neck straw',(math.cos(a)*.06,-.04+math.sin(a)*.05,hz-.15),(math.cos(a)*.14,-.04+math.sin(a)*.12,hz-.24),.014,HAY,4)
    for x in(1,-1): lb('Eye hole',(.055*x,-.16,hz+.03),(.035,.02,.03),HOLE,(0,0,R(15*x)),seg=10,rings=6); lb('Eye',(.055*x,-.172,hz+.03),(.02,.008,.016),FLAME,seg=6,rings=4)
    tb('Grin',[(-.09,-.15,hz-.06),(-.04,-.172,hz-.085),(.04,-.172,hz-.085),(.09,-.15,hz-.055)],.012,HOLE)
    for i in range(7): x=-.075+.025*i; bx('Stitch',(x,-.175,hz-.08+.01*abs(x)/.075),(.006,.01,.05),STRING,(0,R(-8),0),.002)
    for x in(1,-1): bx('Brow stitch',(.055*x,-.165,hz+.075),(.07,.01,.008),STRING,(0,R(-20*x),0),.002)
    for i in range(16):  # straw hair bursting out under the brim
        a=i/16*math.tau; d=V((math.cos(a),math.sin(a),0))
        if math.sin(a)<-.5: continue
        b0=V((0,-.04,hz+.06))+d*.11; cone('Straw hair',tuple(b0),tuple(b0+d*(.15+.05*(i%3))+V((0,0,-.12-.04*(i%2)))),.018,HAY,4)
    lathe('Hat brim','R',(0,-.03,hz+.09),(0,-.03,hz+.11),[(0,.3),(1,.29)],LEATHER,18)
    hb=[o for o in bpy.data.objects if o.name.startswith('Hat brim')][-1]
    for v in hb.data.vertices: a=math.atan2(v.co.y+.03,v.co.x); v.co.z+=.04*math.sin(a*2+.5)+.03*math.cos(a*3)
    lathe('Hat crown','R',(0,-.02,hz+.1),(.02,.03,hz+.3),[(0,.15),(.5,.13),(.85,.1),(1,.07)],LEATHER,14)
    lathe('Hat tip','R',(.02,.03,hz+.29),(.12,.12,hz+.38),[(0,.075),(.6,.05),(1,.015)],LEATHER,10)
    lathe('Hat band','R',(0,-.02,hz+.11),(0,-.02,hz+.15),[(0,.152),(1,.148)],ROBE,14)
    lb('Hat hole',(.1,-.1,hz+.22),(.04,.02,.035),HOLE,(0,0,R(30)),seg=8,rings=5)
    # left arm still tied along the crossbar, a twig claw; right arm torn free, swinging a rusty sickle
    lb('Shoulder',(-.22,-.02,1.48),(.1,.09,.09),CLOTH); limb('Sleeve',(-.22,0,1.48),(-.52,.03,1.5),.075,.06,CLOTH,10)
    rg('Sleeve tatter',(-.45,-.02,1.48),.12,.22,CLOTH,7,(0,0,0),3,3,.5)
    for i in range(5): a=R(-60+30*i); ctube('Twig finger',[(-.55,.03,1.5),(-.62,.03+.05*math.sin(a),1.5+.05*math.cos(a)),(-.68,-.02+.07*math.sin(a),1.48+.08*math.cos(a))],.012,DEADWOOD,[1,.7,.3])
    for i in range(5): cone('Cuff straw',(-.52,.03,1.5),(-.6+q.uniform(-.02,.02),.03+q.uniform(-.06,.06),1.38+q.uniform(-.03,.05)),.013,HAY,4)
    lb('Shoulder',(.22,-.03,1.46),(.1,.09,.09),CLOTH); limb('Sleeve',(.22,-.03,1.46),(.38,-.22,1.3),.075,.065,CLOTH,10); limb('Sleeve',(.38,-.22,1.3),(.42,-.42,1.42),.065,.055,CLOTH,10)
    rg('Sleeve tatter',(.4,-.3,1.34),.12,.2,CLOTH,8,(0,0,0),3,3,.5)
    for i in range(5): cone('Cuff straw',(.42,-.42,1.42),(.42+q.uniform(-.06,.06),-.5+q.uniform(-.03,.03),1.32+q.uniform(-.04,.06)),.013,HAY,4)
    tb('Torn rope',[(.5,.06,1.52),(.46,.0,1.4),(.47,-.03,1.3)],.01,STRING)
    for i in range(4): a=R(-30+20*i); ctube('Twig finger',[(.42,-.42,1.42),(.42+.04*math.sin(a),-.48,1.45),(.43+.05*math.sin(a),-.5,1.5)],.012,DEADWOOD,[1,.7,.3])
    tb('Sickle handle',[(.42,-.44,1.25),(.43,-.47,1.6)],.018,WOOD)
    sk=[(0,0),(.09,.03),(.22,.13),(.29,.3),(.25,.47),(.13,.57),(-.03,.58),(-.1,.55),(.04,.5),(.14,.42),(.19,.29),(.15,.16),(.06,.07),(-.01,.04)]
    prism('Sickle',sk,.014,RUST,(.94,-.34,0),(0,-.2,.98),(.43,-.47,1.58),.004)
    prism('Sickle edge',[(p_[0]+.012,p_[1]) for p_ in sk[7:11]]+[(sk[11][0]+.012,sk[11][1])],.016,STEEL,(.94,-.34,0),(0,-.2,.98),(.43,-.47,1.58),.003)
    # crows: one on the hat, one on the crossbar, one taking off
    crow((-.08,-.06,hz+.29),-160,1.0); crow((-.5,.1,1.555),20,1.1); crow((.35,.25,1.95),60,.95,1.0)
    finish(KEY,H,.75,glows=[((0,-.35,1.75),2,(1,.45,.15))])

# =====================================================================================================
if KEY=='rime_golem':
    H=2.35; q=random.Random(41)
    def chunk(c,sz,m,seed,sub=None): return rock('Chunk',c,sz,m,seed,sub=sub or (2 if max(sz)>.13 else 1))
    def stack(a,b,n,r0,r1,seed,ms=(STONE,ICE)):
        a,b=V(a),V(b)
        for i in range(n):
            t=i/(n-1); r=r0+(r1-r0)*t; chunk(tuple(a.lerp(b,t)),(r*q.uniform(.9,1.15),r*q.uniform(.9,1.1),r*q.uniform(.75,.95)),ms[(i+seed)%len(ms)],seed*10+i)
    # frost trail: a frozen sheet on the ground under and behind it, with rime spikes
    trail=lathe('Frost trail','R',(0,.3,0),(0,.3,.012),[(0,.0),(.1,.85),(1,.8)],ICE,40,1.0)
    for v in trail.data.vertices:
        if v.co.y>.3: v.co.y=.3+(v.co.y-.3)*2.6; v.co.x*=1-.45*min(1,(v.co.y-.3)/2.1)
        a=math.atan2(v.co.y-.3,v.co.x); k=1+.18*math.sin(a*5+1)+.1*math.sin(a*11)
        v.co.x*=k; v.co.y=.3+(v.co.y-.3)*k
    for i in range(22):
        a=i*2.4; r=.5+.6*((i*.37)%1); p_=(math.cos(a)*r*.9,.3+math.sin(a)*r*(1.6 if math.sin(a)>0 else 1),0)
        if i%2: shard('Rime spike',p_,(p_[0]*1.05,p_[1]+.03,.08+.07*((i*.61)%1)),.03,ICE,5)
        else: rock('Rime',p_,(.09,.07,.025),SNOW,80+i)
    # legs: short pillars of frozen boulders
    for x in(1,-1):
        stack((.3*x,.02,.62),(.33*x,-.02,.24),2,.24,.22,1+x)
        chunk((.33*x,-.08,.1),(.2,.25,.12),STONE,5+x)
        for f in range(3): shard('Toe ice',(.33*x+(f-1)*.08,-.22,.06),(.33*x+(f-1)*.1,-.34,.04),.04,ICE,5)
    # pelvis and the great barrel of a body, stone packed in ice
    chunk((0,.02,.85),(.4,.3,.2),STONE,11)
    chunk((0,0,1.35),(.62,.48,.48),STONE,12); chunk((.05,-.14,1.15),(.47,.36,.33),ICE,13); chunk((0,.18,1.58),(.6,.42,.36),STONE,14)
    for i in range(8):
        th=q.uniform(.3,1.6); ph=q.uniform(0,math.tau); c=V((0,0,1.4))+V((math.sin(th)*math.cos(ph)*.55,math.sin(th)*math.sin(ph)*.42,math.cos(th)*.42))
        chunk(tuple(c),(q.uniform(.12,.2),)*3,ICE if i%2 else STONE,20+i)
    # the frozen core glows through a crack in the chest
    prism('Core crack',[(0,0),(.06,.12),(.02,.2),(.08,.34),(.03,.46),(-.01,.46),(-.05,.33),(-.02,.2),(-.07,.1)],.1,GHOST,(1,0,0),(0,-.15,1),(0,-.4,1.12))
    lb('Core',(0,-.3,1.35),(.1,.06,.12),GHOST,seg=10,rings=6)
    for k in(1,-1): shard('Crack ice',(.12*k,-.4,1.2),(.2*k,-.5,1.52),.06,ICE,5)
    # ice spines growing from the back and shoulders
    for i in range(9):
        a_=V((q.uniform(-.35,.35),.25+q.uniform(0,.15),1.55+q.uniform(0,.25))); d=V((a_.x*1.5,q.uniform(.4,1),q.uniform(.5,1))).normalized()
        shard('Spine',tuple(a_),tuple(a_+d*q.uniform(.3,.5)),q.uniform(.05,.08),ICE,6)
    # small head sunk between the shoulders, a glowing slit
    chunk((0,-.18,1.85),(.17,.16,.15),STONE,31); chunk((0,-.12,1.95),(.18,.15,.08),SNOW,32)
    bx('Visor',(0,-.33,1.84),(.2,.03,.035),GHOST,(R(-8),0,0),.008)
    # arms: shoulders of huge boulders, forearms of ice, fists of frozen stone dragging low
    for x in(1,-1):
        chunk((.62*x,.05,1.68),(.28,.26,.24),STONE,40+x); chunk((.64*x,.05,1.86),(.2,.2,.1),SNOW,42+x)
        stack((.72*x,0,1.45),(.78*x,-.12,1.05),3,.17,.15,3+x,(ICE,STONE))
        stack((.78*x,-.15,.92),(.74*x,-.3,.62),2,.16,.22,4+x,(ICE,STONE))
        chunk((.74*x,-.32,.45),(.27,.25,.22),STONE,50+x); chunk((.74*x,-.45,.48),(.16,.12,.16),ICE,52+x)
        for i in range(4): shard('Knuckle ice',(.74*x+(i-1.5)*.09,-.45,.55),(.74*x+(i-1.5)*.11,-.62,.6),.035,ICE,5)
        for i in range(3): icicle((.75*x+(i-1)*.08,-.1,.98),.15+.05*i,.03)
    # snow drifts settled on top, icicles hanging off the chest and shoulders
    for p_,sz in(((-.2,.1,1.83),(.25,.2,.06)),((.22,.2,1.85),(.22,.18,.06)),((0,.3,1.75),(.3,.18,.05))): lb('Snow',p_,sz,SNOW,seg=12,rings=6)
    for x in(1,-1):
        for i in range(3): a_=V((.75*x,-.1+.05*i,1.25-.15*i)); shard('Arm ice',tuple(a_),tuple(a_+V((.25*x,.05,.12+.05*i))),.045,ICE,5)
    for i in range(9): x=-.4+.1*i; icicle((x,-.42+.06*abs(x),1.08),.12+.08*((i*.53)%1),.028)
    finish(KEY,H,1.0,glows=[((0,-.7,1.4),5,(.4,.8,1))])

# =====================================================================================================
if KEY=='tide_priestess':
    H=2.1; q=random.Random(51); SC=PINE; BELLY=SAND
    # a shallow pool of risen water around the coils
    pool=lathe('Pool','R',(0,.1,0),(0,.1,.006),[(0,0),(.1,.85),(1,.83)],OBSIDIAN,40)
    for v in pool.data.vertices: a=math.atan2(v.co.y-.1,v.co.x); k=1+.1*math.sin(a*3)+.04*math.sin(a*7); v.co.x*=k; v.co.y=.1+(v.co.y-.1)*k
    for i in range(2): r=.62+.2*i; tb('Ripple',[(math.cos(j/16*math.tau)*r*(1+.06*math.sin(j*1.7)),.1+math.sin(j/16*math.tau)*r,.016) for j in range(16)],.012,ICE,cyc=True)
    for i in range(7): a=i*2.3; lb('Glint',(math.cos(a)*(.6+.05*i),.1+math.sin(a)*(.55+.04*i),.014),(.03,.012,.004),GHOST,(0,0,a),seg=6,rings=3)
    # serpent body: rises from the coil into the torso; the tail spirals out behind
    P=[(0,-.12,.95),(0,-.14,.62),(.03,-.1,.34),(.22,-.08,.17)]
    for i in range(14):
        t=i/13; a=R(-50)+t*R(500); r=.5-.24*t; P.append((math.cos(a)*r*1.05,.12+math.sin(a)*r,.15-.09*t+.05*math.sin(t*9)*(1-t)))
    P.append((math.cos(a+.6)*.15+.05,.15+math.sin(a+.6)*.15+.1,.04))
    T=[1.05,1.08,1.1,1.05]+[1-.8*(i/13)**1.3 for i in range(14)]+[.1]
    tb('Serpent body',P,.17,SC,T)
    tb('Belly',[(p[0],p[1]-.03,p[2]-.03) for p in P[:5]],.14,BELLY,T[:5])
    # dorsal fin ridge along the coil, and pale belly plates showing where the body turns
    for i in range(4,len(P)-2):
        a_,b_=V(P[i]),V(P[i+1]); m_=a_.lerp(b_,.5); r=.16*T[i]
        cone('Dorsal spine',tuple(m_+V((0,0,r*.7))),tuple(m_+V((0,0,r*1.6))+(b_-a_).normalized()*r*.4),r*.25,BONE,4)
    for i in range(7): z=.3+.085*i; bx('Belly plate',(.01-.004*i,-.29+.006*i,z),(.17-.008*i,.03,.055),BELLY,(R(-4),0,0),.01)
    # robed upper body: layered sea-dark robes, a brass-and-shell collar
    lathe('Robe','R',(0,-.1,.9),(0,-.1,1.38),[(0,.26),(.2,.22),(.6,.19),(1,.14)],CLOTH,16,.8)
    for i in range(10): a=(i/10)*math.tau; rg('Robe hem',(math.sin(a)*.24,-.1-math.cos(a)*.19,1.0),.15,.26,CLOTH,60+i,(R(-10),0,a+math.pi),3,3,.4)
    rg('Front panel',(0,-.27,1.3),.12,.5,ROBE,3,(R(-12),0,0),3,5,.2)
    for i in range(4): lb('Panel shell',(0,-.3-.015*i,1.22-.11*i),(.025,.012,.022),BONE,seg=8,rings=5)
    lathe('Sash','R',(0,-.1,.97),(0,-.1,1.03),[(0,.23),(1,.22)],BRASS,16,.8)
    lb('Chest',(0,-.1,1.3),(.17,.12,.13),CLOTH)
    lathe('Collar','R',(0,-.1,1.38),(0,-.1,1.43),[(0,.2),(1,.15)],BRASS,16,.85)
    for i in range(9): a=R(-80+20*i); lb('Collar shell',(math.sin(a)*.18,-.1-math.cos(a)*.15,1.39),(.03,.03,.02),PLASTER,seg=8,rings=5)
    # head: long, eel-like, a fin crest instead of a hood, glowing eyes, kelp hanging like hair
    lathe('Neck','R',(0,-.1,1.4),(0,-.14,1.56),[(0,.07),(1,.06)],SC,10)
    lb('Skull',(0,-.16,1.63),(.085,.11,.08),SC,(R(-10),0,0)); lb('Snout',(0,-.27,1.6),(.06,.09,.05),SC,(R(-10),0,0))
    lb('Jaw',(0,-.25,1.565),(.055,.08,.025),BELLY,(R(-5),0,0),seg=10,rings=6); lb('Mouth',(0,-.31,1.575),(.04,.03,.008),HOLE,seg=8,rings=5)
    for k in(1,-1):
        lb('Eye',(.055*k,-.24,1.645),(.02,.025,.014),GHOST,(0,0,R(20*k)),seg=8,rings=5); lb('Brow',(.055*k,-.23,1.665),(.03,.04,.012),SC,(0,0,R(20*k)),seg=8,rings=5)
        lb('Nostril',(.02*k,-.355,1.615),(.008,.006,.006),HOLE,seg=6,rings=4)
        prism('Cheek fin',[(0,0),(.12,.03),(.2,.1),(.1,.07),(0,.05)],.008,TILE,(k,.4,0),(0,.3,1),(.07*k,-.14,1.58),.003)
    prism('Crest fin',[(0,0),(.06,.08),(.16,.11),(.27,.08),(.34,-.02),(.26,-.07),(.1,-.04)],.012,TILE,(0,1,-.15),(0,.15,1),(0,-.22,1.69),.003)
    for i in range(4): ctube('Crest ray',[(0,-.2+.07*i,1.7+.0),(0,-.17+.09*i,1.82+.03*min(i,2)-.04*max(0,i-2))],.008,BONE,[1,.3])
    for i in range(7):
        a=R(-90+30*i); s0=V((math.sin(a)*.07,-.12+.06*math.cos(a)*-1+.05,1.64))
        tb('Kelp hair',[tuple(s0),tuple(s0+V((math.sin(a)*.08,.08,-.12))),tuple(s0+V((math.sin(a)*.12,.12+.02*(i%3),-.35-.05*(i%2))))],.016,LEAF,[1,.8,.3])
    # left arm raised, palm up, water spiralling up out of the hand
    limb('Sleeve',(-.18,-.1,1.36),(-.38,-.22,1.32),.07,.06,CLOTH,10); limb('Forearm',(-.38,-.22,1.32),(-.42,-.35,1.55),.04,.032,SC,8)
    rg('Sleeve hang',(-.36,-.2,1.3),.14,.35,CLOTH,8,(0,0,R(-20)),3,4,.5)
    h=V((-.43,-.38,1.58)); lb('Hand',tuple(h),(.045,.05,.02),SC,seg=10,rings=6)
    for f in range(4): a=R(-40+27*f); limb('Finger',tuple(h),tuple(h+V((math.sin(a)*.07,-math.cos(a)*.06,.03))),.011,.007,SC,5)
    lathe('Waterspout','R',tuple(h+V((0,0,.01))),tuple(h+V((0,0,.34))),[(0,.025),(.3,.04),(.65,.075),(.9,.11),(1,.1)],ICE,12)
    for ph in(0,2.1,4.2):
        W=[tuple(h+V((math.cos(t*4+ph)*(.04+.1*t),math.sin(t*4+ph)*(.04+.1*t),.02+.34*t))) for t in [i/7 for i in range(8)]]
        tb('Water strand',W,.012,ICE,[.4,.8,1,1,1,.9,.7,.3])
    lb('Water orb',tuple(h+V((0,0,.34))),(.08,.08,.03),GHOST,seg=10,rings=6)
    for i in range(10): a=i*2.1; lb('Droplet',tuple(h+V((math.cos(a)*.17,math.sin(a)*.17,.1+.07*(i%5)))),(.018,.018,.024),GHOST if i%3==0 else ICE,seg=8,rings=5)
    # right hand on a driftwood staff crowned with a great conch, water rising from the pool around its foot
    limb('Sleeve',(.18,-.1,1.36),(.34,-.12,1.12),.07,.06,CLOTH,10); limb('Forearm',(.34,-.12,1.12),(.38,-.32,1.18),.04,.032,SC,8)
    rg('Sleeve hang',(.34,-.14,1.12),.14,.3,CLOTH,9,(0,0,R(20)),3,4,.5)
    lb('Hand',(.39,-.34,1.19),(.045,.04,.05),SC,seg=10,rings=6)
    tb('Staff',[(.4,-.36,.02),(.38,-.34,.7),(.4,-.36,1.3),(.37,-.33,1.82)],.026,DEADWOOD,[.8,1,1,.9])
    for i in range(3): ctube('Staff knot',[(.39,-.35,.5+.4*i),(.46,-.38,.56+.4*i)],.016,DEADWOOD,[1,.2])
    c0=V((.37,-.33,1.85))  # the conch: a cone spiral of shell, mouth glowing
    for i in range(7): t=i/6; lb('Conch whorl',tuple(c0+V((-.04*t,-.04*t,.03+.18*t))),(.11*(1-t*.75),.1*(1-t*.75),.06*(1-t*.6)),PLASTER if i%2 else BONE,(R(20),0,R(30*i)),seg=12,rings=6)
    for i in range(6): t=i/5; cone('Conch spike',tuple(c0+V((math.cos(i*1.3)*.09*(1-t*.6),math.sin(i*1.3)*.09*(1-t*.6)-.02,.05+.15*t))),tuple(c0+V((math.cos(i*1.3)*.15*(1-t*.6),math.sin(i*1.3)*.15*(1-t*.6)-.02,.1+.15*t))),.016,BONE,4)
    lb('Conch mouth',tuple(c0+V((.02,-.09,.0))),(.06,.025,.08),GHOST,(R(20),0,0),seg=10,rings=6)
    tb('Staff water',[(.4+math.cos(t*3)*.08,-.36+math.sin(t*3)*.08,.02+t*.32) for t in [i*.4 for i in range(7)]],.025,ICE,[1.2,1,.9,.8,.6,.4,.2])
    for i in range(3): lb('Barnacle',(.39+.02*math.cos(i),-.35+.02*math.sin(i),.2+.13*i),(.025,.025,.02),STONE,seg=8,rings=5)
    # barnacles and shells crusted on the coils
    for i in range(6): j=5+2*i; p_=V(P[j]); lb('Coil barnacle',tuple(p_+V((.02*(i%3-1),.0,.16*T[j]*.8))),(.03,.03,.022),STONE if i%2 else PLASTER,seg=8,rings=5)
    finish(KEY,H,.8,glows=[((-.43,-.45,1.75),3,(.3,.9,1)),((.37,-.5,1.85),3,(.3,1,.8))])
