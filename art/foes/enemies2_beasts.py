# enemy batch 2, beasts. usage: flock /tmp/blender.lock python3 enemies2_beasts.py <key> [hero] [game] [export]
# keys: boar mine_rat mine_rats jungle_stalker scarab scarabs hellhound tree_weaver burrower
import sys
KEY=sys.argv[1]
exec(open('/home/claude/v3/kit.py').read())
exec(open('/home/claude/v3/art/foes/common.py').read())
HAZE.update({'boar':(1,.6,.3),'mine_rat':(1,.6,.3),'mine_rats':(1,.6,.3),'jungle_stalker':(.4,.9,.35),'scarab':(1,.7,.3),'scarabs':(1,.7,.3),
             'hellhound':(1,.35,.06),'tree_weaver':(.45,.8,.6),'burrower':(1,.55,.25)})
V=Vector

# ---- helpers (rock/ctube copied from enemies1_creatures.py)
def rock(name,loc,size,m=STONE,seed=0,rot=(0,0,0),sub=1):
    o=ico(name,loc,size,m,sub,rot); q=random.Random(seed)
    for v in o.data.vertices: v.co*=q.uniform(.82,1.12)
    o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons)); return o
def ctube(name,pts,r,m,taper=None,seg=4):
    P=[V(p) for p in pts]; T=taper or [1]*len(P)
    for i in range(len(P)-1): lathe(name,'R',tuple(P[i]),tuple(P[i+1]),[(0,r*T[i]),(1,r*T[i+1])],m,seg)
def hairs(c,rad,n,ln,r,m,seed,up=.4,zmin=-.2,front=None,ms=None,lay=0):
    """bristles scattered over an ellipsoid, pointing out (and a bit up/back)"""
    q=random.Random(seed); c=V(c)
    for i in range(n):
        d=V((q.uniform(-1,1),q.uniform(-1,1),q.uniform(zmin,1))).normalized(); p=c+V((d.x*rad[0],d.y*rad[1],d.z*rad[2]))
        o=(d+V((0,.5,up))).normalized()
        if lay: o=(V((d.x*.3,1,d.z*.2-.15))+d*(1-lay)).normalized(); p=p+d*r*.3
        l=ln*q.uniform(.6,1.2)
        cone('Hair',tuple(p-o*l*.25),tuple(p+o*l),r*q.uniform(.7,1.2),(ms[i%len(ms)] if ms else m),4)
def ball(name,loc,size,m,rot=(0,0,0)): return lb(name,loc,size,m,rot,seg=8,rings=5)
def group(build,spots):
    """build one creature per spot (x,y,yaw,scale,seed): objects are built at the origin, then moved"""
    for x,y,yaw,s,seed in spots:
        before=set(bpy.data.objects); build(seed); upd()
        M=Matrix.Translation((x,y,0))@Matrix.Rotation(R(yaw),4,'Z')@Matrix.Scale(s,4)
        for o in [o for o in bpy.data.objects if o not in before and o.type in('MESH','CURVE')]: o.matrix_world=M@o.matrix_world
def leg4(top,mid,low,paw,r,hide,low_m=None,hoof=None,claws=BONE,nclaw=3):
    limb('Leg upper',top,mid,r*1.1,r*.6,hide,8); ball('Joint',mid,(r*.55,)*3,hide); limb('Leg lower',mid,low,r*.55,r*.38,low_m or hide,7)
    ball('Joint',low,(r*.4,)*3,low_m or hide); limb('Pastern',low,paw,r*.38,r*.34,low_m or hide,6)
    if hoof: lathe('Hoof','R',tuple(V(paw)+V((0,0,.04))),tuple(V(paw)+V((0,-.01,-.03))),[(0,r*.42),(1,r*.5)],hoof,7)
    else:
        ball('Paw',tuple(V(paw)+V((0,-.03,0))),(r*.55,r*.8,r*.35),low_m or hide)
        for c in range(nclaw): cc=c-(nclaw-1)/2; cone('Claw',tuple(V(paw)+V((cc*.025,-.07,0))),tuple(V(paw)+V((cc*.028,-.12,-.03))),.011,claws,4)

