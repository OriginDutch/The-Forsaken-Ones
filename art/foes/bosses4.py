# concept bosses, fourth batch: the 7 zones without a boss (22 Dec 2026, night work, for Marcel to judge).
# usage: flock /tmp/blender.lock python3 bosses4.py <key> [hero] [game] [export]
# keys: mother_thresh, pale_bloom, frost_warden, choirmother, gullet_king, buried_regent, cinder_knight
import sys,os
_src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bosses3.py')).read()
exec(_src[:_src.index("if KEY=='jarl':")])                         # kit, common, helpers, finish3
exec(_src[_src.index('def tuft('):_src.index("if KEY=='hollow_stag':")])   # tuft, branch
exec(_src[_src.index('def wrinkly('):_src.index("if KEY=='carrion_matron':")])
HAZE.update({'mother_thresh':(1,.55,.2),'pale_bloom':(.45,1,.7),'frost_warden':(.4,.75,1),'choirmother':(.2,.85,.75),'gullet_king':(.5,.85,.3),'buried_regent':(1,.75,.3),'cinder_knight':(1,.35,.08)})
q=random.Random(41)

# =====================================================================================================
if KEY=='mother_thresh':   # Farmlands: a giant scarecrow-woman with a scythe, crows on her shoulders
    H=4.3; KEYC=(1,.82,.55); WARMC=(1,.55,.25); COLDC=(.45,.6,.9)
    for i in range(6):   # a field of cut stubble in rows
        for j in range(9):
            x=-1.4+i*.55+q.uniform(-.06,.06); y=-1.5+j*.38+q.uniform(-.06,.06)
            if abs(x)<.35 and abs(y-.1)<.4: continue
            for k in range(3): cone('Stubble',(x+q.uniform(-.05,.05),y+q.uniform(-.05,.05),0),(x+q.uniform(-.08,.08),y+q.uniform(-.08,.08),q.uniform(.12,.25)),.015,HAY,4)
    for p in((.2,-.5,.04),(-.3,.6,.04),(.5,.4,.04)): ico('Clod',p,(.14,.11,.07),LEATHER,1)
    # the post and crossbar she hangs on, sunk in the ground
    limb('Post',(0,.15,0),(0,.15,3.6),.09,.08,WOOD,8); limb('Crossbar',(-1.25,.15,3.05),(1.25,.15,3.05),.07,.07,WOOD,8)
    for x in(-1,1): tb('Rope',[(.12*x,.1,3.12),(.0,.02,3.0),(-.12*x,.1,2.9)],.018,STRING)
    # the dress: long tattered sackcloth hanging from the crossbar, straw bursting out of the hem
    for i in range(9):
        a=-1+i*.25; rg('Dress',(a*.55,-.02,3.0),.32,2.35+.25*q.random(),CLOTH,60+i,(R(-3),0,R(a*6)),3,7,.45,.05)
    lb('Bodice',(0,-.05,2.75),(.38,.26,.45),CLOTH); lb('Belly straw',(0,-.08,2.35),(.33,.24,.25),HAY)
    for i in range(22):
        a=q.uniform(0,math.tau); r=q.uniform(.35,.7); z=q.uniform(.45,.9)
        cone('Straw',(math.cos(a)*r*.6,math.sin(a)*r*.4,z),(math.cos(a)*r,math.sin(a)*r*.6-.05,z-q.uniform(.3,.55)),.03,HAY,4)
    # arms: branches lashed to the crossbar, straw hands like claws
    for x in(-1,1):
        tb('Arm',[(.25*x,.1,3.0),(.75*x,.05,3.05),(1.15*x,-.05,2.95)],.07,DEADWOOD,[1.1,1,.8])
        rg('Sleeve',(.7*x,.02,3.08),.38,.55,CLOTH,70+x,(0,0,R(90*x)),3,3,.4)
        for k in range(5): cone('Straw finger',(1.15*x,-.05,2.95),(1.15*x+.32*x*math.cos(R(-40+20*k)),-.05-.2*math.sin(R(30+10*k)),2.95-.25+.1*k),.025,HAY,4)
    # the head: a stuffed sack with a stitched grin and ember eyes, a straw bonnet
    hc=V((0,-.02,3.55)); lb('Sack head',tuple(hc),(.32,.3,.36),CLOTH)
    tb('Neck tie',[tuple(hc+V((-.2,0,-.3))),tuple(hc+V((0,-.12,-.33))),tuple(hc+V((.2,0,-.3)))],.03,STRING)
    for x in(-1,1): lb('Eye hole',tuple(hc+V((.12*x,-.27,.06))),(.06,.03,.05),HOLE,seg=8,rings=5); lb('Ember eye',tuple(hc+V((.12*x,-.29,.06))),(.03,.02,.03),FLAME,seg=8,rings=5)
    for k in range(7): bx('Stitch',tuple(hc+V((-.15+.05*k,-.29,-.12-.03*math.sin(k/6*math.pi)))),(.008,.01,.05),STRING,bevel=.002)
    lathe('Bonnet','R',tuple(hc+V((0,.03,.12))),tuple(hc+V((0,.02,.42))),[(0,.55),(.15,.48),(.3,.3),(1,.12)],THATCH,16)
    # the scythe, held across her: long shaft, a wide rusted blade
    tb('Scythe shaft',[(1.15,-.1,2.9),(.6,-.35,2.0),(-.1,-.55,.95)],.04,WOOD)
    prism('Scythe blade',[(0,.05),(.35,.12),(.9,.02),(1.45,-.3),(1.75,-.75),(1.2,-.32),(.6,-.14),(.1,-.12)],.03,RUST,(-1,-.15,0),(0,0,1),(1.18,-.12,3.0))
    bx('Blade collar',(1.15,-.12,2.95),(.07,.07,.12),IRON)
    # crows on the crossbar and her head
    for p in((-1.0,.12,3.18),(.95,.12,3.18),(.12,.0,3.92)):
        P=V(p); lb('Crow',tuple(P+V((0,0,.08))),(.07,.13,.08),OBSIDIAN,seg=10,rings=6); lb('Crow head',tuple(P+V((0,-.11,.15))),(.05,.05,.05),OBSIDIAN,seg=8,rings=5)
        cone('Beak',tuple(P+V((0,-.15,.15))),tuple(P+V((0,-.22,.13))),.015,BONE,4)
        for s_ in(-1,1): feather('Wing',tuple(P+V((.05*s_,0,.1))),(0,.2,.05),(s_,0,0),.22,.09,OBSIDIAN,.01)
    # a lantern hangs from her belt: the real one in phase two carries it
    tb('Lantern chain',[(.3,-.2,2.3),(.33,-.28,2.05)],.01,IRON)
    lathe('Lantern','R',(.33,-.28,1.65),(.33,-.28,2.05),[(0,.12),(.2,.15),(.8,.15),(1,.07)],IRON,8); lb('Lantern flame',(.33,-.3,1.85),(.08,.08,.11),FLAME,seg=8,rings=5)
    os.environ.setdefault('Q','.85')
    G=[((.33,-.32,1.88),10,(1,.55,.2)),(tuple(hc+V((0,-.35,.06))),4,(1,.45,.15))]
    finish3(KEY,H,G,G,yaw=-30,el=10)

