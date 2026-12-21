# enemy batch 2: humanoids. usage: flock /tmp/blender.lock python3 enemies2_humanoids.py <key> [hero] [game] [export]
# keys: farmhand, bandit_archer, acolyte, blowgunner, axe_thrower, canyon_brute, rune_caller, war_totem
import sys
KEY=sys.argv[1]
exec(open('/home/claude/v3/kit.py').read())
exec(open('/home/claude/v3/art/foes/common.py').read())

# ------------------------------------------------------------------ shared human parts
def face(c,s=1.,skin=None,mouth=0.,brow=0.,eye=None,iris=None,ears=True,nose=1.,jaw=1.):
    """a head with a real face: cranium, jaw, cheekbones, nose bridge+tip, recessed eyes, brow ridge, lips, chin.
    brow>0 = angry (inner ends down). eye: material of the eyeball (default STRING), iris: pupil material (default HOLE, None-able)"""
    skin=skin or SKIN; x,y,z=c; S=lambda a,b,cc:(x+a*s,y+b*s,z+cc*s)
    lb('Head',S(0,.012,.012),(.088*s,.1*s,.108*s),skin); lb('Jaw',S(0,-.028,-.062),(.07*s*jaw,.075*s,.052*s),skin,seg=12,rings=7)
    lb('Chin',S(0,-.082,-.09),(.03*s*jaw,.024*s,.026*s),skin,seg=8,rings=5)
    for k in(1,-1):
        lb('Cheekbone',S(.05*k,-.066,-.012),(.03*s,.026*s,.022*s),skin,seg=8,rings=5)
        lb('Socket',S(.033*k,-.08,.012),(.022*s,.012*s,.013*s),HOLE,seg=8,rings=5)
        lb('Eyeball',S(.033*k,-.083,.011),(.0125*s,.008*s,.009*s),eye or STRING,seg=8,rings=5)
        if iris is not False: lb('Iris',S(.033*k,-.09,.011),(.006*s,.003*s,.006*s),iris or HOLE,seg=6,rings=4)
        lb('Brow',S(.034*k,-.085,.034-.008*brow),(.03*s,.016*s,.011*s),skin,(0,R(16*brow*k),0),seg=8,rings=5)
        if ears: lb('Ear',S(.087*k,.004,-.004),(.013*s,.028*s,.034*s),skin,seg=8,rings=5)
    lb('Nose bridge',S(0,-.092,.0),(.013*s,.016*s*nose,.03*s),skin,(R(-12),0,0),seg=8,rings=5)
    lb('Nose tip',S(0,-.104*nose if nose>1 else -.104,-.026),(.018*s,.016*s,.014*s),skin,seg=8,rings=5)
    for k in(1,-1): lb('Nostril',S(.012*k,-.096,-.03),(.01*s,.01*s,.008*s),skin,seg=6,rings=4)
    lb('Upper lip',S(0,-.092,-.047),(.026*s,.011*s,.008*s),skin,seg=8,rings=5)
    lb('Mouth',S(0,-.094,-.055-.006*mouth),(.022*s,.008*s,.004*s+.012*s*mouth),HOLE,seg=8,rings=5)
    lb('Lower lip',S(0,-.088,-.063-.012*mouth),(.022*s,.01*s,.007*s),skin,seg=8,rings=5)
def leg(hip,knee,ank,mt,ms,mb,r=1.,boot=.13,toe=(0,-1)):
    limb('Thigh',hip,knee,.085*r,.062*r,mt,10); limb('Shin',knee,ank,.062*r,.045*r,ms,10)
    lb('Knee',knee,(.06*r,.06*r,.06*r),mt,seg=10,rings=6)
    t=Vector((toe[0],toe[1],0)).normalized(); f=Vector(ank)+t*.06; f.z=max(.05,f.z-.04)
    lb('Boot',tuple(f),(.058*r,boot*r,.055*r),mb,(0,0,math.atan2(t.x,-t.y)),seg=10,rings=7)
    return f
def arm(sh,el,wr,mu,mf,r=1.,hand=None):
    limb('Upper arm',sh,el,.064*r,.05*r,mu,10); limb('Forearm',el,wr,.052*r,.038*r,mf,10)
    lb('Elbow',el,(.05*r,.05*r,.05*r),mu,seg=10,rings=6); lb('Deltoid',tuple(Vector(sh).lerp(Vector(el),.15)),(.075*r,.075*r,.08*r),mu,seg=10,rings=6)
    d=(Vector(wr)-Vector(el)).normalized(); h=Vector(wr)+d*.04*r
    if hand is not False: lb('Hand',tuple(h),(.046*r,.04*r,.052*r),hand or SKIN,seg=10,rings=6)
    return h
def arm_to(sh,el,target,mu,mf,r=1.,hand=None):
    d=(Vector(target)-Vector(el)).normalized(); return arm(sh,el,tuple(Vector(target)-d*.04*r),mu,mf,r,hand)
def ring(c,rx,ry,m,r=.012,n=10,wob=.012): tb('Binding',[(c[0]+math.cos(i/n*math.tau)*rx,c[1]+math.sin(i/n*math.tau)*ry,c[2]+wob*math.sin(i/n*math.tau*2)) for i in range(n)],r,m,cyc=True)
def grabbed(prev): return [o for o in bpy.data.objects if o.name not in prev and o.type in('MESH','CURVE')]
def xform(objs,M):
    upd()
    for o in objs: o.matrix_world=M@o.matrix_world
def tilt(objs,pivot,ax=0,drop=0,yaw=0,ay=0):
    P=Vector(pivot); xform(objs,Matrix.Translation(P+Vector((0,0,-drop)))@Matrix.Rotation(R(yaw),4,'Z')@Matrix.Rotation(R(ay),4,'Y')@Matrix.Rotation(R(ax),4,'X')@Matrix.Translation(-P))
def fur(c,rr,zz,n,ln,mats,r=.06,skip_front=False,sq=.72):
    for i in range(n):
        a_=i/n*math.tau; p=Vector((c[0]+math.sin(a_)*rr,c[1]-math.cos(a_)*rr*sq,zz)); d=Vector((math.sin(a_)*.8,-math.cos(a_)*.55,-.9)).normalized()
        if skip_front and -math.cos(a_)<-.85: continue
        tb('Fur tuft',[tuple(p),tuple(p+d*ln*.6+Vector((0,0,.03))),tuple(p+d*ln)],r,mats[i%len(mats)],[1,.85,.45])
def handaxe(grip,up,side,L=.42,k=1.,m=STEEL):
    """a small hand axe: haft from grip along up, blade sticking out to side"""
    up=Vector(up).normalized(); side=Vector(side); side=(side-up*side.dot(up)).normalized(); g=Vector(grip); top=g+up*L
    tb('Axe haft',[tuple(g-up*.08),tuple(top+up*.04)],.017*k,WOOD); lb('Haft knob',tuple(g-up*.09),(.022*k,)*3,IRON,seg=6,rings=4)
    lathe('Haft wrap','R',tuple(g-up*.03),tuple(g+up*.08),[(0,.021*k),(1,.021*k)],LEATHER,8)
    hp=top-up*.05
    prism('Axe head',[(-.03*k,.05*k),(-.03*k,-.04*k),(.07*k,-.06*k),(.16*k,-.11*k),(.19*k,-.02*k),(.18*k,.08*k),(.12*k,.1*k),(.06*k,.06*k)],.022*k,m,tuple(side),tuple(up),tuple(hp),.006)
    bx('Axe socket',tuple(hp),(.045*k,.045*k,.09*k),IRON,tuple(up.to_track_quat('Z','Y').to_euler()),.008)
    return top