# =====================================================================================================
def boar():
    """big bristly feral boar, mid-charge: head down, tusks forward, mane up"""
    q=random.Random(4); HIDE=DEADWOOD; BR=OBSIDIAN; GRIZ=LEATHER
    # body: one long barrel, massive shoulder hump, smaller rump. top of the mane about waist high
    lathe('Torso','R',(0,.7,.56),(0,-.6,.62),[(0,.06),(.08,.17),(.25,.23),(.5,.26),(.72,.29),(.88,.27),(1,.16)],HIDE,14,1.12)
    lb('Shoulder hump',(0,-.28,.78),(.2,.3,.16),HIDE,(R(-8),0,0)); lb('Belly',(0,.05,.42),(.19,.3,.12),HIDE)
    for k in(1,-1):
        lb('Haunch',(.13*k,.46,.52),(.1,.18,.19),HIDE); lb('Shoulder',(.17*k,-.33,.55),(.1,.2,.2),HIDE)
        ball('Mud',(.19*k,-.1,.44),(.06,.22,.08),DIRT); ball('Mud',(.15*k,.4,.4),(.06,.12,.07),DIRT)
    # bristle mane down the spine: tall and black at the shoulders, grizzled tips
    for i in range(20):
        t=i/19; y=-.6+1.1*t; z=.9-.2*t*t-.06*max(0,.25-t)*4; h=(.2 if t<.4 else .12)*(1-.45*t)+.04
        for j in(-1,0,1):
            d=V((j*.5+q.uniform(-.15,.15),.8,1)).normalized(); cone('Mane',(j*.035,y,z-.04),(j*.035+d.x*h,y+d.y*h,z+d.z*h),.026,GRIZ if (i*3+j)%4==0 else BR,4)
    # coarse bristles lying back over the whole hide
    hairs((0,-.25,.64),(.25,.38,.27),105,.18,.045,BR,5,zmin=-.25,ms=[BR,BR,GRIZ,BR],lay=.7)
    hairs((0,.3,.6),(.21,.32,.24),62,.16,.04,BR,6,zmin=-.25,ms=[BR,GRIZ,BR],lay=.7)
    hairs((0,-.72,.62),(.13,.12,.1),25,.08,.025,BR,7,up=.1,zmin=0,ms=[BR,GRIZ])
    # head: long low wedge driven forward
    lathe('Head','R',(0,-.5,.66),(0,-.98,.4),[(0,.19),(.35,.16),(.7,.11),(1,.085)],HIDE,10,.85)
    lb('Brow',(0,-.62,.66),(.15,.12,.08),HIDE); lb('Cheek',(0,-.7,.5),(.15,.13,.1),HIDE)
    lathe('Snout disc','R',(0,-.97,.41),(0,-1.01,.39),[(0,.075),(1,.07)],SKIN,10)
    for k in(1,-1):
        ball('Nostril',(.028*k,-1.012,.39),(.016,.01,.02),HOLE)
        ball('Socket',(.1*k,-.72,.6),(.03,.025,.022),HOLE); ball('Eye',(.104*k,-.735,.6),(.015,.012,.012),EYE)
        prism('Ear',[(0,0),(.09,0),(.03,.16)],.015,BR,(k,0,0),(0,.65,.75),(.05*k,-.58,.75))
        # tusks: curving out of the lower jaw, up and back
        ctube('Tusk',[(.06*k,-.9,.34),(.12*k,-.98,.37),(.16*k,-1.0,.46),(.15*k,-.95,.56),(.12*k,-.9,.6)],.03,BONE,[1,.9,.7,.45,.12],5)
        ctube('Small tusk',[(.05*k,-.95,.4),(.08*k,-1.0,.44),(.08*k,-.99,.5)],.016,BONE,[1,.6,.15])
    lathe('Jaw','R',(0,-.62,.42),(0,-.93,.33),[(0,.11),(1,.06)],HIDE,8,.85)
    ball('Mouth',(0,-.9,.37),(.05,.06,.015),HOLE)
    for i in range(5): cone('Beard',(-.06+.03*i,-.74,.35),(-.06+.03*i+q.uniform(-.02,.02),-.72,.25),.02,BR,4)
    ctube('Scar',[(-.15,-.3,.78),(-.2,-.2,.66),(-.22,-.08,.56)],.01,ROBE); ctube('Scar',[(.08,-.66,.7),(.13,-.8,.6)],.008,ROBE)
    # legs: short and thick, galloping
    leg4((.15,-.33,.45),(.16,-.52,.32),(.15,-.62,.16),(.15,-.68,.08),.09,HIDE,DIRT,OBSIDIAN)
    leg4((-.15,-.3,.45),(-.15,-.2,.26),(-.15,-.24,.12),(-.15,-.22,.04),.09,HIDE,DIRT,OBSIDIAN)
    leg4((.14,.48,.48),(.15,.35,.3),(.15,.55,.16),(.15,.58,.04),.09,HIDE,DIRT,OBSIDIAN)
    leg4((-.14,.48,.48),(-.15,.6,.34),(-.15,.72,.18),(-.15,.82,.1),.09,HIDE,DIRT,OBSIDIAN)
    # tail: thin whip with a tuft, up in the charge
    ctube('Tail',[(0,.62,.68),(0,.7,.74),(.03,.74,.82)],.018,HIDE,[1,.7,.5])
    for i in range(4): cone('Tuft',(.03,.74,.82),(.03+q.uniform(-.05,.05),.78+q.uniform(0,.04),.9),.02,BR,4)
    # clods of dirt kicked up behind
    for i in range(6): rock('Clod',(q.uniform(-.25,.25),.85+q.uniform(0,.3),q.uniform(.02,.2)),(.035,.03,.03),DIRT,40+i)

if KEY=='boar':
    boar(); H=1.4
    finish(KEY,H,.65,glows=[((0,-1.1,.8),2,(1,.5,.25))])

