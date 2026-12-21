# enemy batch 1, creatures. usage: flock /tmp/blender.lock python3 enemies1_creatures.py <key> [hero] [game] [export]
# keys: shardling shardling_small geode geode_closed bloater hound mire_hound
import sys
KEY=sys.argv[1]
exec(open('/home/claude/v3/kit.py').read())
exec(open('/home/claude/v3/art/foes/common.py').read())
HAZE.update({'shardling':(.6,.35,1),'shardling_small':(.6,.35,1),'geode':(.6,.35,1),'geode_closed':(.6,.35,1),'bloater':(.4,.9,.3),'hound':(1,.55,.25),'mire_hound':(.2,.8,.55)})
V=Vector

def rock(name,loc,size,m=STONE,seed=0,rot=(0,0,0),sub=1):
    """lumpy faceted rock: an ico sphere with its points pushed about"""
    o=ico(name,loc,size,m,sub,rot); q=random.Random(seed)
    for v in o.data.vertices: v.co*=q.uniform(.82,1.12)
    o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons)); return o
def shard(name,a,b,r,m=CRYSTAL,seg=5):
    """a crystal: six-sided column with a pointed tip"""
    return lathe(name,'R',a,b,[(0,r*.7),(.08,r),(.62,r*.95),(1,0)],m,seg)
def ctube(name,pts,r,m,taper=None):
    """cheap tube: one 4-sided cone per stretch, for veins, slime and weeds"""
    P=[V(p) for p in pts]; T=taper or [1]*len(P)
    for i in range(len(P)-1): lathe(name,'R',tuple(P[i]),tuple(P[i+1]),[(0,r*T[i]),(1,r*T[i+1])],m,4)
def cluster(c,n,ln,r,seed,up=(0,0,1),spread=.55,m=CRYSTAL):
    q=random.Random(seed); c=V(c); u=V(up).normalized()
    for i in range(n):
        d=(u+V((q.uniform(-1,1),q.uniform(-1,1),q.uniform(-1,1)))*spread).normalized(); l=ln*q.uniform(.5,1.1)
        shard('Crystal',tuple(c-d*l*.15),tuple(c+d*l),r*q.uniform(.6,1.1),m,q.choice((5,6)))

