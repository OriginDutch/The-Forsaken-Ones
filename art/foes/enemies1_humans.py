# enemy batch 1: living humans. usage: flock /tmp/blender.lock python3 enemies1_humans.py <key> [hero] [game] [export]
# keys: graverobber, cultist, cultist_coffin, watchman, cutthroat
import sys
KEY=sys.argv[1]
exec(open('/home/claude/v3/kit.py').read())
exec(open('/home/claude/v3/art/foes/common.py').read())

# ------------------------------------------------------------------ shared human parts
def V3(p): return Vector(p)
def head(c,s=1.,skin=None,mouth=0.,brow=.6,eyes=True):
    skin=skin or SKIN; x,y,z=c
    lb('Head',(x,y,z),(.088*s,.1*s,.112*s),skin); lb('Jaw',(x,y-.03*s,z-.065*s),(.074*s,.08*s,.055*s),skin)
    lb('Cheeks',(x,y-.06*s,z-.02*s),(.08*s,.05*s,.045*s),skin,seg=10,rings=6)
    lb('Nose',(x,y-.1*s,z-.012*s),(.016*s,.024*s,.032*s),skin,(R(-15),0,0),seg=8,rings=5)
    lb('Brow',(x,y-.074*s,z+.034*s),(.072*s,.03*s,.02*s),skin,seg=10,rings=6)
    if eyes:
        for k in(1,-1): lb('Socket',(x+.034*k*s,y-.085*s,z+.006*s),(.022*s,.012*s,.015*s),HOLE,seg=8,rings=5); lb('Eye',(x+.034*k*s,y-.094*s,z+.006*s),(.007*s,.004*s,.006*s),STRING,seg=6,rings=4)
    lb('Mouth',(x,y-.098*s,z-.06*s),(.03*s,.01*s,.006*s+.018*s*mouth),HOLE,seg=8,rings=5)
    for k in(1,-1): lb('Ear',(x+.088*k*s,y+.005*s,z-.005*s),(.014*s,.03*s,.036*s),skin,seg=8,rings=5)
def leg(hip,knee,ank,mt,ms,mb,r=1.,boot=.13,toe=(0,-1)):
    limb('Thigh',hip,knee,.085*r,.062*r,mt,10); limb('Shin',knee,ank,.062*r,.045*r,ms,10)
    lb('Knee',knee,(.06*r,.06*r,.06*r),mt,seg=10,rings=6)
    t=Vector((toe[0],toe[1],0)).normalized(); f=Vector(ank)+t*.06; f.z=max(.05,f.z-.04)
    lb('Boot',tuple(f),(.058*r,boot*r,.055*r),mb,(0,0,math.atan2(t.x,-t.y)))
def arm(sh,el,wr,mu,mf,r=1.,hand=None,fist=True):
    limb('Upper arm',sh,el,.064*r,.05*r,mu,10); limb('Forearm',el,wr,.052*r,.038*r,mf,10)
    lb('Elbow',el,(.05*r,.05*r,.05*r),mu,seg=10,rings=6); lb('Deltoid',tuple(Vector(sh).lerp(Vector(el),.15)),(.075*r,.075*r,.08*r),mu,seg=10,rings=6)
    if hand is not False:
        d=(Vector(wr)-Vector(el)).normalized(); h=Vector(wr)+d*.04*r; lb('Hand',tuple(h),(.046*r,.04*r,.052*r),hand or SKIN,seg=10,rings=6)
        return h
    return Vector(wr)
def grabbed(prev):
    return [o for o in bpy.data.objects if o.name not in prev and o.type in('MESH','CURVE')]
def place(objs,loc,yaw=0):
    upd(); M=Matrix.Translation(Vector(loc))@Matrix.Rotation(R(yaw),4,'Z')
    for o in objs: o.matrix_world=M@o.matrix_world
def xform(objs,M):
    upd()
    for o in objs: o.matrix_world=M@o.matrix_world