# =====================================================================================================
def rat(seed=0):
    """tiny mangy mine rat: hunched, big yellow incisors, red eyes, bald tail"""
    q=random.Random(seed); FUR=DEADWOOD
    # hunched arched back
    lathe('Body','R',(0,.17,.06),(0,-.08,.09),[(0,.03),(.2,.07),(.5,.08),(.8,.065),(1,.04)],FUR,10,1.05)
    lb('Hunch',(0,.04,.12),(.055,.09,.04),FUR,seg=8,rings=5)
    ball('Mange',(.055,.02,.1),(.03,.05,.03),SKIN); ball('Mange',(-.045,.11,.09),(.025,.035,.025),SKIN)
    for i in range(12):
        t=i/11; x=q.uniform(-.035,.035); cone('Fur',(x,-.06+.2*t,.14-.035*t*t),(x*1.6,-.02+.21*t,.165-.04*t*t),.014,LEATHER if i%3==0 else FUR,4)
    lathe('Head','R',(0,-.07,.09),(0,-.21,.05),[(0,.05),(.5,.035),(1,.012)],FUR,8,.9)
    ball('Nose',(0,-.213,.05),(.011,.009,.009),SKIN)
    for k in(1,-1):
        ball('Eye',(.03*k,-.125,.095),(.007,.006,.006),EYE)
        lathe('Ear','R',(.03*k,-.09,.12),(.05*k,-.075,.155),[(0,.02),(1,.024)],SKIN,7,.4)
        bx('Incisor',(.006*k,-.2,.025),(.01,.008,.04),BONE,(R(-15),0,0),.002)
        for y,yy,zz in((-.07,-.1,.09),(.1,.13,.09)):
            ctube('Leg',[(.045*k,y,zz-.03),(.07*k,yy-.015,.035),(.065*k,yy-.035,.008)],.011,FUR,[1,.7,.5])
            for c in(-1,0,1): cone('Toe',(.065*k,yy-.035,.008),(.065*k+.01*c,yy-.055,.003),.004,SKIN,3)
        for w in(-1,1): cone('Whisker',(.02*k,-.195,.06),(.07*k,-.185+.02*w,.065+.01*w),.0015,STRING,3)
    ctube('Tail',[(0,.17,.06),(.03,.25,.08),(.0,.33,.07),(.05,.4,.04),(.03,.47,.02)],.013,SKIN,[1,.8,.6,.4,.2])

if KEY=='mine_rat':
    rat(); H=.45
    finish(KEY,H,.3,glows=[((0,-.3,.2),.3,(1,.5,.25))])
if KEY=='mine_rats':
    group(rat,[(0,0,0,1,1),(.32,-.15,-35,.9,2),(-.3,-.1,25,1.05,3),(.15,.35,10,.95,4),(-.2,.4,-50,.85,5),(.45,.25,-80,1,6),(-.5,.2,60,.9,7)])
    H=.6
    finish(KEY,H,.75,glows=[((0,-.5,.3),.5,(1,.5,.25))])

