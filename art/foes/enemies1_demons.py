# enemy batch 1: demons + barbarian. usage: flock /tmp/blender.lock python3 enemies1_demons.py <key> [hero] [game] [export]
import sys
KEY=sys.argv[1]
exec(open('/home/claude/v3/kit.py').read())
exec(open('/home/claude/v3/art/foes/common.py').read())
HAZE.update({'imp':(1,.3,.08),'ember_imp':(1,.4,.06),'ember_rift':(1,.35,.05),'raider':(.8,.55,.35)})

def claw(base,dirn,l,r,m=OBSIDIAN,curl=.35):
    b=Vector(base); d=Vector(dirn).normalized(); dn=Vector((0,0,-1))
    tb('Claw',[tuple(b),tuple(b+d*l*.55+dn*l*.08*curl),tuple(b+d*l+dn*l*.35*curl)],r,m,[1,.6,.08])

# =====================================================================================================
def imp(ember=False):
    SK=ROBE; DK=OBSIDIAN; q=random.Random(11)
    # digitigrade legs: red thigh, black charred shin and foot, clawed toes
    for x in(-1,1):
        hip=(.09*x,.06,.5); kn=(.13*x,-.1,.34); hk=(.13*x,.1,.15); ft=(.13*x,-.04,.03)
        limb('Thigh',hip,kn,.06,.042,SK,9); limb('Shin',kn,hk,.045,.032,DK,8); limb('Foot',hk,ft,.032,.028,DK,8)
        lb('Knee',kn,(.048,.048,.048),DK,seg=9,rings=6); cone('Hock spur',hk,(hk[0],hk[1]+.08,hk[2]+.05),.02,DK,5)
        for f in range(3): claw((ft[0]+.025*(f-1),ft[1],ft[2]),(.25*(f-1),-1,0),.08,.013,BONE,.6)
    # pelvis, wiry torso hunched forward, gaunt belly
    lb('Pelvis',(0,.06,.52),(.1,.085,.075),SK)
    lb('Belly',(0,-.02,.62),(.075,.07,.09),SK,(R(25),0,0))
    for i in range(3): lb('Gut ridge',(0,-.08+.02*i,.58+.05*i),(.055,.03,.018),DK,(R(30),0,0),seg=10,rings=6)
    lb('Chest',(0,-.08,.76),(.12,.09,.12),SK,(R(40),0,0)); lb('Lat',(0,-.04,.7),(.1,.08,.06),SK)
    lb('Sternum',(0,-.17,.74),(.03,.02,.07),DK,(R(30),0,0),seg=8,rings=5)
    lb('Back',(0,.0,.8),(.12,.1,.1),DK,(R(45),0,0))
    # spine ridge of black spikes along the hunched back
    sp=[(0,.09,.6),(0,.07,.7),(0,.03,.8),(0,-.03,.88),(0,-.1,.93)]
    for i,p in enumerate(sp): cone('Spine spike',p,(0,p[1]+.09,p[2]+.08+.015*i),.03-.003*i,DK,5)
    # shoulder blades with small ragged wings: membrane hangs from the wing bone
    for x in(-1,1):
        o=Vector((.08*x,.04,.86)); el=Vector((.2*x,.14,1.0)); tip=Vector((.36*x,.22,.9))
        tb('Wing bone',[tuple(o),tuple(el),tuple(tip)],.016,DK,[1,.8,.25])
        au=(tip-o).normalized(); av=Vector((0,.35,-1)).normalized(); av=(av-au*av.dot(au)).normalized(); L_=(tip-o).length
        prism('Wing',[(.1*L_,-.02),(.55*L_,-.15),(L_,0),(.9*L_,.14),(.75*L_,.09),(.62*L_,.26),(.45*L_,.13),(.3*L_,.24),(.18*L_,.1)],.008,OBSIDIAN if ember else LEATHER,au,av,tuple(o),.003)
    # head thrust forward and low: long narrow skull, heavy brow, wide fanged maw, short swept horns
    hx,hy,hz=0,-.27,.85
    lathe('Neck','R',(0,-.12,.82),(hx,hy+.06,hz-.01),[(0,.05),(1,.04)],SK,8)
    lb('Skull',(hx,hy+.03,hz+.02),(.06,.095,.06),SK,(R(-10),0,0))
    bx('Brow',(hx,hy-.045,hz+.035),(.11,.05,.035),DK,(R(-20),0,0),.012)
    bx('Muzzle',(hx,hy-.08,hz-.005),(.06,.075,.04),SK,(R(-8),0,0),.02); bx('Snout ridge',(hx,hy-.09,hz+.02),(.025,.06,.02),DK,(R(-12),0,0),.008)
    bx('Jaw',(hx,hy-.06,hz-.058),(.062,.1,.025),DK,(R(16),0,0),.01)
    bx('Mouth',(hx,hy-.115,hz-.035),(.06,.015,.018),HOLE,bevel=.004)
    for i in range(6): cone('Fang',(hx-.027+.011*i,hy-.118,hz-.022),(hx-.027+.011*i,hy-.122,hz-.05 if i in(0,5) else hz-.04),.006,BONE,4)
    for i in range(4): cone('Fang',(hx-.017+.011*i,hy-.115,hz-.05),(hx-.017+.011*i,hy-.118,hz-.03),.005,BONE,4)
    for x in(-1,1):
        lb('Eye',(.026*x,hy-.083,hz+.018),(.014,.008,.007),EYE,(0,R(-20*x),R(-15*x)),seg=8,rings=5)
        tb('Horn',[(.04*x,hy-.02,hz+.05),(.075*x,hy+.03,hz+.1),(.085*x,hy+.11,hz+.12),(.07*x,hy+.15,hz+.09)],.024,DK,[1,.8,.5,.1])
        prism('Ear',[(0,0),(.08,.03),(.025,.03),(0,.025)],.008,SK,(x,.5,.2),(0,0,1),(.05*x,hy+.04,hz-.005),.003)
    # long arms: left low and forward, right raised high for a raking swipe; forearms charred black
    for x,el,wr,fd in((-1,(-.22,-.12,.62),(-.2,-.33,.5),(0,-1,-.4)),(1,(.27,-.12,.93),(.22,-.33,1.08),(0,-.6,.6))):
        sh=(.14*x,-.06,.83); lb('Shoulder',sh,(.055,.05,.05),SK,seg=10,rings=7)
        limb('Upper arm',sh,el,.04,.03,SK,8); limb('Forearm',el,wr,.033,.024,DK,8)
        cone('Elbow spur',el,tuple(Vector(el)+Vector((.02*x,.06,.0))),.018,DK,5)
        lb('Hand',wr,(.035,.032,.03),DK,seg=8,rings=5)
        for f in range(3): claw((wr[0]+.022*(f-1),wr[1]-.02,wr[2]),(fd[0]+.3*(f-1),fd[1],fd[2]),.09,.013,BONE,.6)
    # whip tail with a barb
    T=[(0,.12,.5),(.04,.28,.4),(.14,.42,.32),(.22,.52,.38),(.2,.62,.5)]
    tb('Tail',T,.03,SK,[1,.8,.6,.45,.3]); tb('Tail tip',T[2:],.026,DK,[.6,.45,.3])
    prism('Tail barb',[(0,0),(.05,.05),(0,.12),(-.05,.05)],.012,DK,(1,0,0),(0,.4,.9),(.2,.63,.49),.003)
    # loin wrap and a crude iron ring through the ear
    rg('Loin rag',(0,-.03,.5),.12,.16,LEATHER,3,(R(-8),0,0),3,3,.2)
    tb('Ear ring',[(.1+.012*math.cos(a),hy+.03,hz-.02+.012*math.sin(a)) for a in [i/6*math.tau for i in range(6)]],.004,IRON,cyc=True)
    if ember:
        # smouldering: the torso is a cracked black crust over molten flesh
        def crust(c,r,rx,n,seed,ps=.045):
            M=Euler((R(rx),0,0)).to_matrix(); qq=random.Random(seed); C=Vector(c)
            lb('Crust core',c,(r[0]*1.03,r[1]*1.03,r[2]*1.03),LAVA,(R(rx),0,0),seg=14,rings=9)
            ga=math.pi*(3-5**.5)
            for i in range(n):
                z=1-(i+.5)/n*2; rr=math.sqrt(1-z*z); d=Vector((math.cos(i*ga)*rr,math.sin(i*ga)*rr,z))
                pl=Vector((d.x*r[0]*1.07,d.y*r[1]*1.07,d.z*r[2]*1.07)); nl=Vector((d.x/r[0],d.y/r[1],d.z/r[2])).normalized()
                P=C+M@pl; N=M@nl; qt=N.to_track_quat('Z','Y')@Euler((0,0,qq.random()*6.3)).to_quaternion()
                lb('Crust plate',tuple(P),(ps*qq.uniform(.95,1.3),ps*qq.uniform(.85,1.1),.018),DK,qt.to_euler(),seg=6,rings=4)
        crust((0,-.08,.76),(.12,.09,.12),40,26,1,.053); crust((0,-.02,.62),(.075,.07,.09),25,12,2,.05); crust((0,.06,.52),(.1,.085,.075),0,12,3,.058)
        for x in(-1,1): crust((.11*x,-.02,.42),(.045,.06,.06),-60,7,4+x,.045)
        for x in(-1,1): lb('Eye glow',(.032*x,hy-.078,hz+.02),(.02,.012,.013),FLAME,seg=8,rings=5)
        lathe('Mouth glow','R',(hx,hy-.09,hz-.045),(hx,hy-.115,hz-.045),[(0,.018),(1,.012)],LAVA,6)
        # fireball cupped in the raised right hand
        c=Vector((.22,-.39,1.16))
        lb('Fireball core',tuple(c),(.035,.035,.035),FLAME,seg=10,rings=7)
        lathe('Fireball','R',tuple(c-Vector((0,0,.06))),tuple(c+Vector((.0,.03,.2))),[(0,.0),(.1,.045),(.3,.065),(.5,.055),(.75,.03),(1,0)],LAVA,10)
        for i in range(4):
            a=i/4*math.tau+.4; b0=c+Vector((math.cos(a)*.05,math.sin(a)*.05,.0))
            tb('Flame lick',[tuple(b0),tuple(b0+Vector((math.cos(a+1)*.04,math.sin(a+1)*.04,.08))),tuple(b0+Vector((math.cos(a+2)*.02,math.sin(a+2)*.02,.16)))],.022,LAVA,[1,.6,.05])
        for i in range(5): a=i*2.3; lb('Spark',(c.x+math.cos(a)*.13,c.y+math.sin(a)*.11,c.z+.12+.05*i),(.01,)*3,LAVA,seg=6,rings=4)