def tilt(objs,pivot,ax=0,drop=0,yaw=0):
    P=Vector(pivot); xform(objs,Matrix.Translation(P+Vector((0,0,-drop)))@Matrix.Rotation(R(yaw),4,'Z')@Matrix.Rotation(R(ax),4,'X')@Matrix.Translation(-P))
def puff(c,r,n,seed,m=None,spread=1.):
    q=random.Random(seed)
    for i in range(n):
        p=Vector(c)+Vector((q.uniform(-1,1)*r*spread,q.uniform(-1,1)*r*spread,q.uniform(0,1.4)*r))
        ico('Smoke',tuple(p),r*q.uniform(.5,1),m or MARBLE,1)

# =====================================================================================================
if KEY=='graverobber':
    H=1.6
    # low coiled crouch: left leg forward, right knee nearly on the ground
    leg((.1,0,.72),(.27,-.3,.42),(.24,-.22,.1),CLOTH,CLOTH,LEATHER,.95)
    leg((-.1,.02,.72),(-.18,.0,.3),(-.2,.36,.12),CLOTH,CLOTH,LEATHER,.95)
    for kn in((.27,-.3,.42),(-.18,0,.3)): lb('Kneepad',(kn[0],kn[1]-.04,kn[2]),(.07,.05,.07),LEATHER,seg=10,rings=6)
    for i in range(5): lathe('Coin','R',(-.1+.05*i,.0+.04*(i%2),.005),(-.1+.05*i,.0+.04*(i%2),.015),[(0,.022),(1,.022)],BRASS,10)
    prev={o.name for o in bpy.data.objects}
    lb('Hips',(0,0,.82),(.16,.12,.11),CLOTH)
    lb('Belly',(0,-.06,.98),(.15,.12,.14),LEATHER,(R(25),0,0)); lb('Chest',(0,-.13,1.16),(.18,.13,.15),LEATHER,(R(35),0,0))
    for x in(1,-1): bx('Vest stitch',(.06*x,-.25,1.12),(.012,.01,.18),STRING,(R(35),0,0),.003)
    # belt with smoke bombs and pouches
    tb('Belt',[(math.sin(i/12*math.tau)*.17,-math.cos(i/12*math.tau)*.13,.9) for i in range(12)],.022,LEATHER,cyc=True); bx('Buckle',(0,-.135,.9),(.05,.02,.04),IRON)
    for i,a in enumerate((.7,1.25,1.8)):
        p=(math.sin(a)*.19,-math.cos(a)*.15,.85); lb('Smoke bomb',p,(.045,.045,.045),IRON,seg=10,rings=6); lathe('Bomb cap','R',(p[0],p[1],p[2]+.035),(p[0],p[1],p[2]+.06),[(0,.015),(1,.012)],BRASS,6)
        tb('Fuse',[(p[0],p[1],p[2]+.06),(p[0]+.01,p[1]-.01,p[2]+.09)],.005,STRING)
    bx('Pouch',(-.17,-.06,.84),(.07,.06,.09),LEATHER,(0,0,R(-30)),.015); bx('Pouch',(-.12,.13,.85),(.08,.05,.08),LEATHER,(0,0,R(20)),.015)
    # ragged hooded cloak and a scarf masking the face up to the eyes
    for i,a in enumerate((-1.3,-.75,-.25,.25,.75,1.3)): rg('Cloak',(math.sin(a)*.18,.02+math.cos(a)*.1,1.32),.2,.7,CLOTH,30+i,(R(-35),0,a+math.pi),3,5,.4)
    lb('Mantle',(0,-.04,1.3),(.24,.17,.08),CLOTH)
    lb('Neck',(0,-.2,1.32),(.06,.06,.06),SKIN,seg=10,rings=6)
    head((0,-.27,1.42),1.,SKIN,0,eyes=True)
    shell('Hood',(0,-.24,1.45),(.13,.14,.14),CLOTH,lambda v:v.y<-.55 and v.z>-.6 and v.z<.6,.018,16,10)
    cone('Hood tip',(0,-.16,1.55),(0,.04,1.48),.07,CLOTH,8,.4)
    shell('Scarf',(0,-.29,1.4),(.1,.118,.105),OBSIDIAN,lambda v:v.z>.3,.03,16,10); lb('Scarf knot',(0,-.17,1.38),(.05,.04,.04),OBSIDIAN,seg=10,rings=6)
    rg('Scarf tail',(.0,-.16,1.37),.07,.36,OBSIDIAN,4,(R(30),0,R(170)),2,4)
    # right arm: long dagger in reverse grip, thrust forward
    h=arm((-.19,-.14,1.3),(-.33,-.3,1.1),(-.25,-.5,1.06),CLOTH,SKIN,.9,LEATHER)
    bx('Bracer',(-.3,-.4,1.08),(.085,.085,.12),LEATHER,(R(-80),0,R(-25)),.01)
    bx('Hilt',tuple(h),(.024,.024,.12),LEATHER,(R(-35),0,0)); bx('Guard',tuple(h+Vector((0,.02,-.06))),(.1,.022,.02),IRON,(R(-35),0,0))
    prism('Dagger',[(-.026,0),(.026,0),(.02,.22),(0,.32),(-.02,.22)],.009,STEEL,(1,0,0),(0,-.55,-.83),tuple(h+Vector((0,-.035,-.06))),.003)
    # left arm cocked back high, about to throw a lit smoke bomb
    h=arm((.19,-.12,1.32),(.36,.0,1.28),(.33,-.08,1.52),CLOTH,SKIN,.9,LEATHER)
    bx('Bracer',(.35,-.04,1.4),(.085,.085,.12),LEATHER,(R(-20),0,R(10)),.01)
    b=h+Vector((0,-.04,.05)); lb('Lit bomb',tuple(b),(.055,.055,.055),IRON,seg=10,rings=6); tb('Lit fuse',[tuple(b+Vector((0,0,.05))),tuple(b+Vector((.02,-.02,.09)))],.007,STRING)
    lb('Spark',tuple(b+Vector((.022,-.022,.1))),(.02,.02,.026),FLAME,seg=8,rings=5)
    q=random.Random(4)
    for i in range(10): t=i/9; ico('Smoke',tuple(b+Vector((.04+.14*t+q.uniform(-.05,.05),.07+.18*t+q.uniform(-.05,.05),.1+.1*t+q.uniform(-.04,.04)))),.04+.05*t,STONE if i%3 else MARBLE,2)
    # loot sack slung over the back, with the plunder poking out
    lb('Sack',(.02,.24,1.12),(.2,.15,.24),HAY,(R(-10),0,R(10))); lb('Sack neck',(.04,.25,1.38),(.08,.07,.07),HAY)
    tb('Sack tie',[(.04+math.cos(i/8*math.tau)*.075,.25+math.sin(i/8*math.tau)*.065,1.36) for i in range(8)],.012,STRING,cyc=True)
    tb('Strap',[(.06,.2,1.36),(.16,-.05,1.3),(.1,-.24,1.12),(-.12,-.2,.95),(-.17,.05,.95),(-.1,.2,1.0)],.018,LEATHER)
    lathe('Candlestick','R',(.0,.25,1.4),(-.08,.28,1.62),[(0,.03),(.1,.015),(.85,.012),(.9,.03),(1,.025)],BRASS,8)
    lathe('Goblet','R',(.1,.27,1.4),(.15,.29,1.53),[(0,.02),(.4,.01),(.6,.012),(.7,.04),(1,.05)],BRASS,10)
    bone('Plundered femur','R',(.12,.22,1.35),(.25,.36,1.55),.014)
    tilt(grabbed(prev),(0,0,.82),16,.1)
    upd(); bp=bpy.data.objects['Spark'].matrix_world.translation
    finish(KEY,H,.6,glows=[(tuple(bp+Vector((0,-.08,.06))),3,(1,.55,.2))])

