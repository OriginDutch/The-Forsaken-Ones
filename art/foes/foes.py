# concept foes. usage: flock /tmp/blender.lock python3 foes.py <key> [hero] [game] [export]
import sys
KEY=sys.argv[1]
exec(open('/home/claude/v3/kit.py').read())
exec(open('/home/claude/v3/art/foes/common.py').read())
rnd=random.Random(3)
def barnacles(c,rad,n,seed=1,m=None):
    q=random.Random(seed)
    for i in range(n):
        d=Vector((q.uniform(-1,1),q.uniform(-1,1),q.uniform(-1,1))).normalized(); p=Vector(c)+Vector((d.x*rad[0],d.y*rad[1],d.z*rad[2])); r=q.uniform(.025,.05)
        lathe('Barnacle','R',tuple(p-d*.01),tuple(p+d*r*1.3),[(0,r),(.6,r*.75),(.9,r*.45),(1,r*.3)],m or STONE,7)
def kelp(top,length,seed,sway=(0,0)):
    q=random.Random(seed); x,y,z=top; pts=[]
    for i in range(6): t=i/5; pts.append((x+math.sin(t*5+seed)*.06+sway[0]*t,y+sway[1]*t+math.cos(t*4+seed)*.04,z-length*t))
    tb('Kelp',pts,.022,LEAF,[1.2,1,1,.9,.7,.3])