if KEY=='imp':
    H=1.05; imp(False)
    finish(KEY,H,.45,glows=[((0,-.45,.95),.6,(1,.3,.1))])

if KEY=='ember_imp':
    H=1.15; imp(True)
    finish(KEY,H,.45,glows=[((.22,-.39,1.16),4,(1,.45,.12)),((0,-.2,.7),1.5,(1,.35,.08))])

# =====================================================================================================
if KEY=='ember_rift':
    H=2.2; q=random.Random(4)
    # the tear: a jagged lightning-shaped crack across the street (x from -1.15 to 1.15)
    crack=[(-1.15,.05),(-.8,.2),(-.55,.05),(-.25,.28),(.05,.12),(.3,.3),(.6,.0),(.85,.14),(1.15,-.05),
           (.85,-.12),(.55,-.22),(.28,-.08),(0,-.3),(-.3,-.1),(-.55,-.3),(-.82,-.08)]
    crack=[(x,y*(1.8-.85*abs(x)/1.15)-.03) for x,y in crack]
    top=crack[:9]; bot=crack[9:][::-1]; bot=[crack[0]]+bot+[crack[8]]
    def edge(pts,x):
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            if x0<=x<=x1: u=(x-x0)/(x1-x0+1e-9); return y0+(y1-y0)*u
        return 0
    # paved street: tight rows of cobbles, heaved up and tilted towards the tear
    for j in range(-6,7):
        for i in range(-7,8):
            x=i*.22+(.11 if j%2 else 0)+q.uniform(-.02,.02); y=j*.18+q.uniform(-.015,.015)
            if (x/1.55)**2+(y/1.2)**2>1-q.uniform(0,.35): continue
            yt=edge(top,max(-1.15,min(1.15,x)))*1.2; yb=edge(bot,max(-1.15,min(1.15,x)))*1.2
            if abs(x)<1.2 and yb-.06<y<yt+.06: continue
            dc=min(abs(y-yt),abs(y-yb)) if abs(x)<1.2 else 1; tilt=max(0,.45-dc)*70; s_=1 if y>yt else -1
            bx('Cobble',(x,y,.035+max(0,.45-dc)*.12-(.03 if q.random()<.15 else 0)),(.2*q.uniform(.85,1),.155,.07),STONE if q.random()>.2 else DIRT,(R(tilt*s_*q.uniform(.6,1)),R(q.uniform(-6,6)),q.uniform(-.08,.08)),.018)
    # torn slabs standing up at the lips
    for x,y,a,t in((-.62,.35,0,48),(.48,-.42,math.pi,52),(.15,.5,.2,40),(-.25,-.48,math.pi+.2,44),(.92,.33,-.3,35),(-.95,-.25,math.pi-.2,36)):
        bx('Heaved slab',(x,y,.14),(.34,.22,.08),STONE,(R(t),0,a),.02)
    # molten floor of the crack, a white-hot seam, floating black crust plates
    prism('Rift magma',[(x*1.12,y*1.25) for x,y in crack],.05,LAVA,(1,0,0),(0,1,0),(0,0,.0),.005)
    prism('Rift seam',[(x*.75,y*.25) for x,y in crack],.03,FLAME,(1,0,0),(0,1,0),(0,0,.02),.004)
    for i in range(24):
        x=q.uniform(-1,1); w=(edge(top,x)-edge(bot,x))*1.2; y=(edge(top,x)+edge(bot,x))*.6+q.uniform(-.35,.35)*w
        if abs(x)<.25 and y<.0: continue
        lb('Crust',(x,y,.03),(q.uniform(.06,.11),q.uniform(.04,.07),.02),OBSIDIAN,(0,0,q.random()*3),seg=6,rings=4)
    # black obsidian rim: jagged chunks and shards all along both lips
    for pts,sg in((top,1),(bot,-1)):
        for k in range(19):
            x=-1.12+2.24*k/18; y=edge(pts,x)*1.25+sg*.03
            bx('Rim chunk',(x,y,.05),(.15,.08,.09),OBSIDIAN,(R(-25*sg),R(q.uniform(-15,15)),q.uniform(-.4,.4)),.02)
            if k%2==1: p=Vector((x,y+sg*.02,.06)); cone('Shard',tuple(p),tuple(p+Vector((q.uniform(-.05,.05),sg*q.uniform(.05,.12),q.uniform(.15,.32)))),q.uniform(.04,.06),OBSIDIAN,5)
    # glowing seams running out through the cobbles
    for a0 in(.5,1.6,2.7,3.6,4.6,5.5):
        p=Vector((math.cos(a0)*.75,math.sin(a0)*.35,.075)); pts=[tuple(p)]
        for k in range(3): p=p+Vector((math.cos(a0+q.uniform(-.5,.5))*.22,math.sin(a0+q.uniform(-.5,.5))*.2,0)); pts.append(tuple(p))
        tb('Seam',pts,.016,LAVA,[1,.8,.5,.15])
    # flames licking up out of the tear
    for i in range(9):
        x=-.9+1.8*i/8+q.uniform(-.06,.06); y=(edge(top,x)+edge(bot,x))*.5; h=q.uniform(.3,.65)*(1-abs(x)*.45)
        lathe('Flame','R',(x,y,.02),(x+q.uniform(-.06,.06),y+q.uniform(-.06,.06),.02+h),[(0,.06),(.25,.075),(.6,.04),(1,0)],LAVA if i%3 else FLAME,7)
    # an imp clawing its way out: horns, head and both arms hooked over the near lip
    ix,iy=.05,-.22
    lb('Emerging back',(ix,iy+.12,.12),(.15,.12,.1),ROBE,(R(30),0,0)); lb('Emerging spine',(ix,iy+.2,.2),(.05,.05,.04),OBSIDIAN)
    lb('Emerging head',(ix,iy-.05,.27),(.075,.09,.07),ROBE); bx('Emerging brow',(ix,iy-.1,.3),(.11,.05,.035),OBSIDIAN,(R(-20),0,0),.012)
    bx('Emerging jaw',(ix,iy-.12,.22),(.065,.09,.03),OBSIDIAN,(R(15),0,0),.01)
    for x in(-1,1):
        tb('Horn',[(ix+.045*x,iy-.06,.32),(ix+.08*x,iy+.0,.4),(ix+.09*x,iy+.1,.44),(ix+.07*x,iy+.17,.4)],.024,OBSIDIAN,[1,.75,.45,.08])
        lb('Eye',(ix+.03*x,iy-.135,.27),(.016,.01,.009),EYE,seg=8,rings=5)
        sh=(ix+.14*x,iy+.02,.2); el=(ix+.28*x,iy-.2,.3); wr=(ix+.24*x,iy-.42,.16)
        lb('Emerging shoulder',sh,(.065,.06,.055),ROBE); limb('Emerging arm',sh,el,.04,.03,ROBE,8); limb('Emerging forearm',el,wr,.032,.024,OBSIDIAN,8)
        lb('Emerging hand',wr,(.035,.032,.028),OBSIDIAN,seg=8,rings=5)
        for f in range(3): claw((wr[0]+.022*(f-1),wr[1]-.02,wr[2]),(.2*(f-1),-1,-.7),.1,.012,BONE,.4)
    # a second imp's claw hooked over the far lip
    for f in range(3): claw((-.55+.03*(f-1),-.42,.14),(.15*(f-1),-1,-.8),.11,.013,BONE,.4)
    limb('Claw arm',(-.55,-.22,-.02),(-.55,-.4,.14),.04,.032,ROBE,8); lb('Claw hand',(-.55,-.41,.14),(.04,.035,.03),OBSIDIAN,seg=8,rings=5)
    # embers floating up
    for i in range(14): lb('Ember',(q.uniform(-.9,.9),q.uniform(-.4,.4),q.uniform(.3,1.1)),(.014,)*3,FLAME,seg=6,rings=4)
    finish(KEY,H,1.5,glows=[((0,.1,.45),10,(1,.35,.08)),((-.7,0,.3),6,(1,.35,.08)),((.7,0,.3),6,(1,.35,.08))],el=55)