# =====================================================================================================
if KEY=='farmhand':
    H=1.75; q=random.Random(11)
    SICK=PLASTER
    # shambling: knees bent, one foot dragging, wooden clogs
    leg((.1,0,.84),(.15,-.2,.48),(.15,-.16,.1),LEATHER,LEATHER,WOOD,1.0,.14)
    leg((-.1,.02,.84),(-.14,.12,.46),(-.16,.3,.12),LEATHER,LEATHER,WOOD,1.0,.14,(.2,-1))
    for p_ in((.18,-.21,.55),(-.1,.12,.62)): bx('Patch',p_,(.07,.09,.09),CLOTH,(R(10),0,R(20)),.008)
    for x,y in((.15,-.18),(-.16,.28)): lathe('Trouser cuff','R',(x,y,.16),(x,y,.24),[(0,.06),(1,.055)],LEATHER,8)
    prev={o.name for o in bpy.data.objects}
    lb('Hips',(0,0,.88),(.16,.12,.11),LEATHER)
    # baggy shirt over a sunken chest, rope belt, bib-and-braces
    lb('Belly',(0,-.04,1.03),(.165,.13,.15),CLOTH); lb('Chest',(0,-.06,1.22),(.19,.135,.15),CLOTH,(R(20),0,0))
    for i,a in enumerate((-1.2,-.4,.4,1.2,2.4,3.6)): rg('Shirt tail',(.16*math.sin(a),-.12*math.cos(a)-.02,.98),.14,.22,CLOTH,i+3,(R(-12),0,a),2,3,.35)
    bx('Bib',(0,-.19,1.1),(.2,.03,.2),LEATHER,(R(-12),0,0),.012)
    for x in(1,-1): tb('Brace',[(.07*x,-.2,1.2),(.1*x,-.17,1.33),(.1*x,0,1.38),(.08*x,.15,1.22),(.07*x,.13,.95)],.013,LEATHER)
    for x in(1,-1): lb('Brace button',(.07*x,-.21,1.19),(.012,.01,.012),BONE,seg=6,rings=4)
    ring((0,0,.94),.17,.13,STRING,.014,10); tb('Rope end',[(.06,-.13,.94),(.08,-.15,.82),(.06,-.13,.74)],.011,STRING)
    # straw poking out of collar, cuffs and hems: a hint of the scarecrow curse
    for i in range(7): a=-1.3+i*.43; p=Vector((math.sin(a)*.12,-.06-math.cos(a)*.09,1.37)); cone('Straw',tuple(p),tuple(p+Vector((math.sin(a)*.06,-math.cos(a)*.04,.06+.02*(i%2)))),.008,HAY,4)
    for i in range(5): a=-1+i*.5; p=Vector((math.sin(a)*.14,-.1-math.cos(a)*.08,.92)); cone('Straw',tuple(p),tuple(p+Vector((math.sin(a)*.04,-.04,-.12))),.008,HAY,4)
    lb('Neck',(0,-.12,1.36),(.055,.055,.07),SICK,seg=10,rings=6)
    # sickly head, drooping forward, boils and a weeping eye
    hc=(0,-.19,1.47); face(hc,1.,SICK,.7,-.6,STRING,EYE)
    for p_,s_ in(((.07,-.24,1.5),.016),((-.05,-.27,1.42),.012),((.03,-.23,1.56),.013),((-.08,-.2,1.51),.011)): lb('Boil',p_,(s_,s_*.8,s_),MOSS,seg=8,rings=5)
    tb('Tear',[(.033,-.275,1.475),(.036,-.283,1.44),(.03,-.28,1.41)],.005,MOSS)
    for i in range(6): a=-1.1+.44*i; lb('Lank hair',(math.sin(a)*.085,-.17-math.cos(a)*.06+.04,1.48),(.025,.03,.06),DIRT,seg=8,rings=5)
    # wide straw hat, ragged, a bite out of the brim
    hb=lathe('Hat brim','R',(0,-.17,1.535),(0,-.17,1.555),[(0,.25),(.5,.24),(1,.11)],THATCH,18)
    for i in range(18):
        if i in(3,4): hb.data.vertices[i].co.x*=.75; hb.data.vertices[i].co.y=hb.data.vertices[i].co.y*.75
    lathe('Hat crown','R',(0,-.17,1.54),(.01,-.16,1.66),[(0,.11),(.6,.1),(.9,.08),(1,.03)],THATCH,12)
    ring((0,-.17,1.565),.105,.105,LEATHER,.008,10,.004)
    for a,sz in((2.2,.05),(4.0,.035),(5.3,.04)): lb('Hat hole',(math.cos(a)*.18,-.17+math.sin(a)*.18,1.552),(sz,sz*.8,.012),HOLE,seg=8,rings=4)
    bx('Shirt patch',(-.1,-.17,1.2),(.08,.02,.08),HAY,(R(20),0,R(12)),.006); bx('Shirt patch',(.12,.12,1.18),(.09,.02,.07),LEATHER,(R(-15),0,R(-20)),.006)
    for i in range(10): a=i/10*math.tau+.3; p=Vector((math.cos(a)*.23,-.17+math.sin(a)*.23,1.54)); cone('Hat straw',tuple(p),tuple(p+Vector((math.cos(a)*.06,math.sin(a)*.06,-.02))),.01,HAY,4)
    # pitchfork thrust forward, both hands
    butt=Vector((.24,.32,.8)); tip=Vector((-.1,-.95,1.12)); d=(tip-butt).normalized()
    tb('Fork shaft',[tuple(butt),tuple(tip)],.025,WOOD); lb('Shaft knot',tuple(butt.lerp(tip,.4)),(.026,.026,.026),WOOD,seg=6,rings=4)
    side=d.cross(Vector((0,0,1))).normalized(); fb=tip+d*.02
    bx('Fork bar',tuple(fb),(.22,.03,.03),RUST,tuple(Matrix((side,d,side.cross(d))).transposed().to_euler()),.008)
    ring(tuple(tip-d*.04),.025,.025,STRING,.007,6,0)
    for k,ln in((-1,.32),(0,.36),(1,.24)):
        b0=fb+side*.1*k; tb('Tine',[tuple(b0),tuple(b0+d*.12+side*.01*k),tuple(b0+d*ln+Vector((0,0,.015*(k==1))))],.009,RUST,[1,1,.4])
    h1=butt.lerp(tip,.32); h2=butt.lerp(tip,.62)
    arm((.19,-.06,1.3),(.3,-.02,1.08),tuple(h1+Vector((.02,0,-.04))),CLOTH,SICK,.9,SICK)
    arm((-.19,-.07,1.3),(-.3,-.25,1.12),tuple(h2+Vector((-.02,0,-.04))),CLOTH,SICK,.9,SICK)
    for p in(h1+Vector((.06,.08,-.02)),h2+Vector((-.06,.08,-.02))):
        for i in range(3): cone('Cuff straw',tuple(p),tuple(p+Vector((q.uniform(-.06,.06),.06,q.uniform(-.06,.0)))),.007,HAY,4)
    for x,p in((1,(.27,-.02,1.1)),(-1,(-.29,-.2,1.12))): rg('Sleeve rag',p,.1,.16,CLOTH,int(5+x),(0,0,0),2,3,.4)
    tilt(grabbed(prev),(0,0,.86),14,.04)
    finish(KEY,H,.6)