# =====================================================================================================
if KEY=='pale_bloom':   # Glowcap hollow: a dead giant half sunk in the earth, its body a garden of glowing fungus
    H=3.6; KEYC=(.7,.9,.85); WARMC=(.45,.9,.7); COLDC=(.5,.6,1)
    mound((0,.3,0),1.7,.35,DIRT,seed=5); mound((.6,-.6,0),.7,.2,MOSS,seed=6)
    # the giant: skull, shoulders and one arm sticking out of the ground
    skull((0,.3,1.55),5.2,GHOST,jaw_open=.6)
    ribs((0,.75,.85),.9,.55,1.0,6,.05)
    for x in(-1,1): lb('Shoulder',(1.0*x,.8,.65),(.35,.4,.3),BONE)
    tb('Giant arm',[(1.1,.7,.6),(1.6,.1,.5),(1.9,-.6,.15)],.14,BONE,[1,.9,.7]); fist((1.95,-.8,.12),.18,BONE)
    # fungus everywhere: big caps on the skull, shelves on the ribs, a ring of glowing stalks
    def cap(p,r,h,tilt=(0,0,0),glow=True):
        P=V(p); limb('Stalk',tuple(P),tuple(P+V((0,0,h))),r*.18,r*.14,PLASTER,8)
        lb('Cap',tuple(P+V((0,0,h))),(r,r,r*.38),MARBLE,tilt,16,8)
        if glow: lb('Gills',tuple(P+V((0,0,h-r*.12))),(r*.9,r*.9,r*.12),GHOST,tilt,16,4)
    cap((0,.45,2.05),.55,.55); cap((-.45,.35,1.95),.32,.35,(R(-15),R(-20),0)); cap((.5,.3,1.9),.28,.3,(R(10),R(25),0))
    for i in range(6): y=.55+.15*i; cap(((-1)**i*.55,y,1.0+.12*i),.16+.04*(i%3),.08,(0,R(80*(-1)**i),0))
    for i in range(14):
        a=q.uniform(0,math.tau); d=q.uniform(1.4,2.2); cap((math.cos(a)*d,math.sin(a)*d*.8+.2,.1),q.uniform(.1,.22),q.uniform(.15,.45))
    # tendrils: pale roots reaching out over the floor (they lash in lines in the fight)
    for i in range(8):
        a=i/8*math.tau+.3; tb('Tendril',[(math.cos(a)*.8,math.sin(a)*.8+.3,.25),(math.cos(a)*1.4,math.sin(a)*1.4+.3,.08),(math.cos(a+.2)*2.1,math.sin(a+.2)*2.1+.3,.03)],.05,BARK,[1.2,.8,.3])
    # spores hanging in the air
    for i in range(18): ico('Spore',(q.uniform(-1.5,1.5),q.uniform(-1.2,1.4),q.uniform(1.2,3.3)),q.uniform(.025,.05),GHOST,1)
    os.environ.setdefault('Q','.85')
    G=[((0,.45,2.3),14,(.45,1,.7)),((0,-.2,1.6),8,(.45,1,.7)),((1.6,-.2,.4),4,(.45,1,.7))]
    finish3(KEY,H,G,G,yaw=-25,el=16)