# =====================================================================================================
def cultist(pose='censer',seed=1,side=1):
    """one mourning cultist at the origin, facing -Y. pose 'censer' walks swinging a censer; 'carry' runs with one hand up on a coffin (side=+1: coffin to its +X)."""
    q=random.Random(seed); run=pose=='carry'; lean=.10 if run else 0
    # bare feet and shins under a long black robe
    if run: leg((.08,0,.82),(.12,-.25,.5),(.12,-.25,.1),OBSIDIAN,CLOTH,SKIN,.95,.1); leg((-.08,0,.82),(-.11,.08,.45),(-.12,.32,.16),OBSIDIAN,CLOTH,SKIN,.95,.1)
    else: leg((.08,0,.82),(.1,-.12,.46),(.1,-.12,.08),OBSIDIAN,CLOTH,SKIN,.95,.1); leg((-.08,0,.82),(-.1,.05,.45),(-.1,.12,.08),OBSIDIAN,CLOTH,SKIN,.95,.1)
    rb=lathe('Robe','R',(0,.04,.2 if run else .12),(0,-.04-lean,1.36),[(0,.29),(.08,.27),(.35,.225),(.75,.175),(1,.155)],OBSIDIAN,20,.82)
    for i in range(20): v=rb.data.vertices[i]; v.co.z+=q.choice((0,.03,.07,.1,.13))*(1 if i%2 else .4); v.co.x*=1.04; v.co.y*=1.04
    zb=.3 if run else .12
    lb('Chest',(0,-.04-lean,1.22),(.17,.12,.16),OBSIDIAN)
    for k in(1,-1): rg('Stole',(.075*k,-.175-lean,1.3),.075,.62,ROBE,seed*3+k,(R(-7+5*k),0,R(4*k)),2,6,.25,.02)
    # head under a black veil, crowned with candles
    hc=(0,-.1-lean*1.3,1.5); head((hc[0],hc[1]+.035,hc[2]),.9,PLASTER,.3)
    shell('Cowl',(hc[0],hc[1]+.02,hc[2]+.02),(.12,.13,.14),OBSIDIAN,lambda v:v.y<-.3,.016,16,10)
    lathe('Veil','R',(hc[0],hc[1]+.01,hc[2]+.125),(hc[0],hc[1]+.05,hc[2]-.2),[(0,.06),(.08,.1),(.3,.122),(.6,.14),(.85,.2),(1,.25)],OBSIDIAN,16,.92)
    for i in range(9): a=(i+.5)/9*math.tau; rg('Veil edge',(hc[0]+math.sin(a)*.235,hc[1]+.05-math.cos(a)*.215,hc[2]-.17),.17,.2,OBSIDIAN,seed*7+i,(R(-14),0,a+math.pi),3,3,.45)
    rg('Veil train',(hc[0],hc[1]+.17,hc[2]+.02),.22,.85,OBSIDIAN,seed+40,(R(18 if run else 8),0,math.pi),4,6,.6,.12)
    for k in(1,-1): lb('Veil eye',(hc[0]+.034*k,hc[1]-.13,hc[2]+.005),(.012,.006,.008),FLAME,seg=6,rings=4)
    tb('Crown ring',[(hc[0]+math.cos(i/10*math.tau)*.1,hc[1]+.02+math.sin(i/10*math.tau)*.11,hc[2]+.1) for i in range(10)],.012,IRON,cyc=True)
    for i in range(5): a=math.pi/2+(i-2)*.75; candle((hc[0]+math.cos(a)*.1,hc[1]+.02-math.sin(a)*.11,hc[2]+.105),.04+.02*q.random(),.014)
    # sleeves and hands
    def sleeve_arm(sh,el,wr):
        h=arm(sh,el,wr,OBSIDIAN,OBSIDIAN,.9,PLASTER); rg('Sleeve',tuple(Vector(el).lerp(Vector(wr),.4)),.12,.28,OBSIDIAN,int(abs(sh[0])*100)+seed,(R(-10),0,0),3,3,.5); return h
    hands=[]
    if run:
        s=side; sh_in=(.17*s,-.06-lean,1.38); sh_out=(-.17*s,-.06-lean,1.38)
        hands.append(sleeve_arm(sh_in,(.3*s,-.12,1.22),(.3*s,-.12,1.52)))
        h=sleeve_arm(sh_out,(-.3*s,-.05,1.15),(-.33*s,-.3,1.05)); hands.append(h)
    else:
        hands.append(sleeve_arm((.17,-.04,1.38),(.27,-.1,1.12),(.18,-.3,1.06)))
        h=sleeve_arm((-.17,-.04,1.38),(-.3,-.04,1.15),(-.33,-.22,1.25)); hands.append(h)
    # censer swinging from the free hand
    c=h+Vector((0,-.06 if not run else .05,-.34)); chain('Censer chain',[tuple(h),tuple(c+Vector((0,0,.08)))],.006,.032,BRASS)
    lathe('Censer','R',tuple(c+Vector((0,0,-.07))),tuple(c+Vector((0,0,.09))),[(0,.0),(.12,.05),(.45,.075),(.55,.07),(.6,.06),(.85,.035),(1,.012)],BRASS,10)
    for i in range(6): a=i/6*math.tau; lb('Censer vent',tuple(c+Vector((math.cos(a)*.065,math.sin(a)*.065,.02))),(.015,.015,.012),FLAME,seg=6,rings=4)
    if not run:
        # a small bound book of names at the other hand
        bx('Book',tuple(hands[0]+Vector((0,-.04,.02))),(.13,.04,.17),LEATHER,(R(-30),0,R(15)),.01); bx('Pages',tuple(hands[0]+Vector((.01,-.045,.02))),(.115,.045,.155),PLASTER,(R(-30),0,R(15)),.005)
    return c