# =====================================================================================================
def stalker():
    """big lean jungle cat crouched to pounce: striped scarred hide, bony plates along the spine, pale dead eyes"""
    q=random.Random(21); HIDE=LEATHER; DARK=OBSIDIAN
    # long low body, belly near the ground, shoulders standing up out of the back
    A=V((0,.6,.4)); B=V((0,-.55,.43)); prof=[(0,.07),(.1,.15),(.3,.135),(.5,.125),(.7,.16),(.86,.18),(1,.1)]
    lathe('Torso','R',tuple(A),tuple(B),prof,HIDE,12)
    def rad(t):
        for (t0,r0),(t1,r1) in zip(prof,prof[1:]):
            if t0<=t<=t1: return r0+(r1-r0)*(t-t0)/(t1-t0)
    for i,t in enumerate((.14,.24,.34,.44,.54,.64,.74)):   # dark stripes wrapping over the back
        c=A.lerp(B,t); rr=rad(t)+.004; w=1.7-.25*(i%2)
        ctube('Stripe',[tuple(c+V((rr*math.sin(th),.025*math.sin(th*2)+.03*abs(th),rr*math.cos(th)))) for th in (-w,-w*.5,0,w*.5,w)],.022,DARK,[.3,1,1.1,1,.3])
    for k in(1,-1):
        lb('Shoulder blade',(.085*k,-.34,.52),(.05,.15,.08),HIDE,(R(-35),R(20*k),0),seg=10,rings=7)
        lb('Foreleg muscle',(.13*k,-.4,.36),(.07,.12,.12),HIDE,(R(20),0,0),seg=10,rings=7)
        lb('Haunch',(.11*k,.44,.42),(.08,.19,.14),HIDE,(R(-15),0,0),seg=10,rings=7)
        ctube('Haunch stripe',[(.17*k,.38,.52),(.2*k,.46,.44),(.18*k,.54,.36)],.02,DARK,[.3,1,.3])
        ctube('Haunch stripe',[(.16*k,.5,.55),(.2*k,.58,.46)],.018,DARK,[.3,.3])
        cone('Shoulder spur',(.09*k,-.38,.58),(.13*k,-.28,.68),.026,BONE,4)
    # bony ridge plates down the spine
    for i in range(11):
        t=i/10; p=A.lerp(B,1-t); z=p.z+rad(1-t)+.0
        cone('Spine plate',(0,p.y-.02,z-.03),(0,p.y+.05,z+.07-.03*t),.032,BONE,4)
    # neck low, head held level and forward between the shoulders
    limb('Neck',(0,-.5,.46),(0,-.72,.4),.11,.09,HIDE,9)
    lb('Skull',(0,-.8,.41),(.13,.12,.1),HIDE,seg=12,rings=8); lb('Brow',(0,-.86,.46),(.1,.06,.035),DARK,seg=10,rings=6)
    lb('Muzzle',(0,-.9,.37),(.075,.07,.055),HIDE,seg=10,rings=6); lb('Whisker pad',(0,-.93,.355),(.06,.04,.035),SKIN,seg=8,rings=5)
    ball('Nose',(0,-.965,.385),(.024,.014,.016),HOLE)
    lb('Jaw',(0,-.88,.31),(.065,.07,.03),HIDE,(R(15),0,0),seg=8,rings=5); ball('Mouth',(0,-.93,.33),(.045,.035,.014),HOLE)
    for k in(1,-1):
        cone('Fang',(.03*k,-.945,.36),(.03*k,-.95,.27),.014,BONE,4); cone('Low fang',(.026*k,-.93,.3),(.026*k,-.935,.35),.009,BONE,4)
        ball('Socket',(.06*k,-.905,.43),(.028,.018,.016),HOLE)
        prism('Ear',[(0,0),(.08,0),(.025,.11)],.014,HIDE,(k,0,0),(0,.8,.45),(.06*k,-.76,.49))
        lb('Cheek ruff',(.11*k,-.82,.38),(.06,.07,.07),HIDE,seg=8,rings=5)
        for i in range(3): cone('Ruff',(.13*k,-.8+.035*i,.38),(.2*k,-.74+.035*i,.37-.025*i),.028,HIDE,4)
        ctube('Face stripe',[(.03*k,-.89,.47),(.08*k,-.83,.47),(.12*k,-.76,.44)],.013,DARK,[.4,1,.3])
        ctube('Cheek stripe',[(.09*k,-.86,.38),(.14*k,-.8,.37)],.012,DARK,[.4,.3])
    ball('Eye',(.062,-.92,.43),(.02,.008,.011),GHOST); ball('Dead eye',(-.062,-.92,.43),(.02,.009,.012),BONE)
    ctube('Face scar',[(-.1,-.8,.5),(-.065,-.92,.45),(-.035,-.96,.39)],.009,ROBE)
    ctube('Scar',[(.15,-.35,.5),(.17,-.22,.43),(.15,-.1,.36)],.009,ROBE); ctube('Scar',[(-.1,.2,.52),(-.15,.34,.46)],.009,ROBE)
    # legs: front pair low with elbows out, claws spread; hind legs folded under, coiled to spring
    for k in(1,-1):
        leg4((.13*k,-.4,.36),(.22*k,-.36,.17),(.19*k,-.58,.07),(.18*k,-.66,.03),.105,HIDE,claws=BONE,nclaw=4)
        leg4((.13*k,.45,.38),(.19*k,.25,.16),(.18*k,.58,.1),(.17*k,.45,.03),.1,HIDE,claws=BONE,nclaw=4)
    # tail: long and low, the end curling up and lashing, with a bone barb
    ctube('Tail',[(0,.62,.42),(0,.82,.33),(.1,1.0,.22),(.22,1.12,.24),(.28,1.18,.38)],.04,HIDE,[1,.8,.65,.55,.4],6)
    for i in range(3): ctube('Tail band',[(.02+.08*i,.84+.11*i,.32-.04*i),(.04+.08*i,.88+.11*i,.3-.04*i)],.046-.006*i,DARK)
    cone('Tail barb',(.28,1.18,.38),(.3,1.2,.5),.025,BONE,4)

if KEY=='jungle_stalker':
    stalker(); H=1.3
    finish(KEY,H,.85,glows=[((.1,-1.1,.55),1.5,(.4,1,.6))],yaw=-58)

# =====================================================================================================
def scarab(seed=0):
    """fist-to-shin sized beetle: domed ridged shell, toothed spade head, hooked mandibles, digging legs"""
    q=random.Random(seed); C=V((0,.05,.07)); RX,RY,RZ=.1,.14,.085
    def on(x,y,up=.004):   # a point on the shell dome
        u=max(0,1-(x/RX)**2-((y-C.y)/RY)**2); return (x,y,C.z+RZ*math.sqrt(u)+up)
    lb('Belly',(0,.03,.05),(.085,.14,.04),OBSIDIAN,seg=10,rings=5)
    lb('Shell',tuple(C),(RX,RY,RZ),RUST,seg=14,rings=8)
    for x in(-.075,-.05,-.026,.026,.05,.075):   # raised ridges running down the shell
        ctube('Ridge',[on(x*.8,-.06,.0),on(x,.0,.0),on(x,.08,.0),on(x*.75,.15,.0)],.008,BRASS,[.5,1,1,.4],5)
    ctube('Seam',[on(0,-.08,.002),on(0,.03,.002),on(0,.17,.0)],.006,HOLE)
    lb('Thorax',(0,-.1,.08),(.08,.055,.05),RUST,seg=12,rings=6)
    ctube('Thorax rim',[(-.07,-.13,.07),(-.035,-.15,.09),(0,-.155,.095),(.035,-.15,.09),(.07,-.13,.07)],.007,BRASS)
    # head: flat toothed spade with a short horn
    prism('Head shield',[(-.05,0),(.05,0),(.055,-.035),(.035,-.045),(.018,-.036),(0,-.05),(-.018,-.036),(-.035,-.045),(-.055,-.035)],.014,OBSIDIAN,(1,0,0),(0,1,.2),(0,-.15,.065))
    cone('Horn',(0,-.17,.07),(0,-.2,.115),.011,OBSIDIAN,4)
    for k in(1,-1):
        ctube('Mandible',[(.025*k,-.18,.055),(.05*k,-.22,.05),(.02*k,-.25,.045)],.011,BONE,[1,.7,.15])
        ball('Eye',(.042*k,-.163,.075),(.005,.005,.005),EYE)
        for i,(y,sp,l) in enumerate(((-.1,-45,1.1),(.0,0,1),(.08,45,1.1))):   # short heavy digging legs
            a=V((.06*k,y,.05)); d=math.sin(R(sp)); kn=V((.12*k,y+d*.05,.075)); ft=V((.15*k*l,y+d*.1,.0))
            ctube('Leg',[tuple(a),tuple(kn)],.016,OBSIDIAN,[1,.8],5); ball('Knee',tuple(kn),(.014,.014,.014),OBSIDIAN); ctube('Shin',[tuple(kn),tuple(ft)],.014,OBSIDIAN,[.9,.35],5)
            for j in(.35,.65): cone('Spur',tuple(kn.lerp(ft,j)),tuple(kn.lerp(ft,j)+V((.015*k,-.008,.012))),.005,OBSIDIAN,3)