# =====================================================================================================
if KEY=='drownedbishop':
    H=4.3
    # robe / body
    lathe('Robe','R',(0,.05,0),(0,.05,2.35),[(0,1.0),(.1,.96),(.35,.84),(.7,.78),(.9,.72),(1,.5)],CLOTH,22,.82)
    for i in range(14):
        a=i/14*math.tau; rg('Robe tatter',(math.sin(a)*.9,.05-math.cos(a)*.76,.45),.38,.5,CLOTH,i,(0,0,a+math.pi),4,4)
    lb('Belly','R',(0,-.32,1.75),(.74,.62,.72),DEADWOOD) if False else lb('Belly',(0,-.30,1.78),(.72,.62,.70),MARBLE)
    for i in range(5): tb('Stretch',[(-.3+.15*i,-.86,2.1-.05*i),(-.25+.13*i,-.9,1.8),(-.28+.14*i,-.84,1.45)],.012,MOSS)
    lb('Chest',(0,-.05,2.55),(.82,.6,.5),MARBLE)
    shell('Cope',(0,.05,2.55),(1.0,.75,.62),ROBE,lambda v:v.z<-.3 or (v.y<-.35 and v.z<.75),.03)
    lathe('Cope trim','R',(0,.05,2.33),(0,.05,2.40),[(0,.98),(1,.97)],BRASS,22,.75)
    for x in(-1,1): rg('Stole',(.3*x,-.78,2.3),.2,2.0,ROBE,7+x,(R(-12),0,0),3,8,.3)
    for i,(p,sz) in enumerate([((-.35,-.72,1.95),(.22,.1,.25)),((.4,-.6,1.5),(.2,.12,.2)),((.5,-.35,2.75),(.2,.15,.12)),((-.15,-.66,3.15),(.1,.06,.12)),((-1.0,-.3,1.8),(.12,.12,.2))]): lb('Rot',p,sz,MOSS,seg=10,rings=6)
    # head: bloated, pale, drowned. sunken sockets under a heavy brow, jaw hanging open
    lb('Head',(0,-.38,3.12),(.34,.33,.36),MARBLE); lb('Jowl',(-.02,-.5,2.86),(.36,.24,.17),MARBLE,(0,R(6),0))
    lb('Brow',(0,-.62,3.27),(.29,.12,.075),MARBLE,(R(-10),0,0))
    for x in(-1,1):
        lb('Socket',(.12*x,-.64,3.16),(.095,.07,.085),HOLE); lb('Eye',(.12*x,-.70,3.15),(.04,.025,.036),GHOST,seg=10,rings=6)
        lb('Bag',(.13*x,-.66,3.05),(.09,.05,.04),MARBLE); lb('Swollen lip',(.1*x,-.68,2.92),(.1,.05,.04),MARBLE)
    lb('Mouth',(0,-.66,2.78),(.15,.08,.17),HOLE); lb('Lower jaw',(0,-.58,2.55),(.2,.17,.09),MARBLE,(R(30),0,0))
    for i in range(5): cone('Tooth',(-.08+.04*i,-.7,2.65),(-.08+.04*i,-.72,2.71),.014,BONE,5)
    for i in range(4): bx('Tooth',(-.06+.04*i,-.71,2.93),(.022,.02,.035),BONE,bevel=.005)
    for p in((-.25,-.55,3.0),(.27,-.5,3.25),(.05,-.7,3.38),(-.2,-.62,2.75)): lb('Rot',p,(.07,.04,.06),MOSS,seg=8,rings=5)
    kelp((-.06,-.69,2.62),.55,40); kelp((.07,-.68,2.6),.4,41)
    for i,(x,y,z,l) in enumerate([(-.3,-.45,3.75,1.1),(.33,-.42,3.85,1.2),(-.2,-.55,4.05,.9),(.12,-.53,4.2,.7),(.3,-.3,3.5,.9),(-.33,-.3,3.45,1.0)]): kelp((x,y,z),l,50+i,(.06*x,-.05))
    # mitre: tall, rotted, a little bent
    lathe('Mitre','R',(0,-.36,3.28),(.08,-.30,4.32),[(0,.30),(.15,.33),(.5,.36),(.8,.28),(.95,.12),(1,.02)],SAND,16,.55)
    lathe('Mitre band','R',(0,-.36,3.27),(0,-.36,3.42),[(0,.32),(1,.335)],BRASS,16,.58)
    bx('Mitre cross',(.04,-.555,3.9),(.06,.03,.4),BRASS,(R(-6),R(4),0)); bx('Mitre cross',(.035,-.55,3.98),(.24,.03,.06),BRASS,(R(-6),R(4),0))
    for p in((-.18,-.5,3.62),(.2,-.47,3.75),(-.1,-.48,4.0)): lb('Rot hole',p,(.06,.04,.08),HOLE,seg=8,rings=5)
    for x in(-1,1): rg('Lappet',(.18*x,-.12,3.3),.14,.9,SAND,3+x,(R(-5),0,0),3,5)
    barnacles((0,-.36,3.85),(.18,.1,.35),12,4); barnacles((-.6,-.1,2.75),(.25,.25,.12),16,5); barnacles((.45,-.65,1.9),(.25,.12,.3),10,6); barnacles((.0,-.45,3.3),(.3,.25,.1),8,9)
    for i,(p,l) in enumerate([((-.8,-.1,2.7),1.4),((-.55,-.5,2.6),1.1),((.7,.2,2.7),1.2),((.25,-.55,3.35),.8),((-.2,-.5,3.6),.9),((.35,-.6,2.0),.9),((-.4,-.75,2.0),1.0),((0,.6,2.6),1.6)]): kelp(p,l,i,(.05*(i%3-1),.05))
    rg('Cope train',(0,.55,2.6),1.5,2.55,ROBE,8,(R(8),0,math.pi),8,8,.35,.1)
    for i in range(6): kelp((-.6+.24*i,.75,1.9),1.3+.3*(i%2),30+i)
    # arms. left hangs heavy, right holds the chain
    limb('Arm',(-.82,-.05,2.6),(-1.0,-.25,1.9),.25,.21,DEADWOOD); limb('Arm',(-1.0,-.25,1.9),(-.95,-.5,1.35),.21,.16,DEADWOOD)
    shell('Sleeve',(-.9,-.12,2.35),(.33,.33,.45),ROBE,lambda v:v.z<-.6,.03,14,9)
    lb('Hand',(-.95,-.55,1.22),(.16,.13,.18),DEADWOOD)
    for i in range(4): limb('Finger',(-1.03+.05*i,-.6,1.12),(-1.05+.06*i,-.68,.95),.045,.03,DEADWOOD,6)
    limb('Arm',(.82,-.05,2.6),(1.15,-.35,2.3),.25,.21,DEADWOOD); limb('Arm',(1.15,-.35,2.3),(1.25,-.75,2.75),.21,.16,DEADWOOD)
    shell('Sleeve',(.95,-.15,2.45),(.36,.34,.4),ROBE,lambda v:v.z<-.6,.03,14,9)
    lb('Hand',(1.27,-.82,2.85),(.16,.15,.17),DEADWOOD)
    # anchor censer, swung out to the right on its chain
    A=Vector((1.95,-1.05,1.75)); chain('Chain',[(1.27,-.86,2.85),(1.6,-.98,2.55),(1.95,-1.05,2.05)],.022,.11)
    lathe('Ring','R',(1.95,-1.04,2.05),(1.95,-1.06,2.05),[(0,.12),(1,.12)],RUST,12)
    tb('Anchor ring',[(1.95,-1.05,2.13),(2.05,-1.05,2.04),(1.95,-1.05,1.95),(1.85,-1.05,2.04)],.03,RUST,cyc=True)
    lathe('Shank','R',(1.95,-1.05,1.95),(1.95,-1.05,.3),[(0,.08),(.5,.07),(1,.09)],RUST,10)
    lathe('Stock','R',(1.6,-1.05,1.82),(2.3,-1.05,1.82),[(0,.04),(.1,.06),(.9,.06),(1,.04)],RUST,8)
    tb('Crown',[(1.2,-1.05,1.05),(1.4,-1.05,.55),(1.95,-1.05,.3),(2.5,-1.05,.55),(2.7,-1.05,1.05)],.09,RUST,[.8,1,1.1,1,.8])
    for x in(-1,1): prism('Fluke',[(0,0),(.3,.16),(.42,-.07),(.13,-.27)],.06,RUST,(0,0,1),(x,0,0),(1.95+.75*x,-1.05,1.05))
    # the censer: a cage bolted on the shank, full of drowned light
    cc=Vector((1.95,-1.05,1.32))
    for i in range(8): a=i/8*math.tau; tb('Censer bar',[(cc.x+.0,cc.y,cc.z+.3),(cc.x+math.cos(a)*.27,cc.y+math.sin(a)*.27,cc.z+.05),(cc.x+math.cos(a)*.25,cc.y+math.sin(a)*.25,cc.z-.15),(cc.x,cc.y,cc.z-.32)],.018,BRASS)
    for z in(.12,-.1): tb('Censer ring',[(cc.x+math.cos(i/10*math.tau)*.27,cc.y+math.sin(i/10*math.tau)*.27,cc.z+z) for i in range(10)],.02,BRASS,cyc=True)
    lb('Censer fire',tuple(cc),(.19,.19,.21),GHOST); lathe('Censer cap','R',tuple(cc+Vector((0,0,.28))),tuple(cc+Vector((0,0,.42))),[(0,.14),(1,.03)],BRASS,10)
    for i in range(7): ico('Smoke',(cc.x-.1-.12*i+.05*math.sin(i),cc.y+.05*i,cc.z+.35+.16*i),.08+.035*i,CLOTH,1)
    barnacles((1.95,-1.05,.5),(.4,.08,.15),10,11); kelp((1.6,-1.05,.75),.4,20); kelp((2.35,-1.05,.7),.5,21)
    # puddle at the feet
    def xf(names,piv,k,off):
        piv=Vector(piv); off=Vector(off)
        for o in bpy.data.objects:
            if o.type in('MESH','CURVE') and o.name.split('.')[0] in names:
                o.location=piv+(o.location-piv)*k+off; o.scale=o.scale*k
    xf(('Mitre','Mitre band','Mitre cross','Rot hole','Lappet'),(0,-.36,3.28),.8,(0,-.1,.12))
    xf(('Head','Jowl','Brow','Socket','Eye','Bag','Swollen lip','Mouth','Lower jaw','Tooth'),(0,-.38,3.0),1.25,(0,-.12,.0))
    finish(KEY,H,2.6,glows=[((1.95,-1.25,1.32),120,(.3,1,.8)),((.15,-.92,3.19),1.0,(.3,1,.75)),((-.15,-.92,3.19),1.0,(.3,1,.75))])