if KEY=='cultist':
    H=1.85
    c=cultist('censer',1)
    finish(KEY,H,.55,glows=[(tuple(c+Vector((0,-.1,0))),5,(1,.5,.2)),((0,-.25,1.75),3,(1,.6,.3))])

if KEY=='cultist_coffin':
    H=2.0; glows=[]
    for i,(x,y,s) in enumerate(((-.42,-.62,1),(.42,-.62,-1),(-.42,.62,1),(.42,.62,-1))):
        prev={o.name for o in bpy.data.objects}; c=cultist('carry',i+1,s); objs=grabbed(prev); place(objs,(x,y+.0*i,0)); glows.append((tuple(c+Vector((x,y-.1,0))),3,(1,.5,.2)))
    # the coffin, carried on the inner shoulders, with a funeral drape and candles
    zc=1.57; cof=[(-.22,-1.05),(.22,-1.05),(.32,-.55),(.24,1.0),(-.24,1.0),(-.32,-.55)]
    prism('Coffin',cof,.34,WOOD,(1,0,0),(0,1,0),(0,0,zc+.17),.02)
    prism('Coffin lid',[(u*1.06,v*1.03) for u,v in cof],.06,DEADWOOD,(1,0,0),(0,1,0),(0,0,zc+.37),.015)
    for v,w in((-.85,.48),(0.,.56),(.8,.5)): bx('Band',(0,v,zc+.17),(w+.02,.05,.36),IRON,bevel=.01)
    bx('Runner',(0,-.02,zc+.41),(.3,1.95,.014),ROBE,bevel=.005)
    for x in(1,-1):
        for i in range(4): rg('Drape side',(x*.29,-.7+.45*i,zc+.38),.42,.42,ROBE if i%2 else OBSIDIAN,20+i,(0,0,math.pi/2*x),3,4,.2)
    for p in((0,-.82),(-.1,.75),(.12,.72),(0,.0)): candle((p[0],p[1],zc+.41),.08,.02)
    glows.append(((0,0,zc+.7),6,(1,.6,.3)))
    finish(KEY,H,1.15,glows=glows)