# =====================================================================================================
if KEY=='bandit_archer':
    H=1.75
    # side-on archer's stance, aiming at -Y. Cutthroat's kit: pale shirt, leather vest, red cloth
    leg((.08,-.04,.88),(.14,-.24,.5),(.14,-.3,.1),CLOTH,CLOTH,LEATHER,1.08,.12)
    leg((-.08,.04,.88),(-.14,.18,.5),(-.15,.3,.1),CLOTH,CLOTH,LEATHER,1.08,.12,(-.6,-.8))
    for x,y in((.14,-.28),(-.15,.28)): lathe('Boot cuff','R',(x,y,.17),(x,y,.25),[(0,.058),(1,.062)],LEATHER,10)
    bx('Patch',(.17,-.2,.62),(.05,.09,.09),LEATHER,(R(15),0,R(60)),.01)
    lb('Hips',(0,0,.9),(.16,.12,.11),CLOTH)
    yaw=R(62)
    def rz(p,c=(0,0,0)): v=Vector(p)-Vector(c); v=Matrix.Rotation(yaw,3,'Z')@v; return tuple(v+Vector(c))
    prev={o.name for o in bpy.data.objects}
    lb('Belly',(0,-.03,1.04),(.16,.12,.14),PLASTER); lb('Chest',(0,-.03,1.24),(.2,.135,.15),PLASTER)
    lb('Traps',(0,.0,1.36),(.15,.09,.07),PLASTER)
    v=shell('Vest',(0,-.02,1.2),(.225,.165,.21),LEATHER,lambda v:(v.y<-.55 and abs(v.x)<.22) or v.z<-.75 or v.z>.85,.02,16,10)
    for i,a in enumerate((-.6,.6)): rg('Shirt tail',(.1*math.sin(a)*1.4,-.1*math.cos(a),.97),.14,.18,PLASTER,i+2,(R(-15),0,a),2,3)
    ring((0,0,.95),.17,.13,STRING,.015,10)
    for x in(1,-1): lb('Shoulder',(.2*x,0,1.32),(.08,.08,.08),PLASTER,seg=10,rings=6)
    # quiver across the back, arrows fanned
    qa=Vector((.1,.17,.95)); qb=Vector((-.12,.2,1.5)); qd=(qb-qa).normalized()
    lathe('Quiver','R',tuple(qa),tuple(qb),[(0,.05),(.05,.065),(.9,.07),(1,.075)],LEATHER,10)
    lathe('Quiver rim','R',tuple(qb-qd*.02),tuple(qb+qd*.01),[(0,.08),(1,.08)],DIRT,10)
    for i in range(6):
        o_=Vector(((i%3-1)*.03,(i//3-.5)*.03,0)); a0=qb+o_-qd*.05; a1=qb+o_+qd*(.16+.02*(i%2))+Vector((o_.x,0,0))
        tb('Arrow shaft',[tuple(a0),tuple(a1)],.006,WOOD)
        prism('Fletch',[(0,0),(.09,0),(.1,.025),(.02,.022)],.004,FEATHER,tuple(qd),(1,0,0),tuple(a1-qd*.1),.001)
    tb('Quiver strap',[(-.17,.05,1.45),(-.02,-.15,1.38),(.14,-.15,1.15),(.17,.02,.98),(.1,.15,.96)],.016,LEATHER)
    rg('Cloak',(0,.14,1.38),.34,.62,CLOTH,7,(R(14),0,math.pi),4,5,.3)
    for o in grabbed(prev):
        upd(); o.matrix_world=Matrix.Rotation(yaw,4,'Z')@o.matrix_world
    lsh=Vector(rz((-.2,0,1.33))); rsh=Vector(rz((.2,0,1.33)))
    # left (bow) arm straight out toward -Y, right drawing to the cheek
    grip=Vector((-.06,-.72,1.42)); arm(tuple(lsh),tuple(lsh.lerp(grip,.5)+Vector((-.03,0,.02))),tuple(grip+Vector((0,.05,0))),PLASTER,SKIN,.95,LEATHER)
    lathe('Bracer','R',tuple(lsh.lerp(grip,.62)),tuple(lsh.lerp(grip,.86)),[(0,.048),(1,.042)],LEATHER,10)
    hand=Vector((-.0,-.13,1.5)); el=Vector((.25,.02,1.47))
    arm(tuple(rsh),tuple(el),tuple(hand+Vector((.03,.03,0))),PLASTER,SKIN,.95,LEATHER)
    # the bow: short recurve, string pulled back to the hand
    up=Vector((.42,.1,1)).normalized(); bk=(Vector((0,1,0))-up*up.dot(Vector((0,1,0)))).normalized()
    pts=[]
    for i in range(9):
        t=(i/8-.5)*2; pts.append(tuple(grip+up*t*.5+bk*(.2*(t*t))-bk*(.07*t**4)))
    tb('Bow',pts,.024,WOOD,[.5,.8,1,1.2,1.3,1.2,1,.8,.5]); lathe('Bow grip','R',tuple(grip-up*.06),tuple(grip+up*.06),[(0,.024),(1,.024)],LEATHER,8)
    top=Vector(pts[0]); bot=Vector(pts[-1])
    tb('String',[tuple(top),tuple(hand)],.003,STRING); tb('String',[tuple(hand),tuple(bot)],.003,STRING)
    ad=(grip-hand).normalized(); a_end=grip+ad*.12
    tb('Arrow',[tuple(hand-ad*.03),tuple(a_end)],.01,WOOD); cone('Arrowhead',tuple(a_end),tuple(a_end+ad*.11),.026,STEEL,4,.35)
    sd=ad.cross(Vector((0,0,1))).normalized()
    for vv in(Vector((0,0,1)),sd,-sd): prism('Fletch',[(0,0),(.1,0),(.11,.03),(.02,.026)],.004,FEATHER,tuple(-ad),tuple(vv),tuple(hand+ad*.12),.001)
    # head turned down the arrow, hood and red half-mask (the cutthroat's colour)
    hc=Vector((.0,-.06,1.6)); lathe('Neck','R',(0,-.02,1.36),tuple(hc+Vector((0,.02,-.08))),[(0,.055),(1,.05)],SKIN,10)
    face(tuple(hc),1.03,SKIN,0,.9)
    shell('Mask',tuple(hc+Vector((0,.005,-.04))),(.098,.112,.07),ROBE,lambda v:v.z>.25,.03,16,10)
    shell('Hood',tuple(hc+Vector((0,.03,.03))),(.13,.14,.145),CLOTH,lambda v:v.y<-.5 and v.z>-.7 and v.z<.65,.018,16,10)
    cone('Hood tip',tuple(hc+Vector((0,.1,.11))),tuple(hc+Vector((0,.3,.05))),.07,CLOTH,8,.4)
    rg('Hood drape',tuple(hc+Vector((0,.12,-.02))),.2,.3,CLOTH,9,(R(20),0,math.pi),3,3,.3)
    rg('Mask tail',tuple(hc+Vector((.0,.11,-.04))),.05,.26,ROBE,4,(R(35),0,R(165)),2,3)
    bx('Sheath',(-.15,.04,.84),(.045,.035,.2),LEATHER,(0,R(15),0),.012); bx('Pouch',(.16,-.04,.86),(.06,.05,.08),LEATHER,(0,0,R(-30)),.012)
    finish(KEY,H,.6)

# =====================================================================================================
if KEY=='acolyte':
    H=1.8; q=random.Random(5)
    def barnacles(c,rad,n,seed=1,m=None):
        qq=random.Random(seed)
        for i in range(n):
            d=Vector((qq.uniform(-1,1),qq.uniform(-1,1),qq.uniform(-.2,1))).normalized(); p=Vector(c)+Vector((d.x*rad[0],d.y*rad[1],d.z*rad[2])); r=qq.uniform(.018,.032)
            lathe('Barnacle','R',tuple(p-d*.01),tuple(p+d*r*1.3),[(0,r),(.6,r*.75),(.9,r*.45),(1,r*.3)],m or STONE,6)
    def kelp(top,length,seed,sway=(0,0)):
        qq=random.Random(seed); x,y,z=top; pts=[]
        for i in range(6): t=i/5; pts.append((x+math.sin(t*5+seed)*.04+sway[0]*t,y+sway[1]*t+math.cos(t*4+seed)*.03,z-length*t))
        tb('Kelp',pts,.016,LEAF,[1.2,1,1,.9,.7,.3])
    # bare feet under a sodden robe that clings and drips
    for x,y in((.1,-.12),(-.1,.06)): lb('Foot',(x,y-.05,.04),(.05,.11,.04),PLASTER,seg=10,rings=6)
    rb=lathe('Robe','R',(0,.03,.05),(0,-.03,1.32),[(0,.25),(.06,.235),(.3,.2),(.65,.17),(1,.16)],CLOTH,18,.85)
    for i in range(18): vv=rb.data.vertices[i]; vv.co.z+=q.choice((0,.04,.09,.12))*(1 if i%2 else .5)
    for i in range(10): a=i/10*math.tau; rg('Wet hem',(math.sin(a)*.22,.03-math.cos(a)*.19,.26),.13,.24,CLOTH,i+20,(R(-4),0,a+math.pi),2,3,.1,.0)
    for i in range(9): a=i/9*math.tau+.2; rg('Slime hem',(math.sin(a)*.245,.03-math.cos(a)*.215,.5),.13,.4,MOSS,i+80,(R(-3),0,a+math.pi),2,3,.2,.0)
    for i in range(7):
        a=i/7*math.tau+.2; tb('Wet fold',[(math.sin(a)*.17,.0-math.cos(a)*.145,1.22),(math.sin(a)*.2,.0-math.cos(a)*.175,.8),(math.sin(a)*.245,.03-math.cos(a)*.21,.3),(math.sin(a)*.26,.03-math.cos(a)*.225,.1)],.025,CLOTH,[.4,1,1.2,1])
    for p_,a_ in(((.2,-.1,1.0),0),((-.18,-.12,.75),1),((.05,-.24,.6),2)): ico('Coral',p_,(.04,.03,.05),TILE,1,(a_,a_*2,0))
    shell('Cowl',(0,.08,1.36),(.17,.13,.11),CLOTH,lambda v:v.y<-.2,.03,14,8)
    for k in(1,-1): rg('Weed drape',(.17*k,.0,1.36),.09,.5,LEAF,90+k,(0,0,R(90*k)),2,4,.3,.04)
    rg('Weed drape',(0,.14,1.34),.3,.7,MOSS,95,(R(6),0,math.pi),4,5,.3,.04)
    # under-tunic, rope cincture, a sodden stole with brass ends
    lb('Chest',(0,-.03,1.2),(.18,.13,.16),CLOTH)
    rg('Front panel',(0,-.16,1.2),.14,.95,SAND,3,(R(-4),0,0),3,6,.2,.0)
    ring((0,-.01,.98),.18,.14,STRING,.015,10)
    for k in(1,-1): tb('Cord end',[(.07*k,-.15,.98),(.09*k,-.18,.8),(.08*k,-.17,.66)],.011,STRING); lb('Cord knot',(.08*k,-.17,.65),(.018,.018,.022),STRING,seg=6,rings=4)
    for k in(1,-1): rg('Stole',(.075*k,-.15,1.32),.065,.66,ROBE,7+k,(R(-6+4*k),0,R(4*k)),2,6,.2,.02); bx('Stole end',(.075*k+.01*k,-.2,.72),(.07,.015,.05),BRASS,(R(-6),0,0),.006)
    lathe('Collar','R',(0,-.03,1.3),(0,-.04,1.36),[(0,.15),(1,.08)],SAND,14)
    # barnacles, weed and mussels encrusting the shoulders and hem
    barnacles((.17,-.02,1.3),(.06,.08,.04),6,1); barnacles((-.16,.0,1.3),(.05,.08,.04),4,2); barnacles((.1,-.12,.4),(.12,.04,.12),5,3); barnacles((0,.16,1.1),(.1,.04,.1),4,4)
    for i,(p,l) in enumerate((((.18,-.06,1.3),.45),((-.14,.1,1.32),.55),((.04,.18,1.25),.5),((-.2,-.05,.7),.3),((.21,.0,.6),.25))): kelp(p,l,i+2)
    for p in((.2,.05,.9),(-.19,.08,.82)): lb('Mussel',p,(.03,.015,.045),OBSIDIAN,(0,0,R(30)),seg=8,rings=5)
    # head: shaved, bloated, milky eyes, waterlogged
    lb('Neck',(0,-.06,1.38),(.055,.055,.07),PLASTER,seg=10,rings=6)
    hc=(0,-.1,1.52); face(hc,1.04,PLASTER,.5,.3,MARBLE,False,True,1.,1.1)
    barnacles((0,-.08,1.58),(.08,.09,.05),3,9)
    tb('Head weed',[(.05,-.09,1.63),(.09,-.11,1.58),(.11,-.12,1.45),(.1,-.12,1.34)],.012,LEAF,[1,1,.8,.4])
    # arms: right raises the curved ritual knife, left cradles a cracked offering bowl
    h=arm((-.19,-.03,1.3),(-.32,-.12,1.36),(-.26,-.3,1.6),CLOTH,PLASTER,.9,PLASTER)
    rg('Sleeve',(-.3,-.12,1.36),.13,.25,CLOTH,31,(R(-20),0,0),3,3,.5,.0)
    ku=Vector((.15,-.35,1)).normalized(); kp=h+Vector((0,-.01,.04))
    lathe('Knife grip','R',tuple(kp-ku*.07),tuple(kp+ku*.05),[(0,.016),(1,.016)],BONE,8); lb('Knife pommel',tuple(kp-ku*.08),(.02,.02,.02),BRASS,seg=6,rings=4)
    kd=ku.cross(Vector((1,0,0))).normalized()
    # a sickle-curved blade: outer arc then inner arc back, sweeping to one side
    outer=[(-.17+.17*math.cos(a_), .17*math.sin(a_)) for a_ in [math.radians(x) for x in range(0,125,15)]]
    inner=[(-.17+.12*math.cos(a_)+.02, .125*math.sin(a_)+.01) for a_ in [math.radians(x) for x in range(115,-1,-15)]]
    crescent=[(o[0]+.0,o[1]) for o in outer]+inner
    prism('Ritual knife',crescent,.01,STEEL,tuple(kd),tuple(ku),tuple(kp+ku*.05),.003)
    for i in range(3): lb('Blade rune',tuple(kp+ku*(.1+.04*i)+kd*.025),(.008,.008,.008),BRASS,seg=6,rings=4)
    bx('Knife guard',tuple(kp+ku*.05),(.06,.02,.015),BRASS,tuple(ku.to_track_quat('Z','Y').to_euler()),.004)
    h=arm((.19,-.03,1.3),(.3,-.12,1.08),(.12,-.28,1.06),CLOTH,PLASTER,.9,PLASTER)
    rg('Sleeve',(.29,-.12,1.08),.13,.25,CLOTH,32,(R(-10),0,0),3,3,.5,.0)
    bw=h+Vector((-.04,-.02,.0)); lathe('Offering bowl','R',tuple(bw+Vector((0,0,-.03))),tuple(bw+Vector((0,0,.04))),[(0,.03),(.3,.07),(1,.09)],STONE,12)
    lb('Bowl water',tuple(bw+Vector((0,0,.03))),(.075,.075,.008),ICE,seg=10,rings=5)
    finish(KEY,H,.55)

# =====================================================================================================
if KEY=='blowgunner':
    H=1.7; q=random.Random(6)
    # low, balanced crouch: weight on the back foot, lean into the shot
    leg((.09,-.02,.8),(.17,-.3,.5),(.16,-.3,.08),SKIN,SKIN,SKIN,.92,.11)
    leg((-.09,.02,.8),(-.18,.1,.4),(-.2,.3,.08),SKIN,SKIN,SKIN,.92,.11,(.3,-1))
    for x,y,z in((.165,-.3,.17),(-.19,.27,.17)): ring((x,y,z),.045,.045,BARK,.01,8,.004)
    for kn in((.17,-.32,.5),(-.18,.08,.4)): bx('Knee wrap',kn,(.11,.06,.08),BARK,(0,0,0),.02)
    for a_,b_ in((((.17,-.32,.5)),(.16,-.3,.12)),(((-.18,.1,.4)),(-.2,.3,.12))):
        m_=Vector(a_).lerp(Vector(b_),.5); lathe('Shin guard','R',tuple(m_+Vector((0,0,-.1))),tuple(m_+Vector((0,0,.1))),[(0,.05),(1,.057)],BARK,8)
    for a_,b_ in():
        for k in range(2): tb('Leg paint',[tuple(Vector(a_).lerp(Vector(b_),.35+.2*k)+Vector((0,-.07,0))),tuple(Vector(a_).lerp(Vector(b_),.4+.2*k)+Vector((.06,-.05,0)))],.012,OBSIDIAN,[1,.4])
    prev={o.name for o in bpy.data.objects}
    lb('Hips',(0,0,.82),(.14,.11,.1),SKIN)
    # leaf-and-bark skirt, a woven belt with the dart pouch and a gourd
    for i in range(8): a=i/8*math.tau; rg('Leaf skirt',(math.sin(a)*.16,-math.cos(a)*.13,.92),.13,.36,LEAF if i%3 else MOSS,i+40,(R(14),0,a+math.pi),2,4,.5,.0)
    ring((0,0,.9),.155,.125,BARK,.02,10,.01)
    bx('Dart pouch',(.16,-.05,.84),(.06,.05,.12),BARK,(0,R(10),R(-20)),.015)
    for i in range(5): tb('Dart',[(.15+.012*(i-2),-.05+.006*i,.9),(.15+.015*(i-2),-.05+.006*i,.97)],.004,BONE); lb('Dart tuft',(.15+.015*(i-2),-.05+.006*i,.975),(.01,.01,.012),FEATHER if i%2 else STRING,seg=6,rings=4)
    lathe('Gourd','R',(-.17,.06,.72),(-.17,.06,.88),[(0,.03),(.3,.06),(.55,.055),(.7,.03),(1,.02)],THATCH,10); bx('Gourd plug',(-.17,.06,.89),(.025,.025,.02),WOOD,bevel=.004)
    # lean, wiry torso with white clay paint
    lb('Belly',(0,-.03,1.0),(.13,.1,.13),SKIN); lb('Chest',(0,-.05,1.18),(.17,.115,.13),SKIN,(R(15),0,0))
    for x in(1,-1): lb('Pec',(.075*x,-.15,1.2),(.075,.04,.05),SKIN,seg=10,rings=6); lb('Shoulder',(.17*x,-.04,1.27),(.07,.07,.07),SKIN,seg=10,rings=6)
    for k in range(2): tb('Clay paint',[(-.13,-.13,1.24-.06*k),(0,-.18,1.2-.06*k),(.13,-.13,1.24-.06*k)],.008,MARBLE,[.4,1,.4])
    for k in(1,-1): tb('Clay dots',[(.1*k,-.1,1.05),(.12*k,-.08,.98)],.009,MARBLE,[1,.3])
    # bone and seed necklace
    for i in range(11): a=-1.2+2.4*i/10; p=(math.sin(a)*.12,-.08-math.cos(a)*.1,1.28-.03*math.cos(a));
    tb('Necklace',[(math.sin(-1.2+2.4*i/10)*.12,-.06-math.cos(-1.2+2.4*i/10)*.1,1.3-.05*math.cos(-1.2+2.4*i/10)) for i in range(11)],.006,STRING)
    for i in range(7): a=-.9+1.8*i/6; p=Vector((math.sin(a)*.12,-.06-math.cos(a)*.1,1.25-.05*math.cos(a))); cone('Tooth',tuple(p),tuple(p+Vector((0,-.01,-.05))),.01,BONE if i%2 else WOOD,4)
    tilt(grabbed(prev),(0,0,.82),22,.02)
    # head: lean face, red-ochre mask band across the eyes, hair bound up with a feather crest
    hc=Vector((0,-.28,1.42))
    lathe('Neck','R',(0,-.18,1.3),tuple(hc+Vector((0,.03,-.08))),[(0,.05),(1,.045)],SKIN,10)
    face(tuple(hc),.98,SKIN,0,.5)
    shell('Ochre band',tuple(hc+Vector((0,.012,.01))),(.093,.106,.11),TILE,lambda v:abs(v.z-.08)>.2,.01,16,12)
    lb('Hair',tuple(hc+Vector((0,.03,.04))),(.092,.1,.09),HOLE,seg=12,rings=7); lb('Topknot',tuple(hc+Vector((0,.08,.13))),(.05,.05,.06),HOLE,seg=10,rings=6)
    ring(tuple(hc+Vector((0,.08,.1))),.042,.042,BARK,.01,8,.003)
    for i in range(5): a=(i-2)*.35; p=hc+Vector((0,.09,.16)); prism('Crest feather',[(0,0),(.015,.06),(.012,.2),(0,.25),(-.012,.2),(-.015,.06)],.004,FEATHER if i!=2 else LEAF,(math.cos(a),0,math.sin(a)*.3),(math.sin(a)*.6,.5,.8),tuple(p),.002)
    for x in(1,-1): lb('Earplug',tuple(hc+Vector((.088*x,.0,-.03))),(.008,.018,.018),BONE,seg=6,rings=4)
    # blowgun raised to the mouth, held with both hands, aimed slightly down at the target
    mouth=hc+Vector((0,-.11,-.055)); gd=Vector((.04,-1,-.12)).normalized(); gE=mouth+gd*1.45
    tb('Blowgun',[tuple(mouth+gd*.01),tuple(gE)],.018,BARK); lathe('Mouthpiece','R',tuple(mouth),tuple(mouth+gd*.06),[(0,.024),(1,.022)],BONE,8)
    for t in(.35,.7,.98): c_=mouth+gd*1.45*t; lathe('Gun band','R',tuple(c_-gd*.02),tuple(c_+gd*.02),[(0,.023),(1,.023)],STRING if t<.9 else BONE,8)
    rg('Gun tassel',tuple(mouth+gd*1.2+Vector((0,0,-.015))),.03,.14,FEATHER,7,(0,0,0),2,3,.3)
    sd=gd.cross(Vector((0,0,1))).normalized()
    h1=mouth+gd*.24; h2=mouth+gd*.55
    arm_to((.17,-.12,1.32),(.24,-.3,1.18),tuple(h1+Vector((0,0,-.028))),SKIN,SKIN,.85)
    arm_to((-.17,-.12,1.32),(-.24,-.45,1.2),tuple(h2+Vector((0,0,-.028))),SKIN,SKIN,.85)
    for a_,b_ in(((.24,-.3,1.18),h1),((-.24,-.45,1.2),h2)):
        m_=Vector(a_).lerp(b_,.55); d_=(b_-Vector(a_)).normalized(); lathe('Bark bracer','R',tuple(m_-d_*.06),tuple(m_+d_*.07),[(0,.047),(1,.04)],BARK,8)
        tb('Arm paint',[tuple(Vector(a_).lerp(b_,.15)+Vector((0,0,.04))),tuple(Vector(a_).lerp(b_,.35)+Vector((0,0,.04)))],.012,OBSIDIAN,[1,.4])
    for a_,b_ in(((.17,-.12,1.32),(.24,-.3,1.18)),((-.17,-.12,1.32),(-.24,-.45,1.2)),((.09,-.02,.8),(.17,-.3,.5)),((-.09,.02,.8),(-.18,.1,.4))):
        for t_ in(.45,.62):
            c_=Vector(a_).lerp(Vector(b_),t_); d_=(Vector(b_)-Vector(a_)).normalized(); rr=.058 if a_[2]>1 else .08
            lathe('Paint band','R',tuple(c_-d_*.015),tuple(c_+d_*.015),[(0,rr),(1,rr)],OBSIDIAN if t_<.5 else MARBLE,10)
    tb('Chest strap',[(.15,-.2,1.33),(.0,-.27,1.18),(-.15,-.14,.98)],.018,BARK)
    lathe('Dart tube','R',(-.18,.17,.98),(.12,.02,1.52),[(0,.04),(.05,.045),(.95,.045),(1,.04)],THATCH,10)
    for t_ in(.2,.5,.8): c_=Vector((-.18,.17,.98)).lerp(Vector((.12,.02,1.52)),t_); ring(tuple(c_),.05,.05,BARK,.008,8,.0)
    bx('Tube cap',(.13,.015,1.54),(.07,.07,.04),BARK,(R(-10),R(30),0),.01)
    for k in(1,-1):
        for z_ in(1.4,1.47): lb('Clay dot',(.062*k,-.348,z_-.03),(.008,.004,.008),MARBLE,seg=6,rings=4)
    # leaf-fibre shoulder cape: jungle camouflage over the back
    for i in range(7): a=(i/6-.5)*2.6; rg('Leaf cape',(math.sin(a)*.17,-.08+math.cos(a)*.1,1.4),.13,.36,LEAF if i%2 else MOSS,i+100,(R(30),0,a+math.pi),2,4,.6,.05)
    finish(KEY,H,.9)

# =====================================================================================================
if KEY=='axe_thrower':
    H=2.0; q=random.Random(12)
    # long lunge: left foot planted forward, right pushing off behind
    for x,hip,kn,an in((-1,(-.12,-.02,.92),(-.2,-.32,.52),(-.22,-.36,.12)),(1,(.12,.03,.92),(.2,.22,.5),(.24,.46,.14))):
        limb('Thigh',hip,kn,.1,.08,LEATHER,10); limb('Shin',kn,an,.075,.06,LEATHER,10); lb('Knee pad',(kn[0],kn[1]-.05,kn[2]),(.065,.045,.07),RUST,seg=8,rings=6)
        lb('Fur boot',(an[0],an[1],.18),(.09,.09,.12),BARK,seg=10,rings=7); lb('Foot',(an[0],an[1]-.06,.05),(.08,.13,.05),LEATHER,seg=10,rings=6)
        ring((an[0],an[1],.15),.093,.093,LEATHER,.011,8); lb('Boot cuff',(an[0],an[1],.28),(.095,.095,.04),DIRT,seg=10,rings=6)
    lb('Hips',(0,0,.95),(.2,.15,.12),LEATHER)
    prev={o.name for o in bpy.data.objects}
    # short fur kilt and a belt loaded with spare hand axes
    for i in range(7): a_=i/7*math.tau; rg('Fur kilt',(math.sin(a_)*.23,-math.cos(a_)*.18,1.0),.2,.34,BARK if i%2 else DIRT,i,(R(20),0,a_+math.pi),3,4,.35)
    ring((0,0,1.02),.23,.18,LEATHER,.028,12)
    lb('Buckle',(0,-.2,1.02),(.04,.025,.045),BRASS,seg=8,rings=5)
    for i,a in enumerate((1.1,2.0,-1.6)):
        g=Vector((math.sin(a)*.26,-math.cos(a)*.21,.98)); handaxe(tuple(g-Vector((0,0,.3))),(math.sin(a)*.15,-math.cos(a)*.15,1),(math.sin(a+1.57),-math.cos(a+1.57),0),.36,1.05)
    # bare wiry torso: leaner than the raider, a fur shoulder pelt on one side and a crossing bandolier
    lb('Gut',(0,-.03,1.15),(.2,.15,.14),SKIN)
    lb('Chest',(0,-.02,1.36),(.27,.17,.16),SKIN,(R(-10),0,R(-10)))
    for x in(-1,1): lb('Pec',(.11*x,-.15,1.38),(.11,.05,.075),SKIN,(R(10),0,0))
    for i in range(3): lb('Abs',(0,-.17,1.23-.055*i),(.075,.025,.025),SKIN,seg=10,rings=6)
    lb('Traps',(0,.04,1.5),(.19,.11,.07),SKIN)
    for k in range(2): tb('War paint',[(.24,-.1,1.45-.06*k),(.1,-.19,1.42-.06*k),(-.04,-.2,1.4-.06*k)],.012,OBSIDIAN,[1,.8,.2])
    tb('Scar',[(-.18,-.15,1.3),(-.05,-.19,1.18)],.007,ROBE)
    tb('Bandolier',[(-.24,-.05,1.52),(-.05,-.2,1.36),(.17,-.17,1.12),(.22,.05,1.05),(.08,.18,1.2),(-.18,.15,1.48)],.022,LEATHER)
    for t in(.25,.45): bx('Bandolier loop',(-.24+.41*t*1.5,-.1-.1*t,1.47-.35*t),(.05,.03,.05),RUST,bevel=.006)
    fur((-.24,.02,0),.12,1.57,6,.12,[DIRT,BARK,LEATHER],.045)
    rg('Pelt tail',(-.25,.12,1.55),.2,.5,DIRT,3,(R(14),0,math.pi*.9),3,4,.2)
    # head: braided hair and beard, fur band, no helm
    hc=Vector((-.03,-.08,1.7))
    lathe('Neck','R',(0,-.02,1.5),tuple(hc+Vector((0,.02,-.07))),[(0,.075),(1,.065)],SKIN,10)
    face(tuple(hc),1.08,SKIN,1.,1.)
    tb('Face paint',[tuple(hc+Vector((-.07,-.07,.012))),tuple(hc+Vector((.07,-.07,.012)))],.012,OBSIDIAN)
    lb('Hair',tuple(hc+Vector((0,.03,.05))),(.098,.105,.09),LEATHER,seg=12,rings=7)
    ring(tuple(hc+Vector((0,.01,.05))),.097,.108,DIRT,.02,12,.004)
    for x in(-1,1): tb('Hair braid',[tuple(hc+Vector((.08*x,.05,.02))),tuple(hc+Vector((.1*x,.08,-.1))),tuple(hc+Vector((.09*x,.1,-.2)))],.018,LEATHER,[1,.8,.5]); lb('Braid ring',tuple(hc+Vector((.1*x,.085,-.12))),(.022,.022,.016),BRASS,seg=8,rings=5)
    tb('Hair tail',[tuple(hc+Vector((0,.09,.05))),tuple(hc+Vector((0,.18,-.05))),tuple(hc+Vector((.02,.2,-.2)))],.03,LEATHER,[1,.8,.3])
    lb('Beard mass',tuple(hc+Vector((0,-.065,-.085))),(.075,.055,.07),LEATHER,seg=10,rings=6)
    for i in range(5): a_=(i-2)*.32; p=hc+Vector((math.sin(a_)*.065,-math.cos(a_)*.06-.025,-.07)); cone('Beard',tuple(p),tuple(p+Vector((math.sin(a_)*.03,-.04,-.15-.03*(i%2)))),.032,LEATHER,6)
    # right arm wound back above the head with the axe; left arm pointing at the target
    for x,sh,el,wr in((1,(.27,.02,1.5),(.42,.18,1.66),(.28,.3,1.9)),(-1,(-.27,-.02,1.5),(-.42,-.24,1.52),(-.5,-.5,1.56))):
        lb('Shoulder',sh,(.1,.1,.1),SKIN,seg=10,rings=7)
        limb('Upper arm',sh,el,.075,.06,SKIN,10); limb('Forearm',el,wr,.06,.046,SKIN,10)
        lb('Bicep',tuple(Vector(sh).lerp(Vector(el),.45)),(.07,.07,.08),SKIN,seg=10,rings=6)
        m_=Vector(el).lerp(Vector(wr),.55); d_=(Vector(wr)-Vector(el)).normalized()
        lathe('Bracer','R',tuple(m_-d_*.07),tuple(m_+d_*.09),[(0,.062),(1,.055)],LEATHER,10)
        lb('Fist',tuple(Vector(wr)+d_*.03),(.05,.045,.05),SKIN,seg=10,rings=6)
    for i in range(3): cone('Finger',(-.52,-.54,1.56),(-.54+.02*(i-1),-.63,1.57+.01*i),.014,SKIN,5)
    tb('Arm paint',[(.31,.06,1.55),(.36,.12,1.6),(.4,.16,1.63)],.01,OBSIDIAN)
    handaxe((.27,.33,1.93),(-.05,.35,.9),(.9,0,.4),.46,1.45)
    tilt(grabbed(prev),(0,0,.95),-6,0,8)
    finish(KEY,H,.65)

# =====================================================================================================
if KEY=='canyon_brute':
    H=2.6; q=random.Random(21); HIDE=MOSS; BELLY=DEADWOOD; HIDE2=MOSS  # olive ogre-kin hide with a grey underside (SKIN read pink and doughy)
    # stubby trunk legs, wide stance, huge flat feet
    for x in(-1,1):
        hip=(.3*x,0,1.05); kn=(.42*x,-.14,.6); an=(.44*x,-.02,.14)
        limb('Thigh',hip,kn,.21,.17,HIDE,12); limb('Shin',kn,an,.17,.14,HIDE,12); lb('Knee',kn,(.15,.14,.15),HIDE,seg=12,rings=7)
        lb('Foot',(an[0],an[1]-.12,.08),(.17,.26,.1),HIDE,seg=12,rings=7)
        for k in range(3): lb('Toe',(an[0]+.07*(k-1),an[1]-.36,.06),(.05,.05,.045),HIDE,seg=7,rings=4); lb('Toenail',(an[0]+.07*(k-1),an[1]-.4,.07),(.03,.02,.025),BONE,seg=5,rings=3)
        ring((an[0],an[1],.25),.15,.15,LEATHER,.022,8,.01)
        bx('Shin wrap',(an[0],an[1]-.02,.38),(.3,.3,.14),LEATHER,(0,0,R(10*x)),.04)
    # belly, loincloth of stitched hides, rope belts
    lb('Hips',(0,.0,1.12),(.42,.32,.24),BELLY,seg=12,rings=8)
    lb('Belly',(0,-.14,1.38),(.5,.42,.42),BELLY,seg=12,rings=8); lb('Navel',(0,-.55,1.32),(.03,.02,.03),HOLE,seg=6,rings=4)
    rg('Loincloth',(0,-.38,1.12),.42,.62,LEATHER,3,(R(-10),0,0),4,5,.2); rg('Loincloth',(0,.3,1.15),.5,.6,LEATHER,4,(R(10),0,math.pi),4,5,.2)
    ring((0,-.02,1.12),.44,.36,LEATHER,.035,12,.02); ring((0,-.06,1.2),.47,.41,STRING,.022,12,.03)
    # massive hunched chest and shoulder hump, the head sunk forward below it
    lb('Chest',(0,-.08,1.8),(.62,.44,.4),BELLY,(R(25),0,0),seg=12,rings=8); lb('Hump',(0,.2,2.06),(.52,.38,.3),HIDE2,(R(30),0,0),seg=12,rings=8)
    for x in(-1,1): lb('Pec',(.26*x,-.4,1.78),(.24,.14,.17),BELLY,(R(20),0,0)); lb('Trap',(.28*x,.0,2.08),(.22,.2,.13),HIDE2)
    for i in range(5): lb('Spine nub',(0,.48-.04*i,2.18-.12*i),(.05,.04,.04),HIDE2,seg=8,rings=5)
    # red canyon clay daubed across the body
    for pts in([(-.5,-.42,1.7),(-.3,-.56,1.62),(-.1,-.6,1.58)],[(.28,-.58,1.55),(.45,-.48,1.45)],[(-.34,.42,2.0),(.0,.55,2.08),(.34,.42,2.0)],[(-.3,.3,2.25),(.0,.4,2.3),(.3,.3,2.25)]): tb('Clay',pts,.045,TILE,[.5,1,.5])
    for i,p in enumerate(((.2,-.5,1.35),(-.25,-.48,1.3),(0,-.56,1.48))): lb('Clay hand',p,(.06,.015,.06),TILE,seg=8,rings=5)
    rg('Back hide',(-.05,.3,2.2),.7,.75,LEATHER,12,(R(30),0,math.pi),4,5,.3,.05)
    for i in range(5): lb('Hide stitch',(-.3+.15*i,.42,2.15),(.02,.02,.04),STRING,seg=6,rings=4)
    # crude leather pauldron strapped with rope on the club side, a rock-and-rope necklace
    shell('Pauldron',(.56,.0,2.05),(.26,.26,.2),LEATHER,lambda v:v.z<-.3,.03,14,8)
    for i in range(3): tb('Pauldron stitch',[(.44+.1*i,-.2,2.12),(.46+.1*i,-.15,2.18)],.01,STRING)
    tb('Strap',[(.42,-.22,2.0),(.0,-.6,1.68),(-.48,-.38,1.55),(-.5,.22,1.7),(.4,.3,2.1)],.035,LEATHER)
    for i in range(5): a=-.9+.45*i; lb('Necklace rock',(math.sin(a)*.22,-.48-math.cos(a)*.05,2.0-.08*math.cos(a)),(.04,.035,.045),STONE,seg=6,rings=4)
    tb('Necklace',[(math.sin(-1.1+2.2*i/8)*.24,-.46-math.cos(-1.1+2.2*i/8)*.05,2.04-.1*math.cos(-1.1+2.2*i/8)) for i in range(9)],.012,STRING)
    # head: small for the body, heavy brow, underbite tusks, tiny ears, top-knot
    hc=Vector((0,-.52,2.06))
    lb('Head',tuple(hc),(.17,.17,.17),HIDE2); lb('Jaw',tuple(hc+Vector((0,-.08,-.1))),(.16,.12,.09),BELLY)
    lb('Brow ridge',tuple(hc+Vector((0,-.13,.06))),(.15,.06,.045),HIDE)
    for x in(-1,1):
        lb('Socket',tuple(hc+Vector((.055*x,-.15,.02))),(.032,.02,.022),HOLE,seg=8,rings=5); lb('Eye',tuple(hc+Vector((.055*x,-.16,.02))),(.012,.008,.01),EYE,seg=6,rings=4)
        cone('Tusk',tuple(hc+Vector((.07*x,-.19,-.13))),tuple(hc+Vector((.1*x,-.24,.02))),.032,BONE,6,.4)
        lb('Ear',tuple(hc+Vector((.17*x,-.0,.02))),(.03,.05,.04),HIDE,seg=8,rings=5)
        lb('Cheek',tuple(hc+Vector((.1*x,-.12,-.04))),(.06,.05,.05),HIDE,seg=8,rings=5)
    lb('Nose',tuple(hc+Vector((0,-.19,-.01))),(.045,.04,.04),HIDE,seg=8,rings=5)
    for x in(-1,1): lb('Nostril',tuple(hc+Vector((.02*x,-.215,-.025))),(.012,.01,.01),HOLE,seg=6,rings=4)
    lb('Mouth',tuple(hc+Vector((0,-.19,-.09))),(.08,.02,.012),HOLE,seg=8,rings=5)
    for x in(-1,1): lb('Brow hair',tuple(hc+Vector((.07*x,-.15,.09))),(.07,.03,.022),HOLE,(0,R(-15*x),0),seg=8,rings=5)
    for x in(-1,1): tb('Face clay',[tuple(hc+Vector((.05*x,-.18,.0))),tuple(hc+Vector((.12*x,-.13,-.06))),tuple(hc+Vector((.15*x,-.05,-.1)))],.02,TILE,[1,.8,.4])
    lb('Topknot',tuple(hc+Vector((0,.05,.17))),(.05,.05,.06),HOLE,seg=8,rings=5); ring(tuple(hc+Vector((0,.05,.14))),.04,.04,STRING,.012,6,.002)
    tb('Topknot tail',[tuple(hc+Vector((0,.08,.2))),tuple(hc+Vector((0,.2,.12))),tuple(hc+Vector((0,.25,-.05)))],.03,HOLE,[1,.7,.3])
    # arms: left hangs long, knuckles near the dirt; right rests the club on the shoulder
    for x,sh,el,wr in((-1,(-.66,-.05,1.95),(-.82,-.25,1.35),(-.72,-.42,.72)),(1,(.66,-.05,1.95),(.88,-.38,1.5),(.6,-.62,1.55))):
        lb('Shoulder',sh,(.25,.23,.23),HIDE2,seg=12,rings=8)
        lathe('Upper arm','R',sh,el,[(-.05,.15),(0,.18),(.35,.2),(.7,.17),(1,.14),(1.08,.1)],HIDE2,12)
        lathe('Forearm','R',el,wr,[(-.1,.1),(0,.15),(.3,.19),(.6,.16),(1,.12),(1.05,.09)],HIDE,12)
        d_=(Vector(wr)-Vector(el)).normalized(); lb('Fist',tuple(Vector(wr)+d_*.06),(.14,.13,.14),HIDE)
        lathe('Wrist wrap','R',tuple(Vector(wr)-d_*.12),tuple(Vector(wr)+d_*.0),[(0,.135),(1,.125)],LEATHER,10)
    for k in range(4): lb('Knuckle',(-.72+.05*(k-1.5),-.5,.56),(.045,.045,.04),HIDE,seg=8,rings=5)
    # the club: a tree limb with a boulder lashed to it
    g=Vector((.58,-.66,1.58)); top=Vector((.62,.5,2.42)); d=(top-g).normalized()
    lathe('Club haft','R',tuple(g-d*.25),tuple(top),[(0,.065),(.5,.08),(1,.1)],WOOD,10)
    for t in(.25,.6): lb('Haft knot',tuple(g.lerp(top,t)+Vector((.06,0,0))),(.04,.04,.04),WOOD,seg=6,rings=4)
    st=top+d*.08; ico('Club stone',tuple(st),(.27,.24,.3),STONE,2,(R(20),R(10),0)); ico('Club stone 2',tuple(st+Vector((.13,-.08,.14))),(.15,.13,.14),STONE,1); ico('Club stone 3',tuple(st+Vector((-.12,.06,.18))),(.12,.11,.12),STONE,1)
    for k in range(3): ring(tuple(st-d*(.1-.08*k)),.22-.03*k,.2-.03*k,LEATHER,.022,8,.03)
    tb('Lash',[tuple(st+Vector((-.27,0,-.05))),tuple(st+Vector((0,-.25,.1))),tuple(st+Vector((.27,0,.05))),tuple(st+Vector((0,.25,-.1)))],.02,LEATHER,cyc=True)
    # ---- polish: break up the smooth blobs. muscle lobes, creases, grime, calluses, hair, scars
    G=DIRT; GR=DIRT
    for x in(-1,1):
        tb('Delt split',[(.56*x,-.2,2.18),(.7*x,-.12,2.08),(.8*x,-.06,1.86)],.02,GR,[.3,1,.3])
        lb('Lat',(.48*x,.1,1.62),(.12,.22,.26),HIDE,(0,R(-15*x),0),seg=10,rings=6)
        for i in range(3): lb('Serratus',(.5*x,-.32+.02*i,1.72-.1*i),(.06,.07,.035),BELLY,(0,R(30*x),0),seg=8,rings=5)
        tb('Pec crease',[(.05*x,-.55,1.9),(.2*x,-.56,1.66),(.42*x,-.48,1.62)],.018,GR,[.4,1,.4])
        tb('Collar bone',[(.08*x,-.46,2.0),(.3*x,-.36,2.08),(.5*x,-.2,2.12)],.04,HIDE,[.6,1,.7])
        lb('Moss grime',(.42*x,.28,2.0),(.22,.16,.14),G,(R(30),0,R(20*x)),seg=10,rings=6)
        lb('Dust',(.44*x,-.1,.38),(.15,.15,.18),GR,seg=10,rings=6); lb('Dust',(.44*x,-.16,.1),(.17,.24,.07),GR,seg=10,rings=6)
        tb('Calf crease',[(.52*x,-.1,.56),(.56*x,-.0,.4)],.02,GR,[.4,1])
    tb('Vein',[(-.86,-.2,1.3),(-.88,-.3,1.1),(-.84,-.36,.95),(-.8,-.42,.82)],.016,HIDE,[.5,1,1,.4]); tb('Vein',[(.92,-.42,1.48),(.8,-.55,1.62),(.68,-.66,1.66)],.016,HIDE,[.5,1,.4])
    tb('Vein',[(-.82,-.12,1.75),(-.9,-.2,1.55),(-.9,-.24,1.42)],.018,HIDE,[.4,1,.4])
    # grime over the belly and the hump where the clay is not, scars across the chest and arm
    for p_,s_ in[((.3,-.5,1.18),(.16,.08,.14)),((-.36,-.44,1.45),(.14,.08,.12)),((0,.5,1.9),(.3,.14,.18)),((-.25,.35,2.3),(.2,.14,.1))]: lb('Grime',p_,s_,G if p_[1]>0 else GR,(0,0,0),10,6)
    for a_,b_ in[((-.42,-.58,1.95),(-.12,-.66,1.7)),((.2,-.62,1.75),(.45,-.52,1.9)),((-.9,-.3,1.25),(-.76,-.36,1.0))]: tb('Scar',[a_,tuple((Vector(a_)+Vector(b_))*.5+Vector((0,-.03,0))),b_],.01,ROBE,[.4,1,.4])
    # coarse black hair over the hump and shoulders, a rough beard under the jaw
    for i in range(16):
        a_=q.uniform(-1.4,1.4); z_=q.uniform(1.95,2.35); p_=Vector((math.sin(a_)*.48,.16+math.cos(a_)*.32,z_)); d_=Vector((math.sin(a_)*.6,.7,-.4)).normalized()
        cone('Back hair',tuple(p_),tuple(p_+d_*q.uniform(.12,.2)),.045,OBSIDIAN,4)
    for i in range(6): a_=(i-2.5)*.28; p_=hc+Vector((math.sin(a_)*.12,-.12-math.cos(a_)*.04,-.17)); cone('Beard',tuple(p_),tuple(p_+Vector((math.sin(a_)*.03,-.03,-.13))),.03,OBSIDIAN,5)
    # knuckles and hands calloused hard as the canyon, a crude bone plate strapped to the hanging forearm
    for k in range(4): lb('Callus',(-.72+.05*(k-1.5),-.53,.55),(.03,.025,.025),STONE,seg=6,rings=4)
    for k in range(3): lb('Callus',(.66+.04*k,-.72,1.6),(.03,.025,.025),STONE,seg=6,rings=4)
    prism('Bone bracer',[(-.08,-.14),(.08,-.14),(.1,.0),(.08,.14),(-.08,.14),(-.1,0)],.035,RUST,(0,-1,0),(-.15,0,1),(-.95,-.36,1.05),.008)
    for z_ in(.96,1.14): ring((-.8,-.34,z_),.14,.13,LEATHER,.016,8,.01)
    os.environ.setdefault('Q','.8')   # keep the export near the old triangle budget after the polish pieces
    finish(KEY,H,1.0)

# =====================================================================================================
def rune_staff(base,top,carve=GHOST):
    b=Vector(base); t=Vector(top); d=(t-b).normalized()
    lathe('Staff','R',tuple(b),tuple(t),[(0,.022),(.5,.026),(.92,.03),(1,.04)],WOOD,8)
    sd=d.cross(Vector((0,0,1))).normalized(); fw=sd.cross(d)
    for i,tt in enumerate((.45,.55,.65,.75)):
        p=b.lerp(t,tt)+fw*.028; bx('Staff rune',tuple(p),(.012,.006,.05),carve,tuple(Matrix((sd,fw,d)).transposed().to_euler()),.002)
    for tt in(.38,.83): p=b.lerp(t,tt); lathe('Staff binding','R',tuple(p-d*.02),tuple(p+d*.02),[(0,.031),(1,.031)],LEATHER,8)
    # forked antler crown holding a glowing rune stone
    for k in(1,-1):
        tb('Staff fork',[tuple(t),tuple(t+sd*.08*k+d*.1),tuple(t+sd*.1*k+d*.24),tuple(t+sd*.06*k+d*.32)],.016,BONE,[1,.9,.7,.4])
        cone('Fork tine',tuple(t+sd*.09*k+d*.14),tuple(t+sd*.18*k+d*.2),.012,BONE,5)
    st=t+d*.16; ico('Rune stone',tuple(st),(.055,.04,.065),STONE,1)
    for k in(-1,1): bx('Stone rune',tuple(st+fw*.035+sd*.012*k),(.008,.008,.07),carve,tuple(Matrix((sd,fw,d)).transposed().to_euler()),.002)
    bx('Stone rune',tuple(st+fw*.035),(.04,.008,.008),carve,tuple(Matrix((sd,fw,d)).transposed().to_euler()),.002)
    for k in(-1,1): tb('Charm cord',[tuple(t-d*.02+sd*.03*k),tuple(t-d*.12+sd*.05*k)],.004,STRING); prism('Charm feather',[(0,0),(.014,.04),(.01,.13),(0,.15),(-.01,.13),(-.014,.04)],.003,FEATHER,tuple(sd),tuple(-d),tuple(t-d*.12+sd*.05*k),.001)
    return st

if KEY=='rune_caller':
    H=2.05; q=random.Random(14)
    # stance: feet apart, one foot forward
    for x,hip,kn,an in((-1,(-.11,0,.9),(-.15,-.14,.5),(-.17,-.18,.12)),(1,(.11,0,.9),(.16,.06,.48),(.18,.12,.12))):
        limb('Thigh',hip,kn,.09,.07,LEATHER,10); limb('Shin',kn,an,.07,.055,LEATHER,10)
        lb('Fur boot',(an[0],an[1],.17),(.085,.085,.12),DIRT,seg=10,rings=7); lb('Foot',(an[0],an[1]-.06,.05),(.075,.12,.05),LEATHER,seg=10,rings=6)
        ring((an[0],an[1],.18),.088,.088,LEATHER,.01,8)
    # long fur cloak that falls to the calves, open at the front
    for i in range(9): a=(i/8-.5)*3.6; rg('Fur cloak',(math.sin(a)*.27,math.cos(a)*.21+.02,1.5),.25,1.2,DEADWOOD if i%2 else STONE,i+50,(R(6),0,a+math.pi),3,6,.35,.05)
    # robe and tunic under it
    lathe('Hide robe','R',(0,.02,.5),(0,-.02,1.3),[(0,.24),(.4,.2),(1,.17)],LEATHER,14,.85)
    for i in range(5): a=(i/4-.5)*2.4; rg('Robe strip',(math.sin(a)*.22,-math.cos(a)*.18,.62),.1,.22,LEATHER,i+60,(0,0,a+math.pi),2,3,.3)
    ring((0,0,1.0),.2,.16,LEATHER,.025,12)
    for i,a in enumerate((-.6,.2,.9)): p=(math.sin(a)*.21,-math.cos(a)*.17,.94); lb('Rune bone',p,(.02,.015,.05),BONE,seg=6,rings=4); bx('Bone rune',(p[0],p[1]-.016,p[2]),(.008,.004,.04),GHOST,bevel=.001)
    lb('Chest',(0,-.02,1.32),(.22,.15,.16),SKIN)
    for k in range(2): tb('Rune paint',[(-.13,-.14,1.4-.07*k),(-.06,-.16,1.34-.07*k),(.0,-.16,1.4-.07*k),(.07,-.16,1.34-.07*k),(.13,-.14,1.4-.07*k)],.007,ICE)
    # mantle of thick fur, bone and tooth necklaces
    lb('Mantle',(0,.03,1.5),(.3,.22,.09),DEADWOOD,seg=12,rings=7)
    fur((0,.03,0),.29,1.52,9,.16,[DEADWOOD,STRING,STONE,DEADWOOD,SNOW],.058)
    for p in((.2,.06,1.56),(-.17,.1,1.57),(.0,.18,1.55)): lb('Frost',p,(.07,.06,.025),SNOW,seg=8,rings=5)
    for r_,z_ in((.13,1.42),(.16,1.36)):
        tb('Necklace',[(math.sin(-1.2+2.4*i/8)*r_,-.05-math.cos(-1.2+2.4*i/8)*r_*.8,z_+.06*(1-math.cos(-1.2+2.4*i/8))) for i in range(9)],.006,STRING)
    for i in range(7): a=-.9+1.8*i/6; p=Vector((math.sin(a)*.16,-.05-math.cos(a)*.128,1.36+.06*(1-math.cos(a)))); cone('Fang',tuple(p),tuple(p+Vector((0,-.015,-.07))),.012,BONE,4)
    lb('Rune disc',(0,-.19,1.34),(.04,.012,.04),BONE,seg=10,rings=5); bx('Disc rune',(0,-.203,1.34),(.008,.004,.05),GHOST,bevel=.001); bx('Disc rune',(0,-.203,1.35),(.035,.004,.007),GHOST,(0,R(35),0),.001)
    # head: old weathered face, long braided beard, under an elk-skull headdress with broad antlers
    hc=Vector((0,-.06,1.66))
    lathe('Neck','R',(0,-.02,1.48),tuple(hc+Vector((0,.02,-.07))),[(0,.065),(1,.055)],SKIN,10)
    face(tuple(hc),1.05,SKIN,.4,.7,STRING,GHOST)
    for k in(1,-1): tb('Eye paint',[tuple(hc+Vector((.035*k,-.09,.0))),tuple(hc+Vector((.04*k,-.085,-.06)))],.006,ICE)
    lb('Beard mass',tuple(hc+Vector((0,-.065,-.09))),(.07,.055,.07),STRING,seg=10,rings=6)
    tb('Beard braid',[tuple(hc+Vector((0,-.09,-.13))),tuple(hc+Vector((0,-.11,-.25))),tuple(hc+Vector((0,-.1,-.38)))],.026,STRING,[1,.8,.5])
    for k in(1,-1): tb('Beard braid',[tuple(hc+Vector((.045*k,-.08,-.12))),tuple(hc+Vector((.055*k,-.1,-.22))),tuple(hc+Vector((.05*k,-.09,-.3)))],.016,STRING,[1,.8,.4])
    for p in((0,-.165,1.4),(0,-.17,1.32)): lb('Beard bead',p,(.022,.022,.018),BONE,seg=6,rings=4)
    lb('Hair',tuple(hc+Vector((0,.04,.03))),(.095,.1,.1),STRING,seg=12,rings=7)
    tb('Hair fall',[tuple(hc+Vector((0,.08,.0))),tuple(hc+Vector((0,.13,-.15))),tuple(hc+Vector((0,.14,-.3)))],.05,STRING,[1,.8,.4])
    # elk skull worn like a hood over the head, snout forward over the brow
    sk=hc+Vector((0,-.01,.12))
    lb('Elk skull',tuple(sk),(.1,.12,.07),BONE); lb('Elk snout',tuple(sk+Vector((0,-.14,-.0))),(.055,.1,.045),BONE,(R(-12),0,0))
    for k in(1,-1): lb('Elk socket',tuple(sk+Vector((.065*k,-.07,.02))),(.025,.025,.02),HOLE,seg=8,rings=5); lb('Elk eye',tuple(sk+Vector((.07*k,-.085,.02))),(.009,.008,.008),GHOST,seg=6,rings=4)
    lb('Elk nose hole',tuple(sk+Vector((0,-.23,.0))),(.02,.015,.015),HOLE,seg=6,rings=4)
    for k in(1,-1):
        b0=sk+Vector((.07*k,.03,.04)); p1=b0+Vector((.16*k,.04,.12)); p2=p1+Vector((.16*k,.06,.1)); p3=p2+Vector((.12*k,.04,.14))
        tb('Antler',[tuple(b0),tuple(p1),tuple(p2),tuple(p3)],.02,BONE,[1.2,1,.8,.5])
        for pp,dd,ln in((p1,Vector((.02*k,-.1,.12)),.17),(p2,Vector((.06*k,-.06,.14)),.18),(p2.lerp(p3,.5),Vector((.0,.08,.14)),.13),(p1.lerp(p2,.5),Vector((.04*k,.1,.1)),.12)):
            cone('Antler tine',tuple(pp),tuple(pp+dd.normalized()*ln),.016,BONE,5,.4)
        rg('Antler charm',tuple(p1+Vector((0,0,-.01))),.03,.12,FEATHER,int(4+k),(0,0,0),2,3,.3)
    rg('Pelt hood',tuple(sk+Vector((0,.08,.0))),.24,.42,DEADWOOD,11,(R(18),0,math.pi),3,4,.3)
    # right hand plants the rune staff; left hand raised, palm out, calling the totem up
    st=rune_staff((.36,-.3,.02),(.36,-.32,1.72))
    for x,sh,el,wr,m in((1,(.24,-.02,1.44),(.36,-.12,1.18),(.36,-.3,1.32),LEATHER),(-1,(-.24,-.02,1.44),(-.42,-.12,1.58),(-.36,-.28,1.86),LEATHER)):
        lb('Shoulder',sh,(.085,.085,.085),SKIN,seg=10,rings=6)
        limb('Upper arm',sh,el,.062,.05,SKIN,10); limb('Forearm',el,wr,.05,.04,SKIN,10)
        d_=(Vector(wr)-Vector(el)).normalized(); m_=Vector(el).lerp(Vector(wr),.5); lathe('Bracer','R',tuple(m_-d_*.06),tuple(m_+d_*.07),[(0,.054),(1,.048)],DIRT,10)
        lb('Hand',tuple(Vector(wr)+d_*.03),(.04,.03,.05),SKIN,seg=10,rings=6)
    for i in range(4): cone('Finger',(-.36,-.29,1.89),(-.39+.025*i,-.31,1.97+.01*(i%2)),.011,SKIN,5)
    cone('Thumb',(-.34,-.29,1.87),(-.3,-.31,1.92),.012,SKIN,5)
    for i in range(6): a=i/6*math.tau; lb('Rune spark',(-.37+math.cos(a)*.11,-.32,2.0+math.sin(a)*.09),(.014,.008,.022),GHOST,seg=6,rings=4)
    finish(KEY,H,.7,glows=[(tuple(st+Vector((0,-.12,.05))),5,(.3,1,.85)),((-.37,-.42,2.0),3,(.3,1,.85))])

# =====================================================================================================
if KEY=='war_totem':
    H=2.1; q=random.Random(16)
    # a cairn of stones and packed snow it is planted in
    for i in range(9): a=i/9*math.tau+q.uniform(0,.4); r_=q.uniform(.24,.32); ico('Cairn stone',(math.cos(a)*r_,math.sin(a)*r_,.07),(q.uniform(.1,.15),q.uniform(.09,.13),q.uniform(.07,.11)),STONE,1,(0,0,a))
    for i in range(5): a=i/5*math.tau+.5; ico('Cairn stone',(math.cos(a)*.15,math.sin(a)*.15,.17),(.1,.09,.08),STONE,1,(0,0,a))
    lathe('Snow drift','R',(0,0,0),(0,0,.1),[(0,.45),(.5,.38),(1,.2)],SNOW,14)
    # the post: tapering trunk with three carved faces stacked
    lathe('Post','R',(0,0,.0),(0,0,1.85),[(0,.2),(.3,.18),(.7,.155),(1,.13)],WOOD,12)
    for i,(z,r,k) in enumerate(((.52,.2,1.15),(.98,.18,1.05),(1.38,.16,.95))):
        # each section: a carved face band that bulges out of the trunk, wrapping round the front half
        lb('Face block',(0,-r*.35,z),(r*1.12,r*.95,.2*k),WOOD if i!=1 else BARK,seg=12,rings=7)
        bx('Face brow',(0,-r*1.22,z+.09*k),(.3*k,.09,.06*k),DEADWOOD,(R(-15),0,0),.02)
        for x in(-1,1):
            lb('Eye hollow',(.075*x*k,-r*1.27,z+.03*k),(.05*k,.03,.04*k),HOLE,seg=10,rings=6); lb('Eye rune',(.075*x*k,-r*1.27-.03,z+.03*k),(.03*k,.012,.028*k),GHOST,seg=8,rings=5)
            cone('Tusk' if i==0 else 'Cheek horn',(.13*x*k,-r*1.15,z-.06*k),(.2*x*k,-r*1.45,z+(.08 if i==0 else -.02)*k),.03*k,BONE if i==0 else WOOD,6,.4)
            lb('Ear disc',(r*1.1*x,-r*.3,z),(.03,.07*k,.08*k),DEADWOOD,seg=10,rings=6)
        cone('Beak nose',(0,-r*1.22,z+.06*k),(0,-r*1.62,z-.03*k),.05*k,WOOD,6,.5)
        lb('Mouth',(0,-r*1.24,z-.1*k),(.11*k,.035,.04*k),HOLE,seg=10,rings=6)
        for t in range(5): cone('Carved tooth',(-.08*k+.04*k*t,-r*1.3,z-.07*k),(-.08*k+.04*k*t,-r*1.32,z-.11*k),.012*k,BONE,4)
        lathe('Ring cut','R',(0,0,z-.22*k),(0,0,z-.2*k),[(0,r+.015),(1,r+.015)],DEADWOOD,12)
        ring((0,0,z-.21*k),r+.02,r+.02,LEATHER,.014,10,.006)
        # angular glowing runes carved round the back of each section
        for j in range(3):
            a=math.pi*.62+j*math.pi*.38; c_=Vector((math.sin(a)*(r+.004),-math.cos(a)*(r+.004),z)); rz_=math.atan2(c_.x,-c_.y)
            bx('Rune stave',tuple(c_),(.016,.012,.15*k),GHOST,(0,0,rz_),.002)
            bx('Rune twig',tuple(c_+Vector((0,0,.03))),(.07,.012,.014),GHOST,(0,R(40-80*(j%2)),rz_),.002)
            bx('Rune twig',tuple(c_+Vector((0,0,-.04))),(.06,.012,.014),GHOST,(0,R(-40+80*(j%2)),rz_),.002)
    # crown: a horned skull nailed to the top, carved wing boards spread out
    sk=Vector((0,-.04,1.93)); skull(tuple(sk),1.3,GHOST,.4)
    for x in(-1,1):
        b0=sk+Vector((.11*x,.02,.06)); tb('Horn',[tuple(b0),tuple(b0+Vector((.15*x,.05,.06))),tuple(b0+Vector((.27*x,.0,.2))),tuple(b0+Vector((.25*x,-.08,.34)))],.04,BONE,[1.2,1,.7,.2])
        prism('Wing board',[(0,0),(.5,.08),(.62,.2),(.55,.24),(.4,.17),(.3,.22),(.18,.14),(0,.12)],.035,WOOD,(x,0,0),(0,0,1),(.09*x,.02,1.55),.01)
        for i in range(4): bx('Wing rune',(.2*x+.1*x*i,-.02,1.63+.03*i),(.012,.01,.06),GHOST,bevel=.002)
        for i in range(4): p=Vector((.22*x+.12*x*i,0,1.6+.02*i)); tb('Feather cord',[tuple(p),tuple(p+Vector((0,-.01,-.12)))],.005,STRING); prism('Hanging feather',[(0,0),(.02,.05),(.015,.18),(0,.21),(-.015,.18),(-.02,.05)],.004,FEATHER if i%2 else SNOW,(1,0,0),(0,0,-1),tuple(p+Vector((0,0,-.12))),.002)
    # trophy skulls hanging from rope on the sides, a fur hung round the neck of the post
    for x,z in((-1,.72),(1,1.18)):
        tb('Skull rope',[(.19*x,-.02,z+.22),(.27*x,-.06,z+.08)],.008,STRING); skull((.28*x,-.08,z),.6,HOLE)
    for i in range(7): a=i/7*math.tau; rg('Fur collar',(math.sin(a)*.155,-math.cos(a)*.155,1.78),.16,.24,DIRT if i%2 else BARK,i+70,(R(10),0,a+math.pi),2,3,.3)
    ring((0,0,1.77),.16,.16,STRING,.016,10,.008)
    # spikes driven into the base and a red war-paint handprint
    for i in range(4): a=i/4*math.tau+.4; cone('Stake',(math.sin(a)*.14,-math.cos(a)*.14,.3),(math.sin(a)*.42,-math.cos(a)*.42,.55),.03,DEADWOOD,6,.5)
    lb('Handprint',(.06,-.165,.78),(.04,.01,.05),ROBE,seg=8,rings=5)
    finish(KEY,H,.6,glows=[((0,-.4,1.0),6,(.3,1,.85)),((0,-.4,1.9),4,(.3,1,.85))])