# =====================================================================================================
def shardling(s=1.0,seed=1):
    """low six-legged crystal crawler; a seam of light runs down its back where it will split in two"""
    P=lambda x,y,z:(x*s,y*s,z*s)
    q=random.Random(seed)
    # body: two rock halves with a dark gap between them, the left and right half of a split stone
    for k in(1,-1):
        rock('Half',P(.15*k,.02,.36),(.19*s,.34*s,.17*s),STONE,seed+k,(0,R(10*k),0),2)
        rock('Half rear',P(.12*k,.33,.33),(.14*s,.2*s,.13*s),STONE,seed+3+k,(R(-10),R(6*k),0),2)
        rock('Flank',P(.24*k,-.06,.28),(.11*s,.2*s,.1*s),OBSIDIAN,seed+6+k)
        for i in range(5):   # loose plates on each half, like flaked stone
            y=-.25+.14*i; rock('Plate',P(.17*k+q.uniform(-.03,.03),y,.47+.03*math.sin(i)),(.08*s,.07*s,.035*s),STONE if i%2 else OBSIDIAN,seed+60+i+10*k,(R(q.uniform(-15,15)),R(25*k),0))
    for k in(1,-1):   # light seeping out of cracks in each half
        ctube('Crack glow',[P(.05*k,-.2,.5),P(.2*k,-.15,.47),P(.28*k,-.05,.4),P(.32*k,.05,.33)],.012*s,CRYSTAL,[1,.9,.7,.3])
        ctube('Crack glow',[P(.06*k,.2,.47),P(.2*k,.28,.42),P(.25*k,.38,.33)],.01*s,CRYSTAL,[1,.7,.3])
    lb('Gap',P(0,.05,.38),(.05*s,.4*s,.12*s),HOLE,seg=8,rings=6)
    # the split line: a glowing crack down the spine
    prism('Split',[(-.02,0),(.03,.12),(-.01,.25),(.025,.4),(0,.55),(.02,.68),(.0,.75),(-.02,.68),(-.03,.55),(-.015,.4),(-.04,.25),(-.02,.12),(-.05,0)],.04*s,CRYSTAL,(0,0,1),(0,1,0),P(0,-.3,.47),.002)
    # crystals grown through the back: one big cluster per half and small ones scattered, leaning out
    for k in(1,-1):
        cluster(P(.16*k,-.08,.48),4,.3*s,.045*s,seed+30+k,(.45*k,-.1,1),.35)
        cluster(P(.14*k,.3,.42),3,.18*s,.035*s,seed+33+k,(.6*k,.4,1),.4)
        cluster(P(.27*k,.12,.36),2,.12*s,.03*s,seed+36+k,(1*k,0,.5),.3)
    # head: low wedge of rock, crystal mandibles, three eyes
    rock('Head',P(0,-.42,.3),(.17*s,.14*s,.1*s),STONE,seed+40,sub=2)
    rock('Brow',P(0,-.47,.37),(.14*s,.08*s,.05*s),OBSIDIAN,seed+41)
    for k in(1,-1):
        shard('Mandible',P(.09*k,-.49,.26),P(.04*k,-.7,.2),.035*s,CRYSTAL,5)
        shard('Mandible spur',P(.1*k,-.52,.27),P(.16*k,-.62,.22),.02*s,CRYSTAL,5)
        lb('Eye',P(.065*k,-.545,.33),(.022*s,.015*s,.018*s),EYE,seg=8,rings=5)
    lb('Eye',P(0,-.555,.35),(.018*s,.013*s,.015*s),EYE,seg=8,rings=5); lb('Maw',P(0,-.54,.25),(.06*s,.02*s,.025*s),HOLE,seg=8,rings=5)
    # six legs: knees hiked above the body like a crab, built from chunks of stone
    for k in(1,-1):
        for i,(y,sp) in enumerate(((-.24,-35),(.05,-5),(.3,28))):
            a=V(P(.25*k,y,.3)); dy=math.sin(R(sp))
            kn=V(P(.5*k,y+dy*.22,.52)); ft=V(P(.68*k,y+dy*.4,.0))
            limb('Leg',tuple(a),tuple(kn),.06*s,.05*s,OBSIDIAN,5); rock('Thigh plate',tuple(a.lerp(kn,.5)+V((0,0,.04*s))),(.07*s,.06*s,.05*s),STONE,seed+70+i+5*k)
            rock('Knee',tuple(kn),(.065*s,.06*s,.06*s),STONE,seed+80+i+5*k)
            limb('Shin',tuple(kn),tuple(ft.lerp(kn,.3)),.045*s,.03*s,OBSIDIAN,5)
            rock('Shin plate',tuple(kn.lerp(ft,.3)),(.045*s,.045*s,.07*s),STONE,seed+90+i+5*k)
            shard('Foot',tuple(ft.lerp(kn,.32)),tuple(ft),.032*s,CRYSTAL,5)
            shard('Knee spur',tuple(kn),tuple(kn+V((.06*k,.05,.12))*s),.025*s,CRYSTAL,5)
    # tail stub of stacked stones
    for i in range(3): rock('Tail',P(0,.52+.1*i,.3-.06*i),(.09*s*(1-.2*i),)*3,STONE if i%2 else OBSIDIAN,seed+50+i)
    shard('Tail crystal',P(0,.72,.2),P(0,.88,.34),.04*s,CRYSTAL,5)
    # rubble it sheds
    for i in range(4): a=i*1.7+seed; rock('Rubble',P(.5*math.cos(a),.5*math.sin(a)+.1,.025),(.03*s,.03*s,.022*s),STONE,seed+100+i)

if KEY=='shardling':
    shardling(1.0); H=1.3
    finish(KEY,H,.75,glows=[((0,-.1,.75),4,(.6,.35,1))])
if KEY=='shardling_small':
    shardling(.5,seed=4); H=.6
    finish(KEY,H,.45,glows=[((0,-.05,.4),2,(.6,.35,1))])

# =====================================================================================================
def scale_plate(name,p,n,along,w,l,t,m,lift=12):
    """one armour scale: a bevelled slab at p, its outside facing n, long side along 'along', tipped up at the back edge"""
    n=V(n).normalized(); a=(V(along)-n*V(along).dot(n)).normalized(); x=a.cross(n)
    M=Matrix((x,a,n)).transposed()@Matrix.Rotation(R(lift),3,'X')
    if ROUND: o=lb(name,tuple(p),(w*.55,l*.62,t*.6),m,seg=8,rings=6); o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
    else: o=bx(name,tuple(p),(w,l,t),m,(0,0,0),.012)
    o.rotation_euler=M.to_euler(); return o