# =====================================================================================================
if KEY=='frost_warden':   # Frozen depths: a hooded watcher of ice with a glaive, icicles hanging from it
    H=4.7; KEYC=(.75,.88,1); WARMC=(.4,.6,1); COLDC=(.5,.85,1)
    for i in range(9):
        a=i/9*math.tau; d=q.uniform(1.0,1.6); shard('Ice spike',(math.cos(a)*d,math.sin(a)*d,0),(math.cos(a)*d*1.15,math.sin(a)*d*1.15,q.uniform(.4,.9)),q.uniform(.1,.18))
    rock('Ice floe',(0,0,.05),(1.3,1.1,.12),ICE,seed=4,cuts=6)
    # the robe: one great cone of ice, cracked, hem broken into shards
    lathe('Robe','R',(0,0,.1),(0,0,3.3),[(0,.95),(.2,.85),(.55,.6),(.8,.42),(1,.3)],ICE,18)
    for i in range(12):
        a=i/12*math.tau; shard('Hem shard',(math.cos(a)*.9,math.sin(a)*.9,.35),(math.cos(a)*1.05,math.sin(a)*1.05,-.05),.1,ICE)
    for i in range(6): a=q.uniform(-1,1); tb('Crack',[(.0,-.75,.5+i*.4),(a*.2,-.7,.7+i*.4),(a*.35,-.62,.85+i*.4)],.012,GHOST)
    # the hood: a heavy cowl, the face a hollow with two cold eyes
    shell('Hood',(0,-.05,3.55),(.55,.6,.65),ICE,lambda c:c.y<-.35 and c.z<.55)
    lb('Face dark',(0,-.25,3.48),(.36,.25,.42),HOLE)
    for x in(-1,1): lb('Eye',(.12*x,-.45,3.55),(.06,.03,.035),GHOST,seg=8,rings=5)
    for x in(-1,1):
        lb('Pauldron',(.62*x,-.05,3.15),(.42,.42,.3),ICE)
        for k in range(4): shard('Icicle',(.62*x+(k-1.5)*.15*x,-.05+.08*(k%2),2.9),(.62*x+(k-1.5)*.15*x,-.05+.08*(k%2),2.45-.12*(k%2)),.05,ICE)
        arm((.75*x,-.05,3.1),(1.05*x,-.45,2.35),(.75*x,-.8,1.9),.17,.12,ICE)
    # chains of old iron wrapped around it, as if something tried to hold it down
    for z in(1.2,2.1): ring('Chain',(0,0,0),.78-.12*(z-1.2),z,IRON,.025,16)
    chain('Hanging chain',[(.6,-.55,2.1),(.9,-.9,1.3),(1.1,-1.0,.4)],.012,.05,IRON)
    # the glaive: a long ice haft and a crescent blade, held across the body
    tb('Glaive haft',[(1.2,-1.05,.2),(.75,-.82,1.9),(-.1,-.55,3.9)],.05,ICE)
    prism('Glaive blade',[(0,0),(.3,.1),(.6,.35),(.5,.7),(.25,.42),(-.05,.2)],.07,ICE,(-1,.3,0),(0,0,1),(-.1,-.55,3.85))
    for k in range(3): shard('Blade frost',(-.1-.12*k,-.5,3.95+.1*k),(-.25-.15*k,-.45,4.25+.12*k),.04,ICE)
    for x in(-1,1): fist((.75*x,-.85,1.9),.14,ICE)
    os.environ.setdefault('Q','.85')
    G=[((0,-.55,3.55),8,(.4,.75,1)),((-.4,-.7,4.2),8,(.5,.8,1))]
    finish3(KEY,H,G,G,yaw=-30,el=10)