# =====================================================================================================
if KEY=='ossuaryengine':
    H=4.4
    # platform, hull of fused bones
    bx('Bed',(0,0,1.45),(1.8,2.2,.28),WOOD,bevel=.04)
    for x in(-1,1): bx('Bed rail',(.92*x,0,1.6),(.12,2.3,.12),BONE,bevel=.04)
    for y in(-1,1): bx('Bed rail',(0,1.12*y,1.6),(1.9,.12,.12),BONE,bevel=.04)
    lb('Hull',(0,0,1.25),(.95,1.1,.35),BONE)
    for i in range(10): bone('Hull bone','R',(-.9+.2*i,-.9,1.12+.05*(i%2)),(-.85+.2*i,.95,1.15),.04)
    # ribcage holding the soul furnace
    ribs((0,0,2.45),.82,.72,1.3,6,.06,open_front=.42)
    tb('Spine arch',[(0,.78,1.65),(0,.82,2.5),(0,.6,3.2),(0,0,3.35)],.08,BONE)
    lathe('Furnace','R',(0,.05,1.62),(0,.05,2.25),[(0,.45),(.6,.42),(1,.3)],IRON,14)
    lb('Furnace mouth',(0,-.32,1.95),(.26,.12,.22),HOLE)
    lb('Soul fire',(0,.02,2.45),(.42,.42,.5),GHOST); lb('Soul core',(0,-.15,2.2),(.24,.18,.24),GHOST)
    for i in range(6): a=i/6*math.tau; ico('Soul wisp',(math.cos(a)*.4,math.sin(a)*.3,2.6+.25*math.sin(a*2)),.06,GHOST,1)
    # the face: a huge skull bolted to the prow
    skull((0,-1.12,1.95),3.2,GHOST,.6)
    for x in(-1,1): cone('Tusk',(.25*x,-1.3,1.65),(.45*x,-1.65,1.25),.07,BONE,7)
    # fused corpses: skulls packed around the bed
    for i in range(9):
        a=-1+i/4; skull((a*.8,-1.05+.0*abs(a),1.45),.8,EYE) if abs(a)>.45 else None
    for x in(-1,1):
        for j in range(4): skull((.98*x,-.6+.45*j,1.45),.75,EYE,.3)
        for j in range(3): limb('Fused arm',(.95*x,-.5+.5*j,1.4),(1.05*x,-.4+.5*j,1.95+.1*j),.045,.035,BONE,6);
    # shrine on top: roof, bells, candles
    for x,y in((-.6,-.5),(.6,-.5),(-.6,.6),(.6,.6)): bone('Post','R',(x,y,2.1),(x*.8,y*.8,3.35),.05)
    prism('Roof',[(-1.0,0),(0,.55),(1.0,0)],1.5,WOOD,(1,0,0),(0,0,1),(0,.05,3.35),.02)
    prism('Roof bone',[(-1.08,0),(0,.6),(1.08,0),(0,.66)],.08,BONE,(1,0,0),(0,0,1),(0,-.72,3.33),.01)
    for k,(x,y,s) in enumerate([(-.55,-.75,.32),(.55,-.75,.32),(0,-.78,.45)]):
        chain('Bell chain',[(x,y,3.36),(x,y,3.25)],.012,.05); bell((x,y,3.22),s*1.1,s*.55,crack=k==2)
    skull((0,-.78,3.75),1.4,EYE)
    for p in((-.95,-.7,3.36),(.95,-.7,3.36),(-.85,.7,3.36),(.85,.7,3.36),(-.3,-.95,1.65),(.3,-.95,1.65),(.9,-1.15,1.62),(-.9,-1.15,1.62),(.4,.7,3.9),(-.4,.7,3.9)):
        for q in range(3): candle((p[0]+.07*(q-1),p[1]+.04*(q%2),p[2]),.08+.06*((q+1)%3),.03)
    cone('Spire',(0,.3,3.9),(0,.3,4.5),.12,BONE,8)
    # legs: eight long skeletal legs, spider fashion
    for k,(x,y) in enumerate([(-.9,-.75),(-.95,-.25),(-.95,.3),(-.9,.8)]):
        for s in(-1,1):
            hip=Vector((x*-s if s<0 else -x,y,1.4)); hip=Vector((.88*s,y,1.4)); knee=Vector((1.7*s,y*1.5-.05,2.15+.15*(k%2))); foot=Vector((2.25*s,y*1.85,0.05))
            bone('Thigh','R',tuple(hip),tuple(knee),.07); bone('Shin','R',tuple(knee),tuple(foot),.06)
            lb('Knee',tuple(knee),(.1,.1,.1),BONE,seg=10,rings=6)
            for f in(-1,0,1): cone('Toe',tuple(foot+Vector((0,0,.05))),tuple(foot+Vector((.18*s,.12*f,0))),.04,BONE,6)
    # a pair of grasping arms at the prow
    for s in(-1,1):
        bone('Prow arm','R',(.6*s,-1.0,1.45),(.95*s,-1.7,1.6),.05); bone('Prow arm','R',(.95*s,-1.7,1.6),(.7*s,-2.1,.9),.045)
        for f in range(4): cone('Prow claw',(.7*s,-2.1,.9),(.7*s+.05*(f-1.5),-2.28,.7-.03*f),.025,BONE,6)
    chain('Drag chain',[(.9,1.1,1.5),(1.1,1.6,.6),(.9,2.1,.06),(.4,2.6,.06)],.03,.13,RUST)
    finish(KEY,H,2.6,glows=[((0,-.9,2.3),220,(.3,1,.8)),((0,-1.8,2.0),40,(.3,1,.8)),((0,-1.2,3.6),40,(1,.5,.2))])