if KEY=='scarab':
    scarab(); H=.3
    finish(KEY,H,.25,glows=[((0,-.3,.2),.2,(1,.6,.3))])
if KEY=='scarabs':
    group(scarab,[(0,0,0,1.2,1),(.3,-.12,-30,1,2),(-.28,-.08,30,1.1,3),(.12,.3,15,.9,4),(-.2,.33,-45,1,5),(.42,.22,-70,.95,6),(-.48,.18,65,.85,7),(.0,-.35,5,.8,8)])
    H=.55
    finish(KEY,H,.7,glows=[((0,-.5,.3),.4,(1,.6,.3))])

# =====================================================================================================
def hellhound():
    """heavy horned demon hound: charred hide split by glowing cracks, smoking, mouth full of fire"""
    q=random.Random(31); HIDE=OBSIDIAN; CR=LAVA
    # body: deep barrel chest, thick neck, lower hindquarters
    A=V((0,.55,.62)); B=V((0,-.5,.74)); prof=[(0,.08),(.1,.17),(.35,.2),(.6,.25),(.8,.3),(.93,.27),(1,.14)]
    lathe('Torso','R',tuple(A),tuple(B),prof,HIDE,14)
    lb('Brisket',(0,-.42,.55),(.15,.18,.15),HIDE,seg=10,rings=7)
    for k in(1,-1):
        lb('Shoulder',(.16*k,-.36,.66),(.11,.2,.2),HIDE,seg=10,rings=7); lb('Haunch',(.13*k,.42,.58),(.1,.18,.17),HIDE,seg=10,rings=7)
    # charred crust plates and glowing cracks between them
    for i in range(22):
        th=q.uniform(-1.3,1.3); t=q.uniform(.1,.9); c=A.lerp(B,t); rr=.2+.08*t
        p=c+V((rr*math.sin(th),0,rr*math.cos(th)*.95)); rock('Crust',tuple(p),(.07,.08,.035),HIDE if i%3 else STONE,100+i,(0,th,q.uniform(0,3)))
    for i in range(9):
        t=.12+.09*i; c=A.lerp(B,t); rr=.215+.08*t; k=(-1)**i; th0=q.uniform(.2,.6)*k
        ctube('Ember crack',[tuple(c+V((rr*math.sin(th0+.45*j*k),.04*j*k-.03,rr*math.cos(th0+.45*j*k)))) for j in range(4)],.008,CR,[.3,1,.8,.2])
    for k in(1,-1):
        ctube('Ember crack',[(.2*k,-.42,.8),(.25*k,-.36,.66),(.24*k,-.3,.52)],.012,CR,[.3,1,.3])
        ctube('Ember crack',[(.2*k,.36,.68),(.22*k,.44,.58),(.19*k,.5,.48)],.011,CR,[.3,1,.3])
    # mane of jagged black spikes down the neck and spine
    for i in range(14):
        t=i/13; p=A.lerp(B,1-t*.95); z=p.z+.27-.12*t; h=.26*(1-.6*t)+.06
        for j in(-1,1):
            d=V((j*.55,.8,1)).normalized(); cone('Spike',(j*.05,p.y,z-.04),(j*.05+d.x*h,p.y+d.y*h,z+d.z*h),.035,HIDE,4)
        if i%3==0: cone('Ember spike',(0,p.y,z-.02),(0,p.y+.08,z+h*.6),.02,CR,4)
    # head: broad heavy skull, jaws open on a fire-filled mouth, two thick swept horns
    limb('Neck',(0,-.5,.8),(0,-.72,.72),.17,.13,HIDE,10)
    lb('Skull',(0,-.8,.74),(.15,.15,.12),HIDE,seg=12,rings=8); lb('Brow',(0,-.86,.8),(.14,.07,.05),HIDE,seg=10,rings=6)
    lathe('Muzzle','R',(0,-.86,.72),(0,-1.06,.66),[(0,.1),(.7,.075),(1,.05)],HIDE,9,.85)
    lathe('Jaw','R',(0,-.82,.62),(0,-1.02,.5),[(0,.09),(1,.05)],HIDE,9,.8)
    lb('Mouth fire',(0,-.95,.6),(.06,.1,.035),FLAME,(R(-15),0,0),seg=10,rings=6)
    for k in(1,-1):
        cone('Fang',(.04*k,-1.02,.67),(.04*k,-1.03,.57),.016,BONE,4); cone('Low fang',(.035*k,-.99,.52),(.035*k,-1.0,.6),.013,BONE,4)
        for i in range(3): cone('Tooth',(.06*k,-.95+.045*i,.67),(.06*k,-.95+.045*i,.62),.009,BONE,4)
        ball('Socket',(.075*k,-.92,.79),(.032,.022,.02),HOLE); ball('Eye',(.078*k,-.935,.79),(.02,.01,.012),LAVA)
        hp=[(.08*k,-.84,.84),(.16*k,-.8,.98),(.26*k,-.72,1.08),(.33*k,-.8,1.18),(.33*k,-.94,1.22)]
        tb('Horn',hp,.055,BONE,[1,.85,.62,.4,.08])
        prism('Ear',[(0,0),(.07,0),(.02,.13)],.015,HIDE,(k,0,0),(0,.8,.5),(.11*k,-.74,.84))
    ball('Nose',(0,-1.07,.68),(.03,.018,.022),HOLE)
    # legs: thick, heavy claws, braced and ready to lunge
    leg4((.17*k if False else .17,-.38,.55),(.2,-.52,.32),(.19,-.6,.12),(.2,-.66,.03),.13,HIDE,claws=OBSIDIAN,nclaw=4)
    leg4((-.17,-.38,.55),(-.22,-.3,.32),(-.21,-.42,.12),(-.22,-.46,.03),.13,HIDE,claws=OBSIDIAN,nclaw=4)
    leg4((.14,.45,.52),(.16,.3,.32),(.16,.52,.14),(.16,.5,.03),.12,HIDE,claws=OBSIDIAN,nclaw=4)
    leg4((-.14,.45,.52),(-.17,.34,.3),(-.17,.62,.15),(-.17,.68,.03),.12,HIDE,claws=OBSIDIAN,nclaw=4)
    for p in((.2,-.6,.14),(-.21,-.4,.14),(.16,.52,.16),(-.17,.62,.17)): ball('Ember knee',p,(.035,.035,.035),CR)
    # tail: thick, low, spiked, burning at the tip
    ctube('Tail',[(0,.6,.66),(0,.78,.6),(.06,.95,.48),(.12,1.08,.42)],.06,HIDE,[1,.8,.6,.35],6)
    for i in range(3): cone('Tail spike',(.03*i,.75+.11*i,.64-.06*i),(.03*i+.02,.8+.11*i,.74-.06*i),.025,HIDE,4)
    lb('Tail fire',(.14,1.12,.44),(.05,.07,.05),FLAME,seg=8,rings=5)
    # smouldering: embers drifting up off the back (the smoke itself is left to the game's particles)
    for i in range(12): ball('Ember',(q.uniform(-.3,.3),q.uniform(-.6,.6),q.uniform(.95,1.6)),(.012,.012,.012),FLAME)