# =====================================================================================================
if KEY=='choirmother':   # Flooded temple: a serpent matriarch rising from the water with a great conch
    H=4.2; KEYC=(.7,.95,.9); WARMC=(.3,.85,.7); COLDC=(.4,.6,1)
    for i in range(4): ring('Water ring',(0,0,0),.9+.35*i,.02,GHOST,.012,20)
    # the coils: a thick tail looping through the water
    pts=[]
    for i in range(26):
        t=i/25; a=t*math.tau*1.4; r=1.05-.45*t; pts.append((math.cos(a)*r,math.sin(a)*r*.85+.2,.18+.06*math.sin(t*9)+1.2*max(0,t-.72)/.28))
    wrinkly('Coil',pts,.28,MOSS,40,.08)
    for i in range(12): t=i/11; a=t*math.tau*1.4; r=1.05-.45*t; lb('Belly plate',(math.cos(a)*(r-.2),math.sin(a)*(r-.2)*.85+.2,.12),(.16,.12,.06),PLASTER,(0,0,a),10,6)
    # the torso rising out of the coils, robe soaked and dripping
    lb('Hips',(0,-.05,1.45),(.55,.45,.35),MOSS); lb('Waist',(0,-.08,1.9),(.45,.36,.38),MOSS)
    lb('Chest',(0,-.12,2.4),(.58,.4,.45),MOSS)
    for i in range(6): rg('Robe strip',(-.45+.18*i,-.4,2.6),.2,1.3+.2*q.random(),CLOTH,81+i,(R(12),0,0),2,6,.25)
    for i in range(5): a=R(-50+25*i); lb('Scale',(math.sin(a)*.45,-.3-math.cos(a)*.15,2.55),(.1,.05,.1),PLASTER,(0,0,a),8,5)
    for x in(-1,1):
        arm((.55*x,-.1,2.65),(.8*x,-.55,2.3),(.12*x+.2,-.85,2.7),.15,.11,MOSS); fist((.12*x+.2,-.88,2.72),.1,MOSS)
    # the conch: held to her mouth with both hands, the choir's horn
    lathe('Conch','R',(.0,-.85,2.75),(1.05,-1.15,3.05),[(0,.08),(.25,.28),(.55,.4),(.85,.25),(1,.03)],PLASTER,14)
    for k in range(5): cone('Conch spike',(.15+.15*k,-.85-.04*k,2.85+.03*k),(.15+.15*k,-.9-.04*k,3.1+.03*k),.03,BONE,4)
    lb('Conch mouth',(.92,-1.06,3.0),(.12,.06,.16),GHOST,(0,0,R(20)),10,6)
    # the head: a long serpent skull-face, a crown of coral and kelp hair
    hc=V((0,-.2,3.2)); lb('Head',tuple(hc),(.26,.32,.3),MOSS,(R(-10),0,0)); limb('Snout',tuple(hc+V((0,-.15,-.05))),tuple(hc+V((0,-.4,-.12))),.12,.06,MOSS,10)
    for x in(-1,1): lb('Eye',tuple(hc+V((.11*x,-.2,.05))),(.04,.03,.03),GHOST,seg=8,rings=5)
    for k in range(7): a=R(-70+k*23); cone('Coral',tuple(hc+V((math.sin(a)*.18,.02,.18))),tuple(hc+V((math.sin(a)*.4,.1,.6+.1*(k%2)))),.04,RUST,5)
    for k in range(10): a=k/10*math.tau; tb('Kelp hair',[tuple(hc+V((math.cos(a)*.18,.08+math.sin(a)*.12,.05))),tuple(hc+V((math.cos(a)*.35,.25+math.sin(a)*.2,-.4))),tuple(hc+V((math.cos(a)*.38,.3+math.sin(a)*.2,-1.0)))],.025,MOSS,[1,.8,.3])
    os.environ.setdefault('Q','.85')
    G=[((.95,-1.1,3.0),10,(.3,1,.8)),(tuple(hc+V((0,-.3,.05))),4,(.3,1,.8)),((0,.2,.1),8,(.2,.8,.7))]
    finish3(KEY,H,G,G,yaw=-35,el=12)