# =====================================================================================================
if KEY=='ashmother':
    H=4.9; KEYC=(.45,.52,.8); WARMC=(.45,.5,.9)
    MATS['LAVA'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.2
    MATS['FLAME'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=3
    # gown: tall, leaning forward, black
    lathe('Gown','R',(0,.15,0),(0,-.2,3.2),[(0,1.05),(.08,.92),(.25,.68),(.55,.46),(.8,.34),(1,.27)],OBSIDIAN,20,.85)
    # broken jagged hem: shards of charred cloth flaring out, glowing at the tips
    q=random.Random(8)
    for i in range(22):
        a=i/22*math.tau+q.uniform(-.1,.1); r0=.88; L_=q.uniform(.6,1.2); h=q.uniform(.4,1.0)
        b=Vector((math.sin(a)*r0,.15-math.cos(a)*r0*.85,h)); tip=Vector((math.sin(a)*(r0+L_*.55),.15-math.cos(a)*(r0+L_*.55)*.85,q.uniform(.0,.12)))
        side=Vector((math.cos(a),math.sin(a)*.85,0))*q.uniform(.12,.2)
        prism('Hem shard',[(0,0),(1,0),(.55,1)],.02,OBSIDIAN,tuple(side*2),tuple(tip-(b-side)),tuple(b-side),.004)
        if i%2==0: lb('Hem ember',tuple(tip+Vector((0,0,.02))),(.035,.035,.03),LAVA,seg=8,rings=5)
    for i in range(10): a=i/10*math.tau+.3; tb('Ember crack',[(math.sin(a)*.62,.1-math.cos(a)*.5,.5+.3*(i%2)),(math.sin(a+.1)*.5,.05-math.cos(a+.1)*.42,1.2),(math.sin(a)*.4,-.02-math.cos(a)*.33,1.7+.25*(i%3))],.012,LAVA,[.3,1,.2])
    # hunched upper body
    lb('Bodice',(0,-.18,3.25),(.34,.26,.42),OBSIDIAN,(R(25),0,0)); lb('Hunch',(0,.02,3.62),(.52,.34,.26),OBSIDIAN,(R(20),0,0))
    for x in(-1,1): cone('Shoulder spike',(.38*x,.05,3.7),(.7*x,.22,4.25),.08,OBSIDIAN,6); cone('Shoulder spike',(.25*x,.15,3.78),(.4*x,.35,4.3),.06,OBSIDIAN,6)
    lathe('Neck','R',(0,-.25,3.72),(0,-.48,3.95),[(0,.1),(1,.08)],OBSIDIAN,10)
    hx,hy,hz=0,-.55,4.02
    lb('Head',(hx,hy,hz),(.16,.18,.21),OBSIDIAN)
    for i in range(9): a=R(-80+20*i); cone('Comb',(hx+math.sin(a)*.17,hy+.06+math.cos(a)*.1,hz+.12),(hx+math.sin(a)*.34,hy+.2+math.cos(a)*.2,hz+.62+.14*math.cos(a*1.5)),.035,OBSIDIAN,6)
    shell('Mantilla',(hx,hy+.06,hz+.04),(.27,.28,.31),OBSIDIAN,lambda v:v.y<-.45 or v.z<-.75,.02)
    rg('Mantilla train',(0,.0,4.1),.6,2.6,OBSIDIAN,5,(R(25),0,math.pi),6,8,.6,.15)
    VEIL=glow('LAVA.veil',(1,.12,.01),.7)
    shell('Veil',(hx,hy-.03,hz-.03),(.21,.22,.26),VEIL,lambda v:v.y>-.1 or v.z>.75,.015,20,12)
    for i in range(11):
        x=-.15+.03*i; l=.18+.35*abs(math.sin(i*1.7)); tb('Veil drip',[(x,hy-.21,hz-.15),(x*1.05,hy-.22,hz-.15-l*.5),(x*1.07,hy-.2,hz-.15-l)],.018,VEIL,[1,.8,.4]); lb('Drip tip',(x*1.07,hy-.2,hz-.15-l),(.02,.02,.026),LAVA,seg=8,rings=5)
        if i%3==0: lb('Drop',(x*1.07,hy-.2,hz-.27-l),(.025,.025,.035),LAVA,seg=8,rings=5)
    # arms with wide torn sleeves
    def arm(s,sh,el,wr,claws,spread,sl_rot):
        limb('Upper arm',sh,el,.12,.09,OBSIDIAN,8); limb('Forearm',el,wr,.08,.055,OBSIDIAN,8)
        e=Vector(el); rg('Sleeve',tuple(e),.75,1.5,OBSIDIAN,int(9+s),sl_rot,6,7,.8,.1); rg('Sleeve',tuple(Vector(sh).lerp(e,.4)),.5,1.1,OBSIDIAN,int(12+s),sl_rot,5,6,.6,.1)
        lb('Hand',wr,(.07,.07,.08),OBSIDIAN,seg=10,rings=6)
        for f in range(5):
            d=Vector(claws)+Vector(spread)*(f-2); w=Vector(wr)
            tb('Claw',[tuple(w),tuple(w+d*.35+Vector((0,-.03,0))),tuple(w+d*.75),tuple(w+d+Vector((0,-.12,0)))],.032,OBSIDIAN,[1.2,1,.6,.05])
    arm(1,(.45,-.05,3.62),(.85,-.45,4.15),(.8,-.7,4.85),(.05,-.25,.75),(.1,0,-.02),(R(-20),0,R(10)))   # raised claw
    arm(-1,(-.45,-.05,3.62),(-.95,-.5,3.2),(-1.05,-1.05,3.0),(-.1,-.75,-.25),(.06,0,.06),(0,0,R(-15)))
    for i in range(22):
        p=(rnd.uniform(-1.4,1.4),rnd.uniform(-.6,1.6),rnd.uniform(.4,5.2)); ico('Ember',p,rnd.uniform(.012,.03),LAVA if i%2 else FLAME,1)
    for i in range(6): ico('Ash',(rnd.uniform(-1,1),rnd.uniform(0,1.2),rnd.uniform(3.8,5.2)),rnd.uniform(.05,.1),OBSIDIAN,1)
    finish(KEY,H,1.5,glows=[((0,-1.0,4.0),12,(1,.35,.08)),((0,-1.5,.3),25,(1,.35,.08))])

# =====================================================================================================
if KEY=='bellringer':
    H=2.15
    lathe('Robe','R',(0,.05,0),(0,-.02,1.15),[(0,.42),(.2,.36),(.6,.26),(1,.2)],ROBE,16,.85)
    for i in range(10): a=i/10*math.tau; rg('Robe tatter',(math.sin(a)*.33,.05-math.cos(a)*.28,.35),.2,.36,ROBE,i,(0,0,a+math.pi),3,4)
    for x in(-1,1):
        for f in range(3): cone('Toe',(.12*x,-.2,.03),(.12*x+.04*(f-1),-.34,.02),.018,BONE,5)
    # hunched torso, vestments, tabard
    lb('Torso',(0,-.06,1.25),(.24,.2,.24),ROBE,(R(30),0,0)); ribs((0,-.12,1.28),.17,.13,.26,4,.016)
    lb('Hump',(0,.08,1.42),(.26,.22,.2),CLOTH)
    rg('Tabard',(0,-.27,1.33),.22,.85,CLOTH,4,(R(-14),0,0),4,6,.15)
    bx('Tabard sigil',(0,-.31,1.12),(.07,.01,.13),BRASS,(R(-14),0,0))
    # head bowed under a hood
    shell('Hood',(0,-.28,1.42),(.15,.16,.16),CLOTH,lambda v:v.y<-.55 and v.z<.55,.015,16,10)
    skull((0,-.33,1.39),1.15,EYE,.3)
    # yoke over the shoulders and a frame that carries the bell above his back
    bx('Yoke',(0,.0,1.5),(1.05,.12,.1),WOOD,bevel=.02)
    for x in(-1,1):
        bx('Yoke post',(.48*x,.05,1.83),(.07,.07,.66),WOOD,(0,R(-6*x),0),.015); tb('Rope',[(.43*x,0,1.55),(.3*x,-.05,1.48),(.2*x,-.1,1.42)],.012,STRING)
        for i,z in enumerate((1.56,2.17)): candle((.52*x+.03*i*x,.0,z),.05+.05*i,.02); candle((.42*x,.04,z),.07,.016)
    bx('Bell beam',(0,.08,2.13),(1.1,.09,.09),WOOD,bevel=.02)
    bell((0,.12,2.08),.56,.33)
    # arms: right leans on a bone staff, left pulls the clapper rope
    for x,el,wr in((1,(.3,-.25,1.08),(.34,-.45,.95)),(-1,(-.3,-.2,1.12),(-.18,-.42,1.4))):
        limb('Sleeve',(.22*x,-.08,1.38),el,.07,.055,ROBE,8); bone('Forearm','R',el,wr,.018); lb('Hand',wr,(.035,.03,.04),BONE,seg=8,rings=5)
    bone('Staff','R',(.36,-.48,.02),(.33,-.44,1.25),.022); skull((.33,-.45,1.3),.5,EYE)
    tb('Bell rope',[(-.18,-.42,1.42),(-.1,-.2,1.6),(0,.12,1.62)],.01,STRING)
    for i in range(5): rg('Strip',(-.3+.15*i,.25,1.5),.08,.5,CLOTH,20+i,(R(-10),0,math.pi),2,4)
    finish(KEY,H,.7,glows=[((0,-.4,2.2),6,(1,.6,.3))])

# =====================================================================================================
if KEY=='gravedigger':
    H=2.0
    for x in(-1,1):
        limb('Thigh',(.2*x,0,1.0),(.27*x,-.1,.52),.15,.12,LEATHER,10); limb('Shin',(.27*x,-.1,.52),(.28*x,.0,.1),.12,.1,DEADWOOD,10)
        lb('Boot',(.28*x,-.08,.08),(.12,.2,.09),LEATHER)
    lb('Hips',(0,.0,1.0),(.33,.24,.2),LEATHER)
    lb('Belly',(0,-.1,1.25),(.42,.36,.36),DEADWOOD); lb('Chest',(0,.0,1.55),(.5,.36,.3),DEADWOOD,(R(20),0,0)); lb('Hump',(0,.16,1.68),(.42,.3,.25),DEADWOOD)
    for i,(a,b) in enumerate([((-.3,-.38,1.35),(.05,-.44,1.15)),((.1,-.42,1.5),(.3,-.36,1.2)),((-.4,-.1,1.7),(-.2,-.3,1.75))]):
        tb('Scar',[a,b],.012,ROBE)
        for k in range(5): p=Vector(a).lerp(Vector(b),(k+.5)/5); bx('Stitch',tuple(p+Vector((0,-.01,0))),(.012,.01,.06),STRING,(0,0,0),.003)
    # anatomy pass: heavier hunch with spine nubs, sagging belly and pecs, traps, exposed ribs, thick forearms
    lb('Hump',(0,.22,1.75),(.48,.34,.3),DEADWOOD,(R(25),0,0)); lb('Traps',(0,.05,1.85),(.36,.22,.14),DEADWOOD)
    for i in range(6): lb('Spine nub',(0,.48-.05*i,1.95-.12*i),(.045,.04,.035),BONE,seg=8,rings=5)
    lb('Belly sag',(0,-.24,1.1),(.38,.28,.25),DEADWOOD)
    for x in(-1,1): lb('Pec',(.2*x,-.3,1.55),(.2,.12,.14),DEADWOOD,(R(15),0,0))
    lb('Rib hole',(.38,-.18,1.38),(.12,.1,.16),HOLE,seg=10,rings=6)
    for i in range(4): tb('Bare rib',[(.32,-.05,1.5-.07*i),(.47,-.18,1.46-.07*i),(.36,-.3,1.4-.07*i)],.016,BONE)
    for (a1,b1) in [((-.42,-.2,1.45),(-.25,-.4,1.25)),((.05,.35,1.7),(-.3,.3,1.45))]:
        tb('Scar',[a1,b1],.012,ROBE)
        for k in range(6): pp=Vector(a1).lerp(Vector(b1),(k+.5)/6); bx('Stitch',tuple(pp),(.01,.012,.06),STRING,(0,0,R(40)),.003)
    for x,el,wr in((1,(.62,-.2,1.25),(.42,-.55,1.15)),(-1,(-.6,-.25,1.3),(-.25,-.6,1.45))):
        m_=Vector(el).lerp(Vector(wr),.35); lb('Forearm mass',tuple(m_),(.15,.15,.15),DEADWOOD); lb('Bicep',tuple(Vector((.48*x,0,1.62)).lerp(Vector(el),.5)),(.17,.17,.19),DEADWOOD)
        for k in range(4): lb('Knuckle',tuple(Vector(wr)+Vector((.035*(k-1.5),-.08,.03))),(.03,.03,.03),BONE,seg=8,rings=5)
    rg('Apron',(0,-.42,1.45),.6,1.0,LEATHER,2,(R(-12),0,0),5,6,.2); tb('Apron strap',[(-.28,-.38,1.6),(0,-.25,1.95),(.28,-.38,1.6)],.02,LEATHER)
    tb('Belt',[(math.sin(i/12*math.tau)*.4,-math.cos(i/12*math.tau)*.33,1.07) for i in range(12)],.035,LEATHER,cyc=True); bx('Buckle',(0,-.36,1.07),(.1,.03,.08),BRASS)
    # head sunk between the shoulders, burlap hood, one glowing eye
    lb('Head',(0,-.3,1.82),(.15,.16,.17),DEADWOOD); lb('Jaw',(0,-.36,1.72),(.13,.12,.07),DEADWOOD)
    shell('Sack hood',(0,-.24,1.86),(.2,.21,.21),CLOTH,lambda v:v.y<-.5 and abs(v.x)<.6 and v.z<.5,.02,16,10)
    lb('Eye',(.06,-.45,1.86),(.025,.012,.02),EYE,seg=8,rings=5); lb('Socket',(-.06,-.44,1.86),(.03,.012,.025),HOLE,seg=8,rings=5); lb('Mouth',(0,-.47,1.72),(.07,.015,.02),HOLE,seg=8,rings=5)
    for i in range(5): bx('Stitch',(-.08+.04*i,-.475,1.76),(.008,.01,.04),STRING,bevel=.002)
    # arms: huge, both on the shovel held across the body
    for x,el,wr in((1,(.62,-.2,1.25),(.42,-.55,1.15)),(-1,(-.6,-.25,1.3),(-.25,-.6,1.45))):
        limb('Upper arm',(.48*x,0,1.62),el,.16,.13,DEADWOOD,10); limb('Forearm',el,wr,.13,.1,DEADWOOD,10); lb('Fist',wr,(.1,.09,.1),DEADWOOD)
        lb('Shoulder',(.5*x,.02,1.66),(.2,.18,.17),DEADWOOD)
    tb('Handle',[(-.4,-.62,1.7),(.75,-.55,.55)],.035,WOOD); bx('Grip',(-.42,-.62,1.72),(.18,.04,.04),WOOD,(0,R(46),0))
    prism('Blade',[(-.2,0),(.2,0),(.22,.32),(.12,.45),(0,.48),(-.12,.45),(-.22,.32)],.025,RUST,(.7,-.1,.7),(.7,.05,-.7),(.72,-.55,.58),.01)
    prism('Blade notch',[(0,0),(.05,.04),(.0,.07)],.03,HOLE,(.7,-.1,.7),(.7,.05,-.7),(.85,-.58,.3))
    # lantern on the belt
    chain('Lantern chain',[(-.36,-.2,1.05),(-.42,-.25,.8)],.008,.035)
    lathe('Lantern cap','R',(-.42,-.25,.8),(-.42,-.25,.72),[(0,.03),(1,.09)],IRON,8)
    for i in range(4): a=i/4*math.tau+.78; tb('Lantern bar',[(-.42+math.cos(a)*.08,-.25+math.sin(a)*.08,.72),(-.42+math.cos(a)*.08,-.25+math.sin(a)*.08,.55)],.012,IRON)
    lb('Lantern flame',(-.42,-.25,.635),(.055,.055,.07),FLAME,seg=10,rings=6); lathe('Lantern base','R',(-.42,-.25,.55),(-.42,-.25,.52),[(0,.09),(1,.07)],IRON,8)
    for p in((.3,.3,1.0),(-.15,.3,1.05)): rg('Rag',p,.2,.5,CLOTH,int(p[0]*10)+5,(0,0,math.pi),3,4)
    lathe('Dirt mound','R',(.9,-.6,0),(.9,-.6,.12),[(0,.3),(.5,.2),(1,.05)],DIRT,10)
    finish(KEY,H,.75,glows=[((-.45,-.45,.65),8,(1,.55,.2))])

# =====================================================================================================
if KEY=='coffinguard':
    H=1.85
    for x in(-1,1):
        bone('Thigh','R',(.11*x,.05,.92),(.14*x,-.05,.5),.025); bone('Shin','R',(.14*x,-.05,.5),(.15*x,.08,.08),.022)
        bx('Greave',(.15*x,.0,.3),(.08,.08,.22),RUST,bevel=.02); lb('Sabaton',(.15*x,-.02,.05),(.06,.13,.05),IRON)
    lb('Pelvis',(0,.05,.92),(.13,.09,.07),BONE); rg('Faulds',(0,-.08,.98),.36,.4,CLOTH,4,(R(-5),0,0),4,4)
    shell('Cuirass',(0,.06,1.27),(.22,.17,.24),RUST,lambda v:v.z<-.7,.02,16,10); ribs((0,.06,1.25),.16,.12,.28,4,.014)
    for x in(-1,1): shell('Pauldron',(.24*x,.08,1.47),(.14,.13,.1),IRON,lambda v:v.z<-.2,.015,12,8)
    lathe('Neck','R',(0,.04,1.45),(0,.0,1.56),[(0,.04),(1,.035)],BONE,8)
    skull((0,-.03,1.64),1.0,EYE,.2)
    shell('Helm',(0,.0,1.68),(.13,.14,.13),IRON,lambda v:v.y<-.4 and v.z<.4 and v.z>-.4,.015,16,10)
    cone('Helm spike',(0,.0,1.8),(0,.04,1.95),.03,IRON,6); rg('Plume',(0,.1,1.82),.06,.45,ROBE,3,(R(20),0,math.pi),2,4)
    # coffin lid as a tower shield, held in front, slightly turned
    lid=[(-.18,0),(.18,0),(.32,1.15),(.22,1.6),(-.22,1.6),(-.32,1.15)]
    ax,ay=(1,-.18,0),(0,0,1); org=(-.08,-.42,.12); ax=Vector(ax).normalized()
    prism('Coffin lid',lid,.07,WOOD,ax,ay,org,.012)
    def onlid(u,v,d=.045): return tuple(Vector(org)+ax*u+Vector(ay)*v+Vector((0,-1,0))*d)
    for v in(.2,.75,1.35): w=.18+.14*min(v,1.15)/1.15 if v<=1.15 else .32-(.10*(v-1.15)/.45); bx('Band',onlid(0,v),(w*2.05,.03,.06),IRON,(0,0,R(-10)),.008)
    bx('Cross',onlid(0,.95,.07),(.06,.03,.62),BRASS,(0,0,R(-10)),.01); bx('Cross',onlid(0,1.12,.07),(.34,.03,.06),BRASS,(0,0,R(-10)),.01)
    for u,v in((-.24,1.15),(.24,1.15),(-.14,.1),(.14,.1),(-.18,1.55),(.18,1.55)): lb('Rivet',onlid(u,v,.05),(.02,.015,.02),IRON,seg=8,rings=5)
    prism('Lid crack',[(0,0),(.03,.2),(-.01,.35),(.02,.55),(0,.55),(-.03,.35),(.01,.2),(-.01,0)],.08,HOLE,ax,ay,tuple(Vector(org)+ax*.08+Vector((0,0,.15))))
    # left arm behind the lid, right holds the broken sword
    limb('Arm',(-.25,.08,1.42),(-.3,-.1,1.12),.04,.035,BONE,6); limb('Arm',(-.3,-.1,1.12),(-.15,-.35,1.0),.035,.03,BONE,6)
    limb('Arm',(.25,.08,1.42),(.36,-.05,1.12),.04,.035,BONE,6); limb('Arm',(.36,-.05,1.12),(.42,-.25,.95),.035,.03,BONE,6)
    lb('Gauntlet',(.42,-.27,.93),(.05,.05,.05),IRON,seg=10,rings=6)
    bx('Hilt',(.42,-.27,.93),(.025,.025,.14),LEATHER,(R(-60),0,0)); bx('Guard',(.42,-.31,.95),(.16,.03,.03),IRON,(R(-60),0,0))
    prism('Broken blade',[(-.035,0),(.035,0),(.032,.28),(.0,.36),(-.015,.31),(-.035,.33)],.012,STEEL,(1,0,0),(0,-.5,.866),(.42,-.32,.98),.004)
    chain('Chain',[(-.3,-.1,1.15),(-.2,-.33,.95),(0,-.38,.7),(.25,-.35,.55)],.009,.04); chain('Chain',[(.25,.15,1.35),(.33,.2,1.0),(.25,.25,.6),(.28,.3,.1)],.009,.04)
    finish(KEY,H,.6)

# =====================================================================================================
if KEY=='wispmother':
    H=2.2
    # smoke tail: one tapered tube drifting down and to the side, wisp rags trailing along it
    P=[(-.65*t*t+.03*math.sin(t*7),.06+.3*t*t,1.25-1.05*t) for t in [i/7 for i in range(8)]]
    tb('Smoke tail',P,.27,CLOTH,[1,.95,.8,.62,.45,.3,.17,.05])
    tb('Smoke tail inner',[(p[0]+.03,p[1]+.04,p[2]+.02) for p in P[:6]],.2,OBSIDIAN,[1.15,1.05,.9,.7,.5,.25])
    for i in range(14):
        t=i/13*.85; p=Vector(P[0]).lerp(Vector(P[-1]),0) ; k=t*7; j=int(k); u=k-j; p=Vector(P[j]).lerp(Vector(P[min(j+1,7)]),u); r=.27*(1-t*.9)
        a=i*2.4; off=Vector((math.cos(a)*r*.8,math.sin(a)*r*.8,0))
        rg('Smoke rag',tuple(p+off),.12+.12*(1-t),.35+.3*(1-t),CLOTH if i%2 else OBSIDIAN,40+i,(R(25),0,a+math.pi/2),3,4,.5,.05)
    for i in range(8): a=i/8*math.tau; rg('Smoke wisp',(math.sin(a)*.2,.05-math.cos(a)*.18,1.25),.16,.65,CLOTH,i,(R(25),0,a+math.pi),3,5,.4)
    # upper body: pale, thin, gown bodice
    lb('Waist',(0,0,1.32),(.14,.11,.12),CLOTH); lb('Ribs',(0,0,1.5),(.16,.11,.16),SNOW); lb('Bodice',(0,-.01,1.45),(.15,.115,.1),CLOTH)
    lb('Shoulders',(0,.01,1.66),(.2,.1,.06),SNOW); lathe('Neck','R',(0,0,1.68),(0,-.03,1.8),[(0,.04),(1,.035)],SNOW,8)
    lb('Head',(0,-.04,1.9),(.085,.1,.11),SNOW); lb('Jaw',(0,-.08,1.83),(.06,.06,.04),SNOW)
    for x in(-1,1): lb('Socket',(.033*x,-.125,1.91),(.025,.012,.02),HOLE,seg=8,rings=5); lb('Eye',(.033*x,-.135,1.91),(.013,.006,.01),GHOST,seg=8,rings=5)
    lb('Mouth',(0,-.135,1.84),(.02,.008,.03),HOLE,seg=8,rings=5)
    # hair drifting up and back, as if underwater
    q=random.Random(5)
    for i in range(20):
        a=-1.2+2.4*i/19; s0=(math.sin(a)*.08,.02+math.cos(a)*.06,1.94+.05*math.cos(a)); l=q.uniform(.7,1.15)
        pts=[s0]+[(s0[0]+l*t*1.1,s0[1]+.25*l*t+.04*math.sin(t*6+i),s0[2]+.08*math.sin(t*5+i*.7)-.12*t*t+.04*(i%3-1)*t) for t in(.25,.5,.75,1.0)]
        tb('Hair',pts,.02,OBSIDIAN,[1.1,1,.8,.5,.1])
    shell('Hair cap',(0,-.02,1.93),(.1,.11,.11),OBSIDIAN,lambda v:v.y<-.5 or v.z<-.3,.015,14,9)
    # arms: left reaches out, palm open; right holds the cage lantern forward
    limb('Arm',(.18,0,1.64),(.33,-.2,1.45),.03,.025,SNOW,8); limb('Arm',(.33,-.2,1.45),(.38,-.45,1.5),.025,.02,SNOW,8)
    limb('Arm',(-.18,0,1.64),(-.35,-.05,1.4),.03,.025,SNOW,8); limb('Arm',(-.35,-.05,1.4),(-.55,-.15,1.3),.025,.02,SNOW,8)
    for f in range(4): limb('Finger',(-.55,-.15,1.3),(-.62-.01*f,-.18+.03*f,1.26-.03*f),.01,.006,SNOW,5); limb('Finger',(.38,-.45,1.5),(.37+.015*(f-1.5),-.52,1.54),.01,.007,SNOW,5)
    for x,p in((1,(.33,-.2,1.45)),(-1,(-.35,-.05,1.4))): rg('Sleeve',p,.14,.45,CLOTH,int(7+x),(0,0,0),3,4,.5)
    chain('Lantern chain',[(.38,-.5,1.53),(.39,-.52,1.38)],.007,.03)
    c=Vector((.39,-.52,1.17))
    for i in range(7): a=i/7*math.tau; tb('Cage bar',[(c.x,c.y,c.z+.22),(c.x+math.cos(a)*.13,c.y+math.sin(a)*.13,c.z+.12),(c.x+math.cos(a)*.14,c.y+math.sin(a)*.14,c.z-.06),(c.x,c.y,c.z-.18)],.008,IRON)
    tb('Cage ring',[(c.x+math.cos(i/10*math.tau)*.145,c.y+math.sin(i/10*math.tau)*.145,c.z+.02) for i in range(10)],.01,IRON,cyc=True)
    for i in range(6): a=i*2.1; lb('Wisp',(c.x+math.cos(a)*.06,c.y+math.sin(a)*.06,c.z-.05+.04*i),(.028,.028,.035),GHOST,seg=8,rings=5)
    for i in range(5): a=i*1.3; lb('Free wisp',(.5*math.cos(a)-.1,-.3+.4*math.sin(a),1.0+.25*i),(.03,.03,.04),GHOST,seg=8,rings=5)
    finish(KEY,H,.65,glows=[((.39,-.6,1.15),12,(.3,1,.8))])