if KEY=='hellhound':
    hellhound(); H=1.5
    finish(KEY,H,.75,glows=[((0,-1.1,.7),4,(1,.4,.1)),((0,0,1.1),3,(1,.35,.08))])

# =====================================================================================================
def weaver():
    """big grim hairy spider perched on a broken stump, abdomen up, spinnerets raised to shoot web"""
    q=random.Random(41); HIDE=OBSIDIAN; FUR=LEATHER
    # the broken stump it clings to
    lathe('Stump','R',(0,.05,0),(0,.05,.62),[(0,.36),(.15,.27),(.6,.23),(1,.22)],DEADWOOD,12)
    for i in range(7): a=i/7*math.tau+.3; cone('Splinter',(math.sin(a)*.18,.05+math.cos(a)*.18,.58),(math.sin(a)*.22,.05+math.cos(a)*.22,.7+.12*q.random()),.07,DEADWOOD,4)
    for i in range(5): a=i/5*math.tau+.6; tb('Root',[(math.sin(a)*.22,.05+math.cos(a)*.22,.15),(math.sin(a)*.4,.05+math.cos(a)*.4,.05),(math.sin(a)*.6,.05+math.cos(a)*.6,.0)],.07,DEADWOOD,[1,.6,.2])
    for i in range(4): a=i*1.6; ctube('Bark strip',[(math.sin(a)*.24,.05+math.cos(a)*.24,.1),(math.sin(a)*.235,.05+math.cos(a)*.235,.5)],.03,BARK,[1,.8],4)
    # body: cephalothorax low on the stump, big abdomen raised up behind
    lb('Thorax',(0,-.12,.74),(.2,.24,.13),HIDE,seg=12,rings=8)
    lb('Waist',(0,.12,.78),(.08,.08,.07),HIDE,seg=8,rings=5)
    AB=V((0,.38,1.05)); lb('Abdomen',tuple(AB),(.3,.38,.3),HIDE,(R(-35),0,0),seg=14,rings=9)
    # bone-white marking on the abdomen, like a grinning skull
    for k in(1,-1): lb('Mark',(.1*k,.3,1.31),(.08,.1,.035),BONE,(R(-30),0,R(15*k)),seg=8,rings=5); ball('Mark hole',(.1*k,.29,1.335),(.04,.05,.02),HOLE)
    lb('Mark',(0,.47,1.3),(.07,.14,.04),BONE,(R(-50),0,0),seg=8,rings=5)
    for i in range(5): bx('Mark tooth',(-.08+.04*i,.16,1.25),(.022,.014,.05),BONE,(R(-25),0,0),.004)
    # spinnerets on the raised tip, web strands shooting up and forward
    for k in(-1,0,1): cone('Spinneret',(.04*k,.62,1.25),(.06*k,.72,1.42),.035,FUR,5)
    for k in(-1,1): cone('Spinneret',(.05*k,.6,1.22),(.09*k,.74,1.4),.045,FUR,5); cone('Spinneret tip',(.08*k,.71,1.36),(.1*k,.77,1.46),.02,BONE,4)
    for k in(-1,1): tb('Silk',[(.1*k,.77,1.46),(.14*k,.86,1.3),(.18*k,.82,.9),(.2*k,.6,.5)],.008,STRING,[1,1,1,1])
    lb('Silk bead',(0,.78,1.46),(.05,.05,.05),STRING,seg=8,rings=5)
    # hair over the abdomen and thorax
    hairs(tuple(AB),(.29,.37,.29),90,.07,.016,FUR,4,up=0,zmin=-.4,ms=[FUR,FUR,HIDE])
    hairs((0,-.12,.76),(.19,.23,.12),30,.05,.013,FUR,5,up=.2,zmin=0)
    # head: cluster of eyes, chelicerae with long fangs, palps
    lb('Head',(0,-.36,.74),(.13,.09,.09),HIDE,seg=10,rings=6)
    for i,(x,z,r) in enumerate(((.035,.81,.022),(-.035,.81,.022),(.075,.79,.014),(-.075,.79,.014),(.06,.83,.012),(-.06,.83,.012),(.1,.77,.01),(-.1,.77,.01))):
        ball('Eye',(x,-.43+abs(x)*.25,z),(r,r,r),EYE)
    for k in(1,-1):
        lb('Chelicera',(.045*k,-.45,.66),(.045,.05,.08),FUR,(R(-25),0,0),seg=8,rings=5)
        ctube('Fang',[(.045*k,-.48,.6),(.04*k,-.53,.54),(.015*k,-.52,.5)],.018,BONE,[1,.6,.1],5)
        ctube('Palp',[(.08*k,-.4,.7),(.15*k,-.5,.72),(.14*k,-.6,.64),(.12*k,-.64,.56)],.022,HIDE,[1,.9,.8,.5],5)
    # eight long legs: front pairs reach forward over the stump edge, back pairs grip down the stump to the ground
    LEGS=[(-.25,(.55,-.8,1.05),(.75,-1.0,.0)),(-.15,(.65,-.4,1.1),(.95,-.55,.0)),(-.03,(.65,.1,1.05),(.95,.3,.0)),(.07,(.5,.45,1.0),(.75,.85,.0))]
    for k in(1,-1):
        for i,(y,kn,ft) in enumerate(LEGS):
            a=V((.15*k,y,.72)); K=V((kn[0]*k,kn[1],kn[2])); F=V((ft[0]*k,ft[1],ft[2])); M=K.lerp(F,.45)+V((.06*k,0,.08))
            limb('Femur',tuple(a),tuple(K),.055,.045,HIDE,7); ball('Knee',tuple(K),(.05,.05,.05),FUR)
            limb('Tibia',tuple(K),tuple(M),.045,.033,HIDE,6); ball('Joint',tuple(M),(.035,.035,.035),FUR); limb('Tarsus',tuple(M),tuple(F),.03,.012,HIDE,5)
            for j in range(3): lathe('Band','R',tuple(a.lerp(K,.3+.2*j)),tuple(a.lerp(K,.35+.2*j)),[(0,.057),(1,.055)],BONE if j==1 else FUR,7)
            lathe('Band','R',tuple(K.lerp(M,.5)),tuple(K.lerp(M,.56)),[(0,.043),(1,.042)],BONE,6)
            for j in range(7):   # leg hair
                t=q.random(); seg_=(a,K) if j<4 else (K,M); p=seg_[0].lerp(seg_[1],t); d=V((k*q.uniform(.3,1),q.uniform(-.5,.5),1)).normalized()
                cone('Leg hair',tuple(p),tuple(p+d*.06),.01,FUR,3)
    # webbing draped from the stump to the ground
    for i in range(9):
        a=i/9*math.tau; p0=V((math.sin(a)*.24,.05+math.cos(a)*.24,.5+.1*q.random())); p1=V((math.sin(a+.3)*.85,.05+math.cos(a+.3)*.85,0))
        ctube('Web',[tuple(p0),tuple(p0.lerp(p1,.5)+V((0,0,-.08))),tuple(p1)],.005,STRING,[1,1,1])
    for i in range(3): ctube('Web',[(.24*math.sin(i*2),.05+.24*math.cos(i*2),.45),(.24*math.sin(i*2+1),.05+.24*math.cos(i*2+1),.3)],.005,STRING)
    for i in range(3): ball('Cocoon',(.3*math.sin(i*2.2+1),.05+.3*math.cos(i*2.2+1),.06),(.07,.11,.06),STRING)