ROUND=True
def geode_body(theta=48):
    """pangolin-like crystal beast. its back armour splits along the spine and opens like a clam; theta = how far each half has swung out"""
    zc=.5; r=.44; q=random.Random(2)
    # under-body: dark leathery hide, with the crystal bed showing between the open shell halves
    lb('Belly',(0,.02,.42),(.34,.62,.3),DEADWOOD); lb('Chest',(0,-.42,.45),(.27,.26,.25),DEADWOOD)
    lb('Hollow',(0,.02,.62),(.27,.55,.1),OBSIDIAN)
    lb('Crystal bed',(0,.02,.66),(.2,.48,.05),CRYSTAL,seg=12,rings=6)
    for i in range(7):
        y=-.42+.14*i; cluster((q.uniform(-.06,.06),y,.66),4 if i%2 else 5,.48 if 1<i<5 else .3,.065,10+i,(0,.1,1),.5)
    # flying shards: the spray
    for i in range(7):
        a=i*2.3; d=V((math.cos(a)*.6,math.sin(a)*.5,1)).normalized(); p=V((0,.05,1.12))+d*(.1+.12*((i*7)%5)/4)+V((0,(i-3)*.09,0))
        shard('Spray',tuple(p),tuple(p+d*.13),.022,CRYSTAL,5)
    # the two shell halves: rows of overlapping scales on an arc, swung out about the hinge at the flank
    for k in(1,-1):
        th=R(theta)*k
        for b in range(7):
            y=-.46+.155*b; rr=r*(1-.25*abs(b-3)/3)
            h=V((k*rr,y,zc))
            for j,ph in enumerate((8,32,56,80)):
                pr=R(ph); p=V((k*rr*math.sin(pr),y,zc+rr*math.cos(pr)))-h
                p=V((p.x*math.cos(th)+p.z*math.sin(th),p.y,-p.x*math.sin(th)+p.z*math.cos(th)))+h
                be=k*pr+th; n=V((math.sin(be),0,math.cos(be)))
                jt=V((q.uniform(-.02,.02),q.uniform(-.02,.02),0))
                scale_plate('Scale',p+jt,n,(0,1,0),.27*(rr/r)+.05,.26,.07,STONE if (b+j)%3 else OBSIDIAN,18+q.uniform(-6,6))
                if j==0:   # crystal crust along the split edge of the shell, pointing in
                    shard('Edge crystal',tuple(p-n*.02),tuple(p-n*.08+V((-k*.12,0,.12))),.035,CRYSTAL,5)
                if j==1 and b%2: shard('Inner crystal',tuple(p-n*.04),tuple(p-n*.2+V((-k*.06,0,.06))),.035,CRYSTAL,5)
    # head: long low snout, armoured, small eyes, crystal teeth
    lb('Neck',(0,-.62,.42),(.16,.18,.15),DEADWOOD)
    for k in(1,-1):   # collar of scales over the shoulders
        for j,a in enumerate((20,55)): scale_plate('Collar scale',V((.2*k*math.sin(R(a))*1.6,-.55,.5+.12*math.cos(R(a)))),(k*math.sin(R(a)),-.4,math.cos(R(a))),(0,1,0),.22,.2,.06,OBSIDIAN if j else STONE,20)
    lb('Head',(0,-.78,.36),(.12,.16,.1),DEADWOOD,(R(15),0,0))
    lathe('Snout','R',(0,-.85,.34),(0,-1.08,.22),[(0,.09),(.6,.06),(1,.03)],DEADWOOD,10,.8)
    for i,(y,z,w) in enumerate(((-.62,.56,.24),(-.74,.48,.19),(-.86,.41,.14),(-.97,.33,.09))):
        scale_plate('Head scale',(0,y,z),(0,-.35,1),(0,1,0),w,.15,.04,STONE if i%2 else OBSIDIAN,16)
    for k in(1,-1):
        lb('Eye',(.085*k,-.86,.38),(.018,.015,.015),EYE,seg=8,rings=5)
        for i in range(3): shard('Tooth',(.03*k,-1.0+.05*i,.2),(.035*k,-1.0+.05*i,.15),.012,CRYSTAL,5)
    lb('Nostril',(0,-1.09,.23),(.025,.01,.015),HOLE,seg=8,rings=5)
    # four short legs with big digging claws
    for k in(1,-1):
        for y,fr in((-.38,1),(.38,-1)):
            a=V((.28*k,y,.42)); kn=V((.4*k,y-.04*fr,.22)); ft=V((.42*k,y-.1*fr,.04))
            limb('Leg',tuple(a),tuple(kn),.1,.08,DEADWOOD,8); limb('Foreleg',tuple(kn),tuple(ft),.08,.065,DEADWOOD,8)
            scale_plate('Leg scale',kn+V((.05*k,0,.03)),(k,0,.6),(0,0,1),.12,.16,.035,STONE,0)
            for c in range(3): cone('Claw',tuple(ft+V((.035*(c-1),-.03,0))),tuple(ft+V((.045*(c-1),-.16,-.03))),.025,BONE,5)
    # tail: tapering plated tail lying on the ground, tip a crystal
    P=[V((0,.62+.17*i,.4-.07*i if i<4 else .12)) for i in range(7)]
    for i,p in enumerate(P):
        p=p+V((.08*math.sin(i*.9)*i/6,0,0)); w=.26*(1-i/8)
        lb('Tail',tuple(p-V((0,0,.04))),(w*.8,.12,w*.5),DEADWOOD,seg=10,rings=6)
        scale_plate('Tail scale',p+V((0,0,w*.35)),(0,.25,1),(0,1,0),w*1.6,.2,.045,STONE if i%2 else OBSIDIAN,16)
    shard('Tail crystal',(.1,1.65,.14),(.15,1.85,.22),.045,CRYSTAL,5)