# =====================================================================================================
if KEY=='gullet_king':   # Drowned jungle: a giant toad squatting in the mud, crowned with bones, a tongue like a rope
    H=3.0; KEYC=(.85,.95,.7); WARMC=(.6,.85,.35); COLDC=(.4,.6,.9)
    mound((0,.2,0),1.6,.15,DIRT,seed=8)
    for i in range(7): a=q.uniform(0,math.tau); d=q.uniform(1.3,2.0); lb('Lily pad',(math.cos(a)*d,math.sin(a)*d,.03),(.28,.28,.015),LEAF,(0,0,a),14,4)
    # the body: one great wet sack, warts and leeches on it
    lb('Body',(0,.25,1.05),(1.15,1.25,.95),MOSS); lb('Belly',(0,-.35,.75),(.95,.7,.62),PLASTER)
    for i in range(40):
        a=q.uniform(0,math.tau); b=q.uniform(.2,1.3); p=V((math.cos(a)*math.sin(b)*1.12,.25+math.sin(a)*math.sin(b)*1.22,1.05+math.cos(b)*.92))
        if p.y<-.4 and p.z<1.2: continue
        lb('Wart',tuple(p),(q.uniform(.04,.09),)*3,DIRT,seg=8,rings=5)
    for x in(-1,1):
        limb('Thigh',(.85*x,.6,.75),(1.35*x,.0,.35),.35,.25,MOSS,12); limb('Shin',(1.35*x,.0,.35),(1.15*x,-.55,.1),.2,.14,MOSS,10)
        for k in range(3): cone('Toe',(1.15*x,-.55,.08),(1.15*x+(k-1)*.18,-.85,.03),.05,MOSS,6)
        limb('Arm',(.6*x,-.55,.85),(.7*x,-.95,.15),.16,.11,MOSS,10)
        for k in range(3): cone('Finger',(.7*x,-.95,.1),(.7*x+(k-1)*.14,-1.15,.02),.04,MOSS,5)
    # the head: a mouth half the width of the body, bulging eyes, a crown of bones and reeds
    lb('Upper jaw',(0,-.55,1.55),(.95,.55,.28),MOSS); lb('Lower jaw',(0,-.6,1.15),(.9,.5,.2),MOSS)
    lb('Maw',(0,-.85,1.35),(.82,.25,.16),HOLE)
    for x in(-1,1): lb('Eye bulge',(.55*x,-.45,1.85),(.22,.22,.2),MOSS); lb('Eye',(.6*x,-.62,1.9),(.13,.06,.12),EYE,seg=10,rings=6)
    tb('Tongue',[(0,-.9,1.3),(.1,-1.5,1.0),(.35,-2.1,.55),(.45,-2.4,.2)],.09,LEATHER,[1,1,.9,.6]); lb('Tongue tip',(.45,-2.45,.17),(.16,.13,.08),LEATHER)
    for k in range(9): a=R(-80+k*20); cone('Crown bone',(math.sin(a)*.45,-.1+math.cos(a)*.1,2.0),(math.sin(a)*.7,.0,2.55+.2*(k%2)),.04,BONE,5)
    for k in range(6): a=R(-60+k*24); tb('Reed',[(math.sin(a)*.4,0,2.0),(math.sin(a)*.6,.1,2.6),(math.sin(a)*.75,.25,2.9)],.015,LEAF,[1,.8,.3])
    skull((-.5,.1,2.05),1.4,GHOST,face=(0,-1,0))
    for i in range(5): a=q.uniform(0,math.tau); tb('Leech',[(math.cos(a)*1.0,.25+math.sin(a)*1.0,1.2),(math.cos(a)*1.08,.25+math.sin(a)*1.08,1.0),(math.cos(a)*1.05,.25+math.sin(a)*1.05,.8)],.04,OBSIDIAN,[.6,1,.6])
    os.environ.setdefault('Q','.85')
    G=[((0,-.95,1.35),6,(.6,1,.3)),((-.5,-.15,2.05),5,(.4,1,.6))]
    finish3(KEY,H,G,G,yaw=-32,el=14)