if KEY=='tree_weaver':
    weaver(); H=1.8
    finish(KEY,H,1.05,glows=[((0,-.7,1.0),2,(1,.4,.2))])

# =====================================================================================================
def burrower():
    """giant armoured worm erupting from the ground: ring maw full of teeth, segment plates, broken earth"""
    q=random.Random(51)
    # broken ground: mound, cracked slabs tipped up around the hole, rocks
    lathe('Mound','R',(0,.1,-.05),(0,.1,.22),[(0,1.05),(.45,.8),(.85,.5),(1,.42)],DIRT,16)
    lathe('Hole','R',(0,.1,.2),(0,.1,.23),[(0,.45),(1,.42)],HOLE,16)
    for i in range(12):   # slabs of broken floor tipped up around the hole
        a=i/12*math.tau+q.uniform(-.2,.2); r=q.uniform(.5,.75); p=(math.sin(a)*r,.1+math.cos(a)*r,.2)
        o=rock('Slab',p,(q.uniform(.14,.22),q.uniform(.08,.13),.045),STONE if i%3 else OBSIDIAN,400+i); o.rotation_euler=(0,R(q.uniform(25,50)),-a+math.pi/2)
    for i in range(14):
        a=q.uniform(0,math.tau); r=q.uniform(.9,1.4); rock('Rubble',(math.sin(a)*r,.1+math.cos(a)*r,.03),(q.uniform(.04,.1),)*3,STONE if i%3 else DIRT,200+i)
    # body path: rises out of the hole, arches, head thrusting forward and down at the player
    P=[V((0,.3,-.1)),V((0,.32,.4)),V((0,.25,.85)),V((0,.08,1.22)),V((0,-.2,1.42)),V((0,-.5,1.5)),V((0,-.72,1.58))]
    def at(t):
        n=len(P)-1; i=min(n-1,int(t*n)); u=t*n-i
        p0=P[max(0,i-1)];p1=P[i];p2=P[i+1];p3=P[min(n,i+2)]
        return .5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3)
    N=14; rads=[.4-.006*i for i in range(N+1)]
    for i in range(N):
        a=at(i/N); b=at((i+1)/N); r=rads[i]; d=(b-a).normalized(); s_=d.cross(V((1,0,0))).normalized(); bk=-s_*r*.1   # bk: towards the back
        lathe('Flesh','R',tuple(a),tuple(b),[(0,r*.86),(.5,r*.9),(1,r*.86)],SKIN,12)
        lathe('Plate','R',tuple(a.lerp(b,.1)+bk),tuple(a.lerp(b,.92)+bk),[(0,r*.86),(.25,r*.96),(.8,r*.98),(1,r*.9)],OBSIDIAN if i%3 else RUST,12,1)
        for k in(1,-1):   # spines on the back of each plate, a little to each side
            c=a.lerp(b,.6); o=(V((.45*k,0,0))+(-s_)).normalized()
            cone('Plate spine',tuple(c+o*r*.95),tuple(c+o*(r*1.3)+d*.06),.035,BONE,4)
    for i in range(10):   # dirt clinging to the lower body, falling clods
        t=q.uniform(0,.35); p=at(t); a=q.uniform(0,math.tau); r=rads[0]
        ball('Clinging dirt',tuple(p+V((math.sin(a)*r,math.cos(a)*r*.6,0))),(.08,.08,.06),DIRT)
    for i in range(7): rock('Falling clod',(q.uniform(-.45,.45),q.uniform(-.1,.5),q.uniform(.35,1.0)),(.045,.045,.04),DIRT,300+i)
    # the maw: thick lip ring on the head end, three rings of teeth pointing in, dark throat
    E=at(1.0); D=(at(1.0)-at(.9)).normalized(); rr=rads[-1]
    lathe('Lip','R',tuple(E-D*.08),tuple(E+D*.06),[(0,rr*.95),(.5,rr*1.08),(1,rr*.85)],SKIN,14)
    lathe('Throat','R',tuple(E+D*.02),tuple(E+D*.065),[(0,rr*.72),(1,rr*.7)],HOLE,14)
    Q=D.to_track_quat('Z','Y').to_matrix()
    for ring,(rk,n,ln) in enumerate(((.82,14,.16),(.6,11,.13),(.38,8,.1))):
        for j in range(n):
            w=j/n*math.tau+ring*.3; o=Q@V((math.cos(w),math.sin(w),0)); base_=E+D*(.06-.05*ring)+o*rr*rk
            cone('Tooth',tuple(base_),tuple(base_-o*ln+D*.05),.03-.005*ring,BONE,4)
    for k in range(4):   # four hooked mandible-flaps around the maw
        w=k/4*math.tau+.78; o=Q@V((math.cos(w),math.sin(w),0)); b0=E+o*rr*.95
        ctube('Hook',[tuple(b0-D*.05),tuple(b0+o*.14+D*.12),tuple(b0+o*.1+D*.28),tuple(b0-o*.02+D*.33)],.04,OBSIDIAN,[1,.8,.5,.1],5)
    for k in(1,-1):   # slime strings from the lip
        b0=E+Q@V((.2*k,-.25,0)); tb('Drool',[tuple(b0),tuple(b0+V((.01*k,0,-.2))),tuple(b0+V((0,.02,-.4)))],.014,MOSS,[1,.6,.15])

if KEY=='burrower':
    burrower(); H=1.8
    finish(KEY,H,1.15,glows=[((0,-1.2,1.4),3,(1,.5,.25))])