def geode_ball():
    """curled up: a rough lopsided ball of overlapping scales, the tail wrapped round it, crystal light leaking through the seams"""
    c=V((0,0,.47)); E=V((.56,.6,.47)); q=random.Random(4)
    lb('Core',tuple(c),tuple(E*.88),OBSIDIAN)
    for i in range(7): a=i*.9; lb('Seam glow',tuple(c+V((math.cos(a)*.24,math.sin(a)*.26,.14*math.sin(i*1.7)))),(.27,.27,.25),CRYSTAL,seg=10,rings=6)
    for i,lat in enumerate(range(-50,90,20)):
        n_=max(3,int(13*math.cos(R(lat))))
        for j in range(n_):
            lo=j/n_*math.tau+i*.35+q.uniform(-.1,.1); u=V((math.cos(R(lat))*math.cos(lo),math.cos(R(lat))*math.sin(lo),math.sin(R(lat))))
            p=c+V((u.x*E.x,u.y*E.y,u.z*E.z)); n=V((u.x/E.x,u.y/E.y,u.z/E.z)).normalized(); tang=V((-math.sin(lo),math.cos(lo),0))
            scale_plate('Scale',p,n,tang,(.25*max(.6,math.cos(R(lat)))+.06)*q.uniform(.9,1.1),.25,.065,STONE if (i+j)%3 else OBSIDIAN,16+q.uniform(-8,8))
            if (i*5+j)%9==0: shard('Seam crystal',tuple(p-n*.05),tuple(p+n*.12+tang*.05),.03,CRYSTAL,5)
    scale_plate('Top scale',c+V((0,0,E.z*1.01)),(0,0,1),(0,1,0),.26,.26,.07,STONE,0)
    # tail wrapped over the top on a tilted circle, bigger scales, tip tucked over the snout at the front
    ax=Matrix.Rotation(R(-30),3,'Y')
    for i in range(11):
        a=R(-75+i*25); d=ax@V((math.cos(a)*.0+0,math.sin(a),math.cos(a))); p=c+V((d.x*E.x*1.06,d.y*E.y*1.06,d.z*E.z*1.08)); w=.3*(1-i/16)
        scale_plate('Tail scale',p,d,ax@V((0,math.cos(a),-math.sin(a))),w,.24,.075,OBSIDIAN if i%2 else STONE,22)
    shard('Tail crystal',tuple(c+V((-.05,-.62,-.2))),tuple(c+V((-.12,-.78,-.25))),.045,CRYSTAL,5)
    # claws and snout tip peeking out underneath the front
    for k in(1,-1): cone('Claw',(.15*k,-.45,.08),(.18*k,-.6,.02),.03,BONE,5); cone('Claw',(.22*k,-.42,.08),(.28*k,-.56,.02),.03,BONE,5)
    lb('Snout tip',(.08,-.55,.13),(.06,.09,.05),DEADWOOD); lb('Eye',(.13,-.55,.2),(.018,.015,.015),EYE,seg=8,rings=5)
    for i in range(5): a=i*1.4; rock('Rubble',(.75*math.cos(a),.7*math.sin(a),.03),(.04,.04,.03),STONE,30+i)

if KEY=='geode':
    geode_body(30); H=1.5
    finish(KEY,H,.95,glows=[((0,0,1.0),10,(.6,.35,1))])
if KEY=='geode_closed':
    geode_ball(); H=1.2
    finish(KEY,H,.7,glows=[((0,-.4,.9),5,(.6,.35,1))])

# =====================================================================================================
def onsurf(c,E,th,ph,out=1.0):
    """point on an ellipsoid (centre c, radii E) at azimuth th, elevation ph"""
    u=V((math.cos(ph)*math.cos(th),math.cos(ph)*math.sin(th),math.sin(ph))); return V(c)+V((u.x*E[0],u.y*E[1],u.z*E[2]))*out