# =====================================================================================================
if KEY=='watchman':
    H=1.95
    # wide braced stance
    leg((.13,0,.9),(.27,-.18,.5),(.3,-.15,.1),CLOTH,IRON,LEATHER,1.15)
    leg((-.13,0,.9),(-.25,.08,.5),(-.32,.2,.1),CLOTH,IRON,LEATHER,1.15)
    for x,y in((.29,-.17),(-.29,.13)): bx('Greave',(x,y,.33),(.13,.13,.3),RUST,(0,0,0),.025)
    lb('Hips',(0,0,.92),(.24,.17,.15),CLOTH); rg('Skirt',(0,-.05,1.0),.46,.32,LEATHER,13,(R(-8),0,0),5,3,.3); rg('Skirt',(0,.12,1.0),.46,.32,LEATHER,14,(R(8),0,math.pi),5,3,.3)
    lb('Belly',(0,-.03,1.07),(.22,.17,.15),CLOTH)
    lb('Paunch',(0,-.08,1.08),(.24,.2,.16),CLOTH); shell('Breastplate',(0,-.03,1.28),(.28,.21,.26),STEEL,lambda v:v.z<-.75,.025,18,12)
    for p,sz in(((.1,-.2,1.33),.05),((-.08,-.19,1.2),.04),((.13,-.17,1.15),.03)): lb('Dent',p,(sz,sz*.5,sz),RUST,seg=10,rings=6)
    # ragged tabard, front and back, with the city badge
    rg('Tabard',(0,-.22,1.36),.26,.8,ROBE,11,(R(-6),0,0),5,6,.15); rg('Tabard',(0,.2,1.36),.32,.9,ROBE,12,(R(4),0,math.pi),5,6,.2)
    lathe('Badge','R',(0,-.235,1.2),(0,-.255,1.2),[(0,.06),(1,.05)],BRASS,10); lb('Badge boss',(0,-.255,1.2),(.025,.015,.025),BRASS,seg=8,rings=5)
    tb('Belt',[(math.sin(i/12*math.tau)*.25,-math.cos(i/12*math.tau)*.2,.98) for i in range(12)],.03,LEATHER,cyc=True); bx('Buckle',(0,-.215,.98),(.07,.03,.06),IRON)
    # lantern on the belt
    lc=Vector((.25,-.24,.76)); chain('Lantern chain',[(.22,-.2,.98),tuple(lc+Vector((0,0,.09)))],.007,.03)
    lathe('Lantern cap','R',tuple(lc+Vector((0,0,.09))),tuple(lc+Vector((0,0,.05))),[(0,.02),(1,.07)],IRON,8)
    for i in range(4): a=i/4*math.tau+.78; tb('Lantern bar',[tuple(lc+Vector((math.cos(a)*.06,math.sin(a)*.06,.05))),tuple(lc+Vector((math.cos(a)*.06,math.sin(a)*.06,-.09)))],.01,IRON)
    lb('Lantern flame',tuple(lc+Vector((0,0,-.02))),(.042,.042,.055),FLAME,seg=10,rings=6); lathe('Lantern base','R',tuple(lc+Vector((0,0,-.09))),tuple(lc+Vector((0,0,-.11))),[(0,.07),(1,.055)],IRON,8)
    # shoulders, gorget, head under a dented kettle helm
    for x in(1,-1): shell('Pauldron',(.3*x,0,1.47),(.16,.16,.12),IRON,lambda v:v.z<-.25,.018,14,8); lb('Shoulder',(.24*x,0,1.42),(.1,.1,.09),CLOTH)
    lathe('Gorget','R',(0,-.02,1.44),(0,-.03,1.53),[(0,.13),(1,.09)],IRON,14)
    head((0,-.06,1.66),1.12,SKIN,.8)
    for i in range(9): a=-1.1+2.2*i/8; lb('Stubble',(math.sin(a)*.08,-.06-math.cos(a)*.09,1.58),(.03,.025,.03),DIRT,seg=8,rings=5)
    lb('Bloodshot',(.038,-.168,1.67),(.009,.004,.008),EYE,seg=6,rings=4)
    shell('Helm',(0,-.04,1.71),(.125,.13,.12),STEEL,lambda v:v.z<-.05,.018,18,10)
    lathe('Helm brim','R',(.0,-.04,1.725),(.02,-.03,1.75),[(0,.23),(.4,.225),(1,.13)],STEEL,20,.95)
    for p_ in((.15,-.18,1.73),(-.17,.1,1.735)): lb('Brim dent',p_,(.05,.04,.015),RUST,seg=8,rings=5)
    bx('Helm ridge',(0,-.04,1.79),(.02,.26,.04),STEEL,bevel=.008); bx('Nasal',(0,-.2,1.68),(.025,.015,.11),STEEL,bevel=.006)
    # halberd pulled back over the right side for a wide sweep
    butt=Vector((.42,-.55,.85)); top=Vector((-.85,.95,1.48)); d=(top-butt).normalized()
    tb('Halberd shaft',[tuple(butt),tuple(top)],.028,WOOD); lb('Butt cap',tuple(butt),(.035,.035,.035),IRON,seg=8,rings=5)
    for t in(.62,.78): bx('Shaft band',tuple(butt.lerp(top,t)),(.07,.07,.07),IRON,bevel=.01)
    hA=butt.lerp(top,.2); hB=butt.lerp(top,.46)
    side=d.cross(Vector((0,0,1))).normalized()
    if side.y>0: side=-side
    hd=top-d*.18
    prism('Halberd blade',[(-.24,0),(.1,0),(.17,.14),(.15,.36),(.03,.43),(-.14,.4),(-.29,.22)],.018,STEEL,tuple(d),tuple(side),tuple(hd),.006)
    prism('Halberd hook',[(-.04,0),(.04,0),(.02,.1),(-.05,.17),(-.03,.08)],.016,RUST,tuple(d),tuple(-side),tuple(hd),.004)
    cone('Halberd spike',tuple(top-d*.02),tuple(top+d*.26),.03,STEEL,6,.3)
    rg('Pennant',tuple(hd-d*.25),.12,.35,ROBE,5,(0,0,math.atan2(d.y,d.x)),2,4)
    # arms on the shaft
    arm((-.28,0,1.42),(-.36,.12,1.12),tuple(hB+Vector((0,0,-.04))),CLOTH,LEATHER,1.25,LEATHER)
    arm((.28,0,1.42),(.32,-.25,1.12),tuple(hA+Vector((0,0,-.04))),CLOTH,LEATHER,1.25,LEATHER)
    for x,p in((1,(.32,-.36,1.02)),(-1,(-.3,.0,1.18))): bx('Vambrace',p,(.11,.11,.15),IRON,(R(30),0,0),.02)
    rg('Cape',(0,.17,1.46),.42,.9,CLOTH,8,(R(12),0,math.pi),5,6,.3)
    finish(KEY,H,1.05,glows=[(tuple(lc+Vector((.05,-.15,0))),8,(1,.55,.2))])