# =====================================================================================================
if KEY=='raider':
    H=2.25; q=random.Random(8)
    def ring(c,rx,ry,m,r=.012,n=10): tb('Binding',[(c[0]+math.cos(i/n*math.tau)*rx,c[1]+math.sin(i/n*math.tau)*ry,c[2]+.012*math.sin(i/n*math.tau*2)) for i in range(n)],r,m,cyc=True)
    # legs: wide braced stance, leather trousers, fur-wrapped boots with rope bindings
    for x,fy in((-1,-.16),(1,.16)):
        hip=(.13*x,0,.95); kn=(.21*x,fy-.06,.52); an=(.24*x,fy+.02,.12)
        limb('Thigh',hip,kn,.115,.09,LEATHER,10); limb('Shin',kn,an,.085,.07,LEATHER,10); lb('Knee pad',(kn[0],kn[1]-.06,kn[2]),(.08,.05,.09),RUST,seg=8,rings=6)
        lb('Fur boot',(an[0],an[1],.2),(.105,.105,.14),BARK,seg=10,rings=7); lb('Foot',(an[0],an[1]-.07,.05),(.09,.15,.055),LEATHER,seg=10,rings=6)
        for k in range(2): ring((an[0],an[1],.14+.1*k),.108,.108,LEATHER,.012,8)
        lb('Boot cuff',(an[0],an[1],.32),(.11,.11,.05),DIRT,seg=10,rings=6)
    lb('Hips',(0,.0,.98),(.23,.17,.13),LEATHER)
    # fur kilt over the hips, a belt with a skull buckle
    for i in range(8): a_=i/8*math.tau; rg('Fur kilt',(math.sin(a_)*.27,-math.cos(a_)*.21,1.04),.24,.44,BARK if i%2 else DIRT,i,(R(22),0,a_+math.pi),3,4,.35)
    ring((0,0,1.06),.27,.21,LEATHER,.032,12)
    lb('Buckle skull',(0,-.235,1.06),(.05,.035,.05),BONE,seg=8,rings=6)
    # broad bare torso
    lb('Gut',(0,-.04,1.2),(.23,.18,.16),SKIN)
    lb('Chest',(0,-.02,1.4),(.31,.2,.18),SKIN,(R(-8),0,R(8)))
    for x in(-1,1): lb('Pec',(.13*x,-.17,1.42),(.13,.06,.085),SKIN,(R(10),0,0))
    for i in range(3): lb('Abs',(0,-.2,1.27-.06*i),(.09,.03,.03),SKIN,seg=10,rings=6)
    lb('Traps',(0,.05,1.56),(.22,.13,.08),SKIN)
    # scars and black war paint
    for pts in([(-.22,-.17,1.5),(.0,-.215,1.37),(.18,-.19,1.24)],[(.08,-.21,1.47),(.2,-.16,1.38)],[(-.15,.17,1.45),(.1,.19,1.3)]): tb('Scar',pts,.008,ROBE)
    for k in range(3): tb('War paint',[(-.27,-.12,1.5-.05*k),(-.13,-.21,1.47-.05*k),(.0,-.225,1.46-.05*k)],.013,OBSIDIAN,[1,.8,.2])
    # heavy fur mantle: a thick collar plus many drooping, layered tufts; a pelt down the back
    lb('Mantle',(0,.04,1.6),(.35,.25,.1),DIRT,seg=14,rings=8)
    for ring_i,(rr,zz,ln) in enumerate(((.33,1.62,.16),(.27,1.67,.12))):
        n=13 if ring_i==0 else 10
        for i in range(n):
            a_=i/n*math.tau+ring_i*.2; p=Vector((math.sin(a_)*rr,-math.cos(a_)*rr*.72+.04,zz)); d=Vector((math.sin(a_)*.8,-math.cos(a_)*.55,-.9)).normalized()
            if -math.cos(a_)<-.85 and ring_i==1: continue
            tb('Fur tuft',[tuple(p),tuple(p+d*ln*.6+Vector((0,0,.03))),tuple(p+d*ln)],.065,DIRT if (i+ring_i)%4 else LEATHER,[1,.85,.45])
    rg('Pelt',(0,.2,1.6),.5,.85,DIRT,6,(R(12),0,math.pi),4,6,.25)
    tb('Pelt strap',[(-.24,-.16,1.6),(0,-.22,1.63),(.24,-.16,1.6)],.016,LEATHER)
    lb('Fang clasp',(.0,-.23,1.61),(.025,.02,.035),BONE,seg=8,rings=5)
    # head: thick neck, big beard, crude riveted iron cap with cheek plates and a bone crest
    hx,hy,hz=-.02,-.07,1.75
    lathe('Neck','R',(0,-.02,1.55),(hx,hy,hz-.05),[(0,.085),(1,.075)],SKIN,10)
    lb('Head',(hx,hy,hz),(.1,.11,.115),SKIN)
    lb('Brow',(hx,hy-.09,hz+.03),(.08,.03,.025),SKIN)
    for x in(-1,1): lb('Eye',(hx+.035*x,hy-.1,hz+.01),(.014,.008,.008),HOLE,seg=8,rings=5)
    lb('Beard mass',(hx,hy-.07,hz-.09),(.09,.07,.1),LEATHER,seg=10,rings=7)
    for i in range(7):
        a_=(i-3)*.3; p=Vector((hx+math.sin(a_)*.08,hy-math.cos(a_)*.07-.03,hz-.06))
        cone('Beard',tuple(p),tuple(p+Vector((math.sin(a_)*.04,-.06,-.2-.04*(i%2)))),.04,LEATHER,6)
    tb('Beard braid',[(hx,hy-.12,hz-.15),(hx+.01,hy-.15,hz-.28),(hx,hy-.14,hz-.37)],.022,LEATHER,[1,.8,.5]); lb('Braid ring',(hx,hy-.145,hz-.3),(.026,.026,.018),BRASS,seg=8,rings=5)
    shell('Helm',(hx,hy+.01,hz+.04),(.118,.128,.105),IRON,lambda v:v.z<-.1,.015,14,9)
    lathe('Helm rim','R',(hx,hy+.01,hz+.015),(hx,hy+.01,hz+.04),[(0,.126),(1,.124)],RUST,14,1.08)
    bx('Nasal',(hx,hy-.13,hz+.0),(.024,.015,.1),IRON,bevel=.004)
    for x in(-1,1):
        bx('Cheek plate',(hx+.1*x,hy-.06,hz-.04),(.02,.09,.1),RUST,(0,R(-10*x),R(15*x)),.008)
    for i in range(5): cone('Crest bone',(hx,hy+.08-.06*i,hz+.13-.015*abs(i-2)),(hx,hy+.14-.06*i,hz+.21-.02*abs(i-2)),.025,BONE,5)
    # arms: both raised, gripping the axe that is cocked back over the right shoulder
    gA=Vector((.18,-.22,1.6)); gB=Vector((.32,-.06,1.82)); top=Vector((.58,.5,2.15))
    for x,el,wr in((-1,(-.3,-.28,1.32),gA+Vector((-.03,0,0))),(1,(.5,-.12,1.4),gB+Vector((.02,0,0)))):
        sh=(.3*x,0,1.52)
        lb('Shoulder',sh,(.13,.12,.12),SKIN,seg=10,rings=7)
        limb('Upper arm',sh,el,.09,.07,SKIN,10); limb('Forearm',el,tuple(wr),.07,.052,SKIN,10)
        lb('Bicep',tuple(Vector(sh).lerp(Vector(el),.45)),(.085,.085,.095),SKIN,seg=10,rings=6)
        m_=Vector(el).lerp(wr,.55); d_=(wr-Vector(el)).normalized()
        lathe('Bracer','R',tuple(m_-d_*.08),tuple(m_+d_*.1),[(0,.072),(1,.064)],LEATHER,10)
        lb('Fist',tuple(wr),(.058,.052,.058),SKIN,seg=10,rings=6)
    tb('Arm paint',[(.37,-.03,1.48),(.43,-.06,1.44),(.48,-.09,1.41)],.011,OBSIDIAN); tb('Arm paint',[(-.33,-.05,1.45),(-.32,-.12,1.4)],.011,OBSIDIAN)
    # the axe: long haft, leather wraps, big bearded crescent blade with a back spike
    ax=(top-gA).normalized(); bot=gA-ax*.3
    tb('Haft',[tuple(bot),tuple(top+ax*.1)],.03,WOOD)
    for t in(.06,.3): p=bot.lerp(top,t); lathe('Wrap','R',tuple(p),tuple(p+ax*.13),[(0,.036),(1,.036)],LEATHER,8)
    lb('Pommel',tuple(bot),(.045,.045,.045),IRON,seg=8,rings=5)
    side=Vector((-.6,-.1,.8)); side=(side-ax*side.dot(ax)).normalized()
    hp=top-ax*.08; k_=1.45
    prism('Axe blade',[(-.04*k_,.12*k_),(-.04*k_,-.08*k_),(.12*k_,-.13*k_),(.3*k_,-.26*k_),(.4*k_,-.24*k_),(.37*k_,.0),(.34*k_,.2*k_),(.24*k_,.26*k_),(.12*k_,.16*k_)],.04,STEEL,side,ax,tuple(hp),.012)
    prism('Axe edge nick',[(.5,.02),(.56,.06),(.5,.1)],.05,HOLE,side,ax,tuple(hp),.004)
    bx('Axe socket',tuple(hp+ax*.02),(.09,.09,.2),IRON,tuple(ax.to_track_quat('Z','Y').to_euler()),.012)
    cone('Back spike',tuple(hp-side*.04),tuple(hp-side*.24+ax*.04),.045,IRON,5)
    for u,v in((.06,.12),(.06,-.05)): lb('Rivet',tuple(hp+side*u+ax*v+side.cross(ax)*.022),(.016,)*3,RUST,seg=6,rings=4)
    # trophies on the belt: a hanging bone fetish and a pouch
    chain('Fetish cord',[(.24,-.12,1.04),(.28,-.15,.85)],.006,.03,STRING); lb('Trophy skull',(.28,-.16,.8),(.04,.045,.045),BONE,seg=8,rings=6)
    lb('Pouch',(-.26,-.06,.97),(.06,.05,.07),LEATHER,seg=8,rings=6)
    finish(KEY,H,.65)