# =====================================================================================================
if KEY=='buried_regent':   # Sunken ruins: a mummified king rising from the sand, a golden mask, four urns that guard him
    H=4.0; KEYC=(1,.86,.6); WARMC=(1,.65,.3); COLDC=(.45,.6,.95)
    mound((0,.1,0),2.4,.5,SAND,seed=9); mound((0,.05,.3),1.05,.85,SAND,seed=10)   # round two: he rises out of a dune, not off a pedestal
    for k in range(7): a=q.uniform(0,math.tau); d=q.uniform(1.0,2.0); rock('Sand stone',(math.cos(a)*d,math.sin(a)*d,.05),(q.uniform(.12,.25),q.uniform(.1,.2),.1),STONE,seed=30+k,cuts=3)
    for p in((-1.9,1.0,0),(1.8,1.2,0)): limb('Broken pillar',p,(p[0],p[1],1.6+q.random()),.28,.26,STONE,12); bx('Capital',(p[0],p[1],.3),(.38,.38,.08),STONE)
    # canopic urns on the four corners: break them and his ward falls
    for k,(x,y) in enumerate(((-1.5,-1.3),(1.5,-1.3),(-1.7,.5),(1.7,.3))):
        z0=.25 if abs(x)<1.6 else .15
        lathe('Urn','R',(x,y,z0),(x,y,z0+.7),[(0,.15),(.3,.24),(.7,.2),(.85,.12),(1,.13)],STONE,12)
        lb('Urn lid',(x,y,z0+.78),(.14,.14,.1),BRASS,seg=10,rings=6); lb('Urn glow',(x,y,z0+.6),(.16,.16,.04),GHOST,seg=10,rings=4)
    # the body rising out of the sand, leaning forward: chest, shoulders, bandages crossing on the slant (not rings)
    lathe('Torso','R',(0,.1,.6),(0,-.1,2.5),[(0,.5),(.35,.48),(.65,.52),(.85,.6),(1,.42)],CLOTH,16)
    for i in range(16):
        z=1.05+i*.09; a0=q.uniform(-1.2,1.2); r=.6
        span=q.uniform(1.6,2.6); tl=q.uniform(.18,.32)*(1 if i%2 else -1)
        pts=[(math.sin(a0+t*span)*r,-math.cos(a0+t*span)*r-.02*(z-1),z+tl*(t-.5)) for t in [k/8 for k in range(9)]]
        tb('Bandage',pts,.032+.01*(i%3==0),PLASTER if i%3 else CLOTH)
    for i in range(6): rg('Loose wrap',(q.uniform(-.4,.4),-.5,q.uniform(1.1,2.1)),.1,q.uniform(.4,.8),PLASTER,110+i,(R(10),0,q.uniform(-.4,.4)),2,4,.25)
    lathe('Collar','R',(0,0,2.35),(0,0,2.55),[(0,.75),(1,.5)],BRASS,20)
    for k in range(16): a=k/16*math.tau; bx('Collar bead',(math.cos(a)*.66,math.sin(a)*.66,2.4),(.05,.05,.06),OBSIDIAN,(0,0,a),.01)
    for x in(-1,1):
        arm((.6*x,0,2.3),(1.0*x,-.3,1.7),(.75*x,-.7,2.0),.15,.11,CLOTH)
        for i in range(5): rg('Hanging wrap',(1.0*x,-.3-.05*i,1.7),.08,.45+.1*i,PLASTER,90+i*x,(0,0,R(40*x)),2,4,.2)
    # the sceptre: a crook of gold with a scarab on top
    tb('Sceptre',[(.75,-.75,.9),(.75,-.75,2.6),(.68,-.75,2.95),(.55,-.8,3.0)],.04,BRASS)
    lb('Scarab',(.75,-.78,2.65),(.11,.14,.08),CRYSTAL,seg=10,rings=6)
    # the head: a tall headdress and a golden mask, eyes burning under it
    hc=V((0,-.05,2.95)); lb('Head',tuple(hc),(.3,.32,.36),CLOTH)
    prism('Mask',[(-.34,.3),(.34,.3),(.32,-.16),(.14,-.52),(-.14,-.52),(-.32,-.16)],.06,BRASS,(1,0,0),(0,0,1),tuple(hc+V((0,-.42,0))))
    for x in(-1,1): lb('Mask eye',tuple(hc+V((.11*x,-.47,.07))),(.06,.02,.03),GHOST,seg=8,rings=5)
    # the striped nemes: a cap over the crown and two broad flaps falling beside the mask onto the chest
    lb('Nemes cap',tuple(hc+V((0,.08,.12))),(.4,.42,.36),BRASS)
    for i in range(5): lathe('Nemes stripe','R',tuple(hc+V((0,.08,-.08+.09*i))),tuple(hc+V((0,.08,-.05+.09*i))),[(0,.405-.02*i),(1,.40-.02*i)],OBSIDIAN,18)
    for x in(-1,1):
        for i in range(6):
            cm=BRASS if i%2==0 else OBSIDIAN
            prism('Nemes flap',[(-.16,-.13*i),(.16,-.13*i),(.18+.02*i,-.13*(i+1)),(-.14-.02*i,-.13*(i+1))],.04,cm,(1,0,0),(0,0,1),tuple(hc+V((.36*x,-.12,-.05))))
    lb('Uraeus',tuple(hc+V((0,-.42,.38))),(.05,.06,.12),BRASS,seg=8,rings=5)
    lb('Brow stone',tuple(hc+V((0,-.33,.25))),(.07,.04,.07),CRYSTAL,seg=10,rings=6)
    os.environ.setdefault('Q','.85')
    G=[(tuple(hc+V((0,-.5,.07))),6,(1,.75,.3)),((-1.3,-1.1,.7),3,(1,.7,.3)),((1.3,-1.1,.7),3,(1,.7,.3))]
    finish3(KEY,H,G,G,yaw=-28,el=12)