def veins(c,E,n,seed,th0,th1,ph0,ph1,m=None,r=.008):
    q=random.Random(seed)
    for i in range(n):
        th=q.uniform(th0,th1); ph=q.uniform(ph0,ph1); pts=[]; dt=q.uniform(-.25,.25)
        for k in range(5): pts.append(tuple(onsurf(c,E,th+dt*k+q.uniform(-.06,.06),ph-.16*k,1.005)))
        ctube('Vein',pts,r,m or (ROBE if i%3 else LEATHER),[1,.9,.75,.5,.2])
        if i%2: continue
        b=pts[2]; th2=th+dt*2; ctube('Vein branch',[b,tuple(onsurf(c,E,th2+.2,ph-.45,1.005)),tuple(onsurf(c,E,th2+.35,ph-.6,1.005))],r*.7,m or ROBE,[.8,.5,.15])
def bloater():
    q=random.Random(5)
    # the belly: an enormous pale gas-swollen sac slung under the body, bulging out at the sides and sagging to the ground
    BC=(0,-.05,.48); BE=(.72,.62,.46)
    lb('Belly',BC,BE,PLASTER,seg=22,rings=12)['keep']=.5; lb('Belly sag',(0,-.25,.3),(.6,.45,.3),PLASTER)['keep']=.6
    veins(BC,BE,9,1,R(-200),R(20),R(-5),R(35)); veins((0,-.25,.3),(.6,.45,.3),3,2,R(-150),R(-30),R(0),R(20))
    for i in range(6): th=q.uniform(R(-190),R(10)); ph=q.uniform(R(-10),R(25)); lb('Blister',tuple(onsurf(BC,BE,th,ph,.99)),(.05,.05,.04),BONE,seg=8,rings=5)
    lb('Stretch scar',tuple(onsurf(BC,BE,R(-130),R(10),1.0)),(.14,.02,.05),ROBE,(0,0,R(40)),seg=8,rings=5)
    # warty, mottled back hide
    BK=(0,.15,.8); BKE=(.52,.55,.34)
    lb('Back',BK,BKE,MOSS)['keep']=.6; lb('Rump',(0,.55,.62),(.45,.3,.35),MOSS)['keep']=.6; lb('Spine ridge',(0,.05,1.0),(.16,.5,.12),DIRT)
    for i in range(16):
        th=q.uniform(0,math.tau); ph=q.uniform(R(10),R(70)); p=onsurf(BK,BKE,th,ph,.98)
        lb('Wart',tuple(p),(.05,.05,.03),DIRT if i%3 else LEATHER,seg=8,rings=5)
    for i in range(9): th=q.uniform(0,math.tau); ph=q.uniform(R(-5),R(55)); p=onsurf(BK,BKE,th,ph,.96); lb('Blotch',tuple(p),(.15,.12,.08),DIRT,(q.uniform(0,3),q.uniform(0,3),0),seg=8,rings=5)
    # gas sacs bulging through the back: pale, veined, with weeping green vents
    for k,(x,y,z,s) in enumerate(((.3,.12,1.05,.27),(-.28,.2,1.08,.3),(.02,.48,1.0,.24),(-.05,-.08,1.12,.2))):
        lb('Gas sac',(x,y,z),(s,s*.95,s*.85),PLASTER if k%2 else BONE,seg=12,rings=8); veins((x,y,z),(s,s*.95,s*.85),2,10+k,0,math.tau,R(30),R(70))
        lathe('Sac neck','R',(x*.8,y,z-s*.6),(x,y,z-s*.2),[(0,s*.6),(1,s*.75)],MOSS,10)
        for j in range(3):   # weeping pores, and a split in the skin
            th=q.uniform(0,math.tau); ph=q.uniform(R(10),R(60)); lb('Pore',tuple(onsurf((x,y,z),(s,s*.95,s*.85),th,ph,.99)),(.022,.022,.018),GHOST,seg=6,rings=4)
        th=q.uniform(0,math.tau); lb('Tear',tuple(onsurf((x,y,z),(s,s*.95,s*.85),th,R(25),.97)),(.09,.018,.03),HOLE,(0,0,th+1.2),seg=8,rings=5)
    for i in range(5): th=q.uniform(0,math.tau); lb('Pustule',tuple(onsurf(BK,BKE,th,R(35),1.0)),(.035,.035,.03),GHOST,seg=8,rings=5)
    # head: broad, flat and wedge-shaped, thrust forward low; gaping jaw with a row of needle teeth, slime strung across it
    lb('Head',(0,-.72,.8),(.4,.32,.13),MOSS,(R(-10),0,0)); lb('Skull ridge',(0,-.6,.89),(.2,.26,.06),DIRT)
    for k in(1,-1):
        for i in range(3): lb('Gland',(.24*k+.03*i*k,-.48-.08*i,.9-.02*i),(.06,.07,.04),DIRT,(0,0,R(20*k)),seg=8,rings=5)
    lb('Neck',(0,-.45,.75),(.42,.25,.2),MOSS)
    lb('Maw',(0,-.86,.6),(.34,.16,.12),HOLE,(R(-10),0,0)); lb('Tongue',(0,-.92,.52),(.16,.12,.035),ROBE,(R(25),0,0))
    lb('Lower jaw',(0,-.78,.48),(.38,.26,.07),MOSS,(R(28),0,0)); lb('Chin wattle',(0,-.88,.42),(.22,.12,.07),PLASTER)
    for i in range(13):
        t=i/12; a_=R(-75+150*t); p=V((math.sin(a_)*.33,-.72-math.cos(a_)*.27,.7))
        cone('Tooth',tuple(p),tuple(p+V((0,-.01,-.06))),.012,BONE,4)
        if i%2: cone('Low tooth',tuple(p+V((0,.02,-.12))),tuple(p+V((0,.0,-.07))),.01,BONE,4)
    for i,x in enumerate((-.26,-.08,.1,.24)): ctube('Slime',[(x,-.95+abs(x)*.3,.7),(x+.02,-.98+abs(x)*.3,.62-.01*i),(x,-.96+abs(x)*.3,.56)],.007,MOSS,[1,.5,1])
    for k in(1,-1):
        lb('Socket',(.33*k,-.78,.84),(.03,.05,.04),HOLE,seg=8,rings=5); lb('Eye',(.345*k,-.795,.845),(.022,.04,.03),EYE,seg=8,rings=5)
        lb('Lid ridge',(.32*k,-.77,.88),(.05,.08,.025),DIRT,seg=8,rings=5); lb('Nostril',(.06*k,-.98,.79),(.02,.015,.012),HOLE,seg=8,rings=5)
        for i in range(3): lb('Head wart',(.12*k+.08*i*k,-.6-.06*i,.9-.02*i),(.035,.035,.025),DIRT,seg=8,rings=5)
    for i,x in enumerate((-.25,.05,.27)): ctube('Drool',[(x,-.98+abs(x)*.3,.55),(x+.01,-1.0+abs(x)*.3,.42-.05*i),(x,-.99+abs(x)*.3,.3-.08*(i%2))],.012,MOSS,[1,.7,.35])
    lb('Throat sac',(0,-.82,.42),(.28,.18,.15),PLASTER,seg=12,rings=8); veins((0,-.82,.42),(.28,.18,.15),2,30,R(-150),R(-30),R(-10),R(20))
    # front legs: short, thick, bowed out under the weight
    for k in(1,-1):
        sh=V((.45*k,-.58,.6)); el=V((.8*k,-.7,.42)); wr=V((.66*k,-.98,.07))
        limb('Upper arm',tuple(sh),tuple(el),.15,.11,MOSS,9); limb('Forearm',tuple(el),tuple(wr),.11,.07,MOSS,9); lb('Elbow',tuple(el),(.11,.11,.1),MOSS,seg=10,rings=6)
        for i in range(2): lb('Arm blotch',tuple(V(sh).lerp(el,.35+.35*i)+V((0,0,.09))),(.06,.07,.03),DIRT,seg=8,rings=5)
        lb('Hand',tuple(wr),(.09,.08,.04),DIRT,seg=10,rings=6)
        for f in range(4):
            a=R(-50+f*33)*k; tip=wr+V((math.sin(a)*.17,-math.cos(a)*.17,-.04))
            limb('Finger',tuple(wr),tuple(tip),.04,.025,MOSS,6); cone('Claw',tuple(tip),tuple(tip+(tip-wr).normalized()*.05+V((0,0,-.02))),.018,BONE,4)
        # hind legs folded at the sides
        lb('Haunch',(.62*k,.42,.45),(.22,.38,.28),MOSS,(R(15),0,R(-15*k)))
        for i in range(3): lb('Wart',(.76*k,.28+.12*i,.52+.05*(i%2)),(.04,.04,.035),DIRT,seg=8,rings=5)
        limb('Shin',(.72*k,.66,.32),(.84*k,.1,.1),.12,.07,MOSS,9)
        ft=V((.84*k,.05,.04)); lb('Heel',tuple(ft),(.08,.08,.05),DIRT,seg=10,rings=6)
        for f in range(4):
            a=R(-40+f*25)*k; tip=ft+V((math.sin(a)*.3,-math.cos(a)*.3,-.02))
            limb('Toe',tuple(ft),tuple(tip),.035,.022,MOSS,6); cone('Claw',tuple(tip),tuple(tip+(tip-ft).normalized()*.05+V((0,0,-.02))),.016,BONE,4)
        prism('Web',[(0,0),(.3*math.sin(R(-40)),-.3*math.cos(R(-40))),(.3*math.sin(R(35)),-.3*math.cos(R(35)))],.008,MOSS,(k,0,0),(0,1,0),tuple(ft+V((0,0,-.015))))