# =====================================================================================================
if KEY=='cutthroat':
    H=1.75
    # sprinting forward, hunched, knife held out low
    leg((.09,0,.86),(.15,-.32,.52),(.14,-.36,.1),CLOTH,CLOTH,LEATHER,1.12,.12)
    leg((-.09,.03,.86),(-.1,.18,.48),(-.12,.42,.22),CLOTH,CLOTH,LEATHER,1.12,.12)
    for p_ in((.2,-.27,.62),(-.04,.1,.7)): bx('Patch',p_,(.05,.1,.1),LEATHER,(R(20),0,R(70)),.01)
    for x,y,z in((.14,-.35,.18),(-.12,.4,.3)): lathe('Boot cuff','R',(x,y,z),(x,y,z+.07),[(0,.06),(1,.065)],LEATHER,10)
    lb('Hips',(0,0,.88),(.17,.12,.11),CLOTH)
    lb('Belly',(0,-.08,1.03),(.17,.13,.15),PLASTER,(R(30),0,0)); lb('Chest',(0,-.15,1.2),(.21,.15,.16),PLASTER,(R(40),0,0))
    lb('Traps',(0,-.1,1.32),(.15,.1,.07),PLASTER,(R(30),0,0))
    for x in(1,-1): lb('Shoulder',(.19*x,-.16,1.29),(.085,.085,.085),PLASTER)
    lathe('Neck','R',(0,-.18,1.28),(0,-.29,1.38),[(0,.06),(1,.05)],SKIN,10)
    for i,a in enumerate((-.6,.6)): rg('Shirt tail',(.1*math.sin(a)*1.5,-.1*math.cos(a),.96),.15,.2,PLASTER,i+2,(R(-20),0,a),2,3)
    v=shell('Vest',(0,-.11,1.16),(.245,.19,.215),LEATHER,lambda v:(v.y<-.55 and abs(v.x)<.22) or v.z<-.75 or v.z>.85,.02,16,10); v.rotation_euler=(R(35),0,0)
    tb('Rope belt',[(math.sin(i/10*math.tau)*.175,-math.cos(i/10*math.tau)*.13,.93) for i in range(10)],.016,STRING,cyc=True)
    tb('Rope end',[(.08,-.12,.93),(.1,-.14,.8),(.08,-.12,.72)],.012,STRING)
    bx('Sheath',(-.17,.0,.84),(.045,.035,.22),LEATHER,(0,R(15),0),.012)
    head((0,-.34,1.4),1.05,SKIN,.6)
    lb('Hair',(0,-.31,1.45),(.095,.105,.09),DIRT,seg=12,rings=7)
    bx('Headband',(0,-.325,1.45),(.21,.23,.035),ROBE,(R(-10),0,0),.012); rg('Band tail',(0,-.22,1.45),.05,.22,ROBE,3,(R(40),0,math.pi),2,3)
    for i in range(6): a=-1+2*i/5; lb('Stubble',(math.sin(a)*.07,-.34-math.cos(a)*.085,1.33),(.026,.02,.026),DIRT,seg=8,rings=5)
    tb('Scar',[(.04,-.44,1.44),(.06,-.445,1.38)],.006,ROBE)
    # arms: knife hand thrust forward low, other arm swinging back
    h=arm((-.19,-.17,1.27),(-.28,-.38,1.06),(-.17,-.58,1.0),PLASTER,SKIN,1.0)
    bx('Grip',tuple(h),(.026,.026,.12),WOOD,(R(80),0,0)); bx('Guard',tuple(h+Vector((0,-.05,0))),(.08,.02,.02),IRON)
    prism('Knife',[(-.024,0),(.024,0),(.02,.22),(0,.3),(-.014,.22)],.009,STEEL,(1,0,0),(0,-1,.08),tuple(h+Vector((0,-.055,0))),.003)
    arm((.19,-.15,1.27),(.26,.05,1.1),(.23,.22,.98),PLASTER,SKIN,1.0)
    for p in((-.24,-.47,1.03),(.25,.12,1.04)): lb('Rolled sleeve',p,(.06,.06,.05),PLASTER,seg=10,rings=6)
    finish(KEY,H,.55)