# =====================================================================================================
if KEY=='cinder_knight':   # Ashen pass: a knight on a burning horse, a greatsword glowing at the edge
    H=4.4; KEYC=(1,.75,.5); WARMC=(1,.45,.15); COLDC=(.5,.55,.9)
    rock('Ash ground',(0,0,-.05),(1.8,1.4,.12),OBSIDIAN,seed=12,cuts=5)
    for i in range(10): a=q.uniform(0,math.tau); d=q.uniform(.6,1.6); lb('Ember crack',(math.cos(a)*d,math.sin(a)*d,.04),(q.uniform(.1,.25),.03,.01),LAVA,(0,0,a),10,3)
    # the horse: black and cracked, fire in the cracks, rearing a little
    # round two: one heavy body from chest to rump, legs with real joints (the hind legs bend back at the hock)
    lathe('Horse body','R',(0,-.95,1.6),(0,1.35,1.55),[(0,.3),(.12,.52),(.35,.58),(.6,.55),(.85,.6),(1,.35)],OBSIDIAN,18)
    for x in(-1,1):
        sh=(.32*x,-.65,1.45); kn=(.33*x,-.72,.78); ft=(.33*x,-.7,.16)   # front: shoulder, knee, fetlock
        limb('Forearm',sh,kn,.26,.13,OBSIDIAN,10); lb('Horse knee',kn,(.13,.13,.14),OBSIDIAN,seg=10,rings=6); limb('Cannon',kn,ft,.11,.09,OBSIDIAN,8)
        hp=(.33*x,1.05,1.45); st=(.35*x,1.35,1.0); hk=(.34*x,1.55,.62); fb=(.33*x,1.42,.16)  # hind: hip, stifle, hock, fetlock
        limb('Thigh',hp,st,.34,.2,OBSIDIAN,10); limb('Gaskin',st,hk,.18,.1,OBSIDIAN,8); lb('Hock',hk,(.1,.12,.12),OBSIDIAN,seg=10,rings=6); limb('Hind cannon',hk,fb,.1,.09,OBSIDIAN,8)
        for (fx,fy,fz) in (ft,fb):
            for i in range(4): cone('Fetlock fire',(fx,fy,.25),(fx+q.uniform(-.12,.12),fy+.18,.1+q.uniform(0,.15)),.05,FLAME,5)
            lathe('Hoof','R',(fx,fy,.0),(fx,fy,.16),[(0,.14),(1,.1)],IRON,8)
    for i in range(26): a=q.uniform(0,math.tau); y0=q.uniform(-.7,1.1); tb('Lava vein',[(math.cos(a)*.57,y0,1.58+math.sin(a)*.57),(math.cos(a+.25)*.58,y0+q.uniform(-.35,.35),1.58+math.sin(a+.25)*.58),(math.cos(a+.5)*.57,y0+q.uniform(-.35,.35),1.58+math.sin(a+.5)*.57)],.018,LAVA)
    limb('Horse neck',(0,-.8,1.8),(0,-1.3,2.65),.42,.24,OBSIDIAN,12)
    lb('Horse head',(0,-1.5,2.6),(.24,.5,.26),OBSIDIAN,(R(40),0,0)); limb('Horse muzzle',(0,-1.7,2.42),(0,-2.0,2.05),.19,.14,OBSIDIAN,10); for_x=[cone('Horse ear',(.1*x,-1.35,2.85),(.12*x,-1.3,3.1),.05,OBSIDIAN,5) for x in(-1,1)]
    for x in(-1,1): prism('Chamfron',[(0,0),(.12,.05),(.1,.35),(0,.45),(-.02,.3)],.02,IRON,(x*.3,-1,0),(0,.3,1),(.12*x,-1.55,2.5))
    for x in(-1,1): lb('Horse eye',(.17*x,-1.5,2.62),(.05,.05,.04),FLAME,seg=8,rings=5)
    for i in range(9): t=i/8; p=V((0,-.9-.45*t,2.15+.55*t)); cone('Flame mane',tuple(p),tuple(p+V((0,.45,.5+.15*(i%2)))),.1,FLAME,6)
    for i in range(5): cone('Flame tail',(0,1.4,1.5),(q.uniform(-.2,.2),2.0+.1*i,1.3+q.uniform(-.2,.3)),.08,FLAME,6)
    bx('Saddle',(0,.0,1.86),(.36,.4,.1),LEATHER); prism('Caparison',[(-.5,0),(.5,0),(.45,-.6),(-.45,-.6)],.02,CLOTH,(0,1,0),(0,0,1),(.44,.0,1.85))
    prism('Caparison',[(-.5,0),(.5,0),(.45,-.6),(-.45,-.6)],.02,CLOTH,(0,1,0),(0,0,1),(-.44,.0,1.85))
    # the knight: plate armour blackened by fire, a helm with a crest of flame
    lb('Knight hips',(0,0,2.15),(.34,.25,.2),STEEL); lb('Knight chest',(0,-.05,2.7),(.44,.32,.46),STEEL)
    for x in(-1,1): limb('Knight leg',(.2*x,0,1.95),(.4*x,-.15,1.5),.1,.08,STEEL,10); lb('Knight boot',(.42*x,-.2,1.42),(.08,.14,.08),IRON)
    for x in(-1,1): lb('Pauldron',(.48*x,-.02,2.98),(.22,.22,.15),STEEL)
    arm((-.42,-.02,2.7),(-.6,-.3,2.35),(-.45,-.6,2.2),.09,.07,STEEL); arm((.42,-.02,2.7),(.7,-.25,2.95),(.6,-.55,3.25),.09,.07,STEEL)
    hc=V((0,-.08,3.32)); lathe('Helm','R',tuple(hc+V((0,0,-.18))),tuple(hc+V((0,0,.22))),[(0,.16),(.6,.17),(1,.08)],STEEL,14)
    bx('Visor slit',tuple(hc+V((0,-.16,.02))),(.11,.02,.015),FLAME,bevel=.004)
    for i in range(6): cone('Helm crest',tuple(hc+V((0,-.05+.06*i,.2))),tuple(hc+V((0,.05+.08*i,.55+.08*math.sin(i)))),.05,FLAME,5)
    rg('Cape',(0,.2,2.8),.55,1.3,CLOTH,95,(R(20),0,0),4,6,.35)
    # the greatsword raised overhead, glowing along the edge
    tb('Sword grip',[(.6,-.55,3.2),(.62,-.6,3.45)],.035,LEATHER); bx('Crossguard',(.62,-.6,3.48),(.28,.05,.05),IRON)
    prism('Greatsword',[(-.07,0),(.07,0),(.06,1.6),(0,1.85),(-.06,1.6)],.04,STEEL,(1,0,0),(.1,-.35,1),(.62,-.6,3.5))
    prism('Sword edge',[(-.08,.05),(-.06,.05),(-.05,1.6),(0,1.86),(-.07,1.6)],.045,LAVA,(1,0,0),(.1,-.35,1),(.62,-.6,3.5))
    os.environ.setdefault('Q','.85')
    G=[((.7,-.9,4.3),10,(1,.45,.1)),(tuple(hc+V((0,-.2,.02))),4,(1,.4,.1)),((0,-1.1,2.6),8,(1,.4,.1))]
    finish3(KEY,H,G,G,yaw=-70,el=10,spin=-35)