if KEY=='bloater':
    bloater(); H=1.6
    finish(KEY,H,.95,glows=[((0,.1,1.6),6,(.4,1,.4))])

# =====================================================================================================
def hound(mire=False):
    """lean mangy feral hound, mid-lope, head low and jaws open. mire=True: the bog version, soaked, weed-hung and slimed"""
    q=random.Random(11)
    HIDE=OBSIDIAN if mire else DEADWOOD; FUR=MOSS if mire else LEATHER; BARE=DIRT if mire else SKIN; EYE_=GHOST if mire else EYE
    # body: deep narrow chest, tucked waist, bony hips, ridge of hackles
    lb('Chest',(0,-.28,.63),(.13,.25,.21),HIDE,(R(-8),0,0)); lb('Brisket',(0,-.38,.5),(.08,.13,.09),HIDE)
    lb('Waist',(0,.08,.64),(.1,.24,.12),HIDE,(R(4),0,0)); lb('Hips',(0,.36,.68),(.13,.15,.13),HIDE)
    for k in(1,-1):
        lb('Shoulder blade',(.1*k,-.34,.74),(.05,.1,.1),HIDE,(R(-25),0,0)); lb('Haunch',(.09*k,.38,.64),(.06,.15,.12),HIDE)
        lb('Hip bone',(.08*k,.32,.78),(.03,.045,.025),HIDE,seg=8,rings=5)
        for i in range(5):   # ribs pushing through the skin of the flank
            y=-.2+.07*i; ctube('Rib',[(.045*k,y-.02,.75),(.1*k,y,.68),(.105*k,y+.02,.6),(.07*k,y+.03,.53)],.011,BARE)
        lb('Mange',(.11*k,.0+.12*k,.64),(.02,.08,.05),BARE,(0,R(10*k),0),seg=8,rings=5)
    for i in range(9): lb('Spine',(0,-.42+.1*i,.82-.02*abs(i-3)),(.025,.03,.022),BONE,seg=8,rings=5)
    # hackles: ragged tufts along the neck and back
    for i in range(12):
        t=i/11; p=V((q.uniform(-.03,.03),-.62+.85*t,.83-.1*(t-.4)**2+.02*math.sin(i)))
        for j in(-1,1):
            d=V((j*.35+q.uniform(-.2,.2),1,.45)).normalized(); cone('Hackle',tuple(p-d*.02+V((j*.025,0,0))),tuple(p+d*(.09+.05*q.random())*(1.4-t)),.03,FUR if (i+j)%3 else HIDE,4)
    # neck stretched forward, head low
    limb('Neck',(0,-.4,.72),(0,-.62,.66),.11,.08,HIDE,9)
    lb('Skull',(0,-.7,.66),(.09,.11,.08),HIDE); lb('Brow',(0,-.74,.7),(.08,.06,.035),HIDE); lb('Mange',(.05,-.66,.72),(.04,.05,.02),BARE,seg=8,rings=5)
    lathe('Muzzle','R',(0,-.74,.65),(0,-.96,.6),[(0,.07),(.6,.05),(1,.035)],HIDE,8,.85)
    lb('Nose',(0,-.97,.61),(.025,.02,.02),HOLE,seg=8,rings=5)
    # lower jaw dropped open, teeth, gums
    lathe('Jaw','R',(0,-.72,.58),(0,-.92,.5),[(0,.055),(1,.03)],HIDE,8,.8)
    lb('Gums',(0,-.83,.565),(.045,.09,.02),ROBE,(R(-20),0,0),seg=8,rings=5)
    for k in(1,-1):
        cone('Fang',(.032*k,-.9,.6),(.03*k,-.905,.53),.012,BONE,4); cone('Low fang',(.028*k,-.88,.52),(.03*k,-.885,.57),.01,BONE,4)
        for i in range(3): cone('Tooth',(.04*k,-.86+.05*i,.6),(.04*k,-.86+.05*i,.565),.007,BONE,4)
        lb('Socket',(.05*k,-.79,.69),(.025,.02,.016),HOLE,seg=8,rings=5); lb('Eye',(.055*k,-.8,.69),(.014,.01,.01),EYE_,seg=8,rings=5)
        # ears: one torn
        tip=V((.08*k,-.6,.85)) if k>0 else V((-.1,-.6,.8))
        prism('Ear',[(0,0),(.07,0),(.02,.15 if k>0 else .08)],.012,FUR,(k,.0,0),(0,.4,1),(.03*k,-.66,.73))
    # legs: front pair reaching, back pair driving
    def legs(x,top,mid,low,paw,r):
        limb('Leg upper',top,mid,r*1.1,r*.55,HIDE,8); lb('Joint',mid,(r*.5,)*3,HIDE,seg=8,rings=5); limb('Leg lower',mid,low,r*.48,r*.32,HIDE,7)
        lb('Joint',low,(r*.36,)*3,BARE,seg=8,rings=5); limb('Pastern',low,paw,r*.32,r*.3,HIDE,6)
        lb('Paw',tuple(V(paw)+V((0,-.03,0))),(r*.5,r*.75,r*.32),HIDE,seg=8,rings=5)
        for c in(-1,0,1): cone('Claw',tuple(V(paw)+V((c*.018,-.06,0))),tuple(V(paw)+V((c*.02,-.1,-.025))),.009,BONE,4)
    for k in(1,-1):
        legs(k,(.11*k,-.3,.6),(.12*k,-.46,.38),(.11*k,-.6,.16),(.11*k,-.64,.03),.07) if k>0 else legs(k,(.11*k,-.3,.6),(.12*k,-.2,.36),(.12*k,-.24,.13),(.12*k,-.31,.03),.07)
        if k>0: legs(k,(.1*k,.38,.62),(.12*k,.24,.4),(.12*k,.5,.2),(.12*k,.52,.03),.08)
        else: legs(k,(.1*k,.38,.62),(.12*k,.3,.42),(.12*k,.62,.32),(.12*k,.74,.12),.08)
    # tail: thin, ragged, held low behind
    ctube('Tail',[(0,.48,.72),(0,.62,.7),(.03,.78,.62),(.07,.9,.5)],.035,HIDE,[1,.85,.6,.4])
    for i in range(4): cone('Tail tuft',(.02*i,.6+.08*i,.7-.05*i),(.02*i+.03,.68+.09*i,.66-.07*i),.03,FUR,4)
    # mange and scars
    ctube('Scar',[(.13,-.25,.7),(.15,-.15,.62),(.14,-.05,.56)],.008,ROBE); ctube('Scar',[(-.12,.2,.72),(-.13,.3,.64)],.008,ROBE)
    if mire:
        # bog version: hung with weed, slime strings, drips, barnacled with bog-crust, glowing green eyes
        for i in range(14):   # weed draped over the back, hanging down the flanks
            t=i/13; k=(-1)**i; y=-.5+.9*t; z=.8-.06*t; l=q.uniform(.15,.32)
            ctube('Weed',[(k*.03,y,z+.02),(k*.12,y+.02,z-.08),(k*.15,y+.04,z-.08-l*.6),(k*.14,y+.07,z-.08-l)],.016,LEAF if i%3 else MOSS,[1,.9,.6,.2])
        for i in range(6): p=V((q.uniform(-.05,.05),-.5+.18*i,.84)); lb('Weed mat',tuple(p),(.07,.09,.02),MOSS,(0,0,q.uniform(0,3)),seg=8,rings=5)
        for i in range(10):   # slick slime patches on the hide
            th=q.uniform(-1,1)+(0 if i%2 else math.pi); p=V((.13*math.cos(th),-.35+.7*q.random(),.64+.14*math.sin(th)))
            lb('Slime',tuple(p),(.06,.08,.035),MOSS if i%3 else LEAF,(0,0,q.uniform(0,3)),seg=8,rings=5)
        for i,(x,y,z) in enumerate(((.15,-.3,.45),(-.14,.1,.5),(.0,.88,.48),(.11,.35,.52))):
            ctube('Drip',[(x,y,z),(x,y,z-.05-.03*(i%2)),(x,y,z-.08-.05*(i%2))],.01,MOSS,[1,.6,.2])
        for i in range(8): th=q.uniform(0,math.tau); p=V((.13*math.cos(th),-.25+.5*q.random(),.64+.16*math.sin(th))); lb('Crust',tuple(p),(.025,.025,.018),STONE,seg=6,rings=4)
        for k in(1,-1): ctube('Slime string',[(.03*k,-.9,.6),(.035*k,-.92,.55),(.03*k,-.9,.5)],.005,MOSS,[1,.4,1])
        lb('Jaw weed',(0,-.86,.5),(.03,.04,.02),LEAF,seg=6,rings=4); ctube('Jaw weed',[(0,-.86,.5),(.01,-.87,.42),(-.01,-.85,.36)],.01,LEAF,[1,.6,.2])

if KEY=='hound':
    hound(); H=1.1
    finish(KEY,H,.6,glows=[((0,-.95,.8),2,(1,.4,.2))])
if KEY=='mire_hound':
    hound(True); H=1.1
    finish(KEY,H,.6,glows=[((0,-.95,.8),3,(.3,1,.6))])
