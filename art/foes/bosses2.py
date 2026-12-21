# concept bosses, second batch. usage: flock /tmp/blender.lock python3 bosses2.py <key> [hero] [game] [export]
import sys
KEY=sys.argv[1]
exec(open('/home/claude/v3/kit.py').read())
exec(open('/home/claude/v3/art/foes/common.py').read())
rnd=random.Random(11)
HAZE.update({'gravedigger_king':(1,.5,.15),'prism_warden':(.55,.3,1),'old_sump':(.35,.75,.25),'lamplighter':(1,.55,.15)})
V=Vector
def hero_low(key,H,glows=(),tz=.52,yaw=-32,el=12,samples=32,cold=(.4,.62,1),px=768):
    kill_lights(); s=H/1.8; t=Vector((0,0,H*tz))
    L('Key','AREA',(-2.6*s,-2.4*s,3.2*s),70*s*s,globals().get('KEYC',(1,.78,.55)),1.2*s,t)
    L('Rim cold','AREA',(2.4*s,2.6*s,2.6*s),420*s*s,cold,.6*s,t)
    L('Rim warm','AREA',(-2.6*s,2.2*s,1.6*s),220*s*s,globals().get('WARMC',(1,.55,.3)),.6*s,t)
    L('Fill','AREA',(2.6*s,-2.4*s,.8*s),5*s*s,(.7,.6,.85),2.5*s,t)
    for p,e,c in glows: L('Glow','POINT',p,e,c,.05)
    wd=sc.world; wd.node_tree.nodes['Background'].inputs[0].default_value=(.004,.0035,.004,1); wd.node_tree.nodes['Background'].inputs[1].default_value=1
    fl=fadefloor(H*1.1); cd.type='PERSP'; cd.lens=55; a=R(yaw); e=R(el); dist=H*2.35
    d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))); cam.location=t+d*dist; cam.rotation_euler=(t-cam.location).to_track_quat('-Z','Y').to_euler()
    hz=haze(key,t,H,d)
    engine(px,samples); sc.render.film_transparent=False; sc.render.filepath=OUTD+key+'_hero.png'; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(fl); bpy.data.objects.remove(hz)
def skirt(name,top_z,bot_z,r_top,r_bot,m,open_deg=40,cols=28,rows=8,seed=1,yoff=0,flat=.82):
    q=random.Random(seed); cut=[q.uniform(.8,1.0) if i%3 else q.uniform(.62,.85) for i in range(cols+1)]; vs=[];fs=[]
    a0=R(open_deg/2); 
    for j in range(rows+1):
        t=j/rows
        for i in range(cols+1):
            a=a0+(math.tau-2*a0)*i/cols; tt=t*cut[i]; r=r_top+(r_bot-r_top)*tt**1.2; fold=1+.06*math.sin(i*1.9+seed)*tt
            vs.append((math.sin(a)*r*fold,yoff-math.cos(a)*r*fold*flat,top_z+(bot_z-top_z)*tt))
    for j in range(rows):
        for i in range(cols): k=j*(cols+1)+i; fs.append((k,k+cols+1,k+cols+2,k+1))
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); o=bpy.data.objects.new(name,me); col.objects.link(o); put(o,name,'R',m)
    so=o.modifiers.new('Thick','SOLIDIFY'); so.thickness=.025; o['keep']=1; return o
def coffin(name,origin,av,au,L_,w,depth,m=WOOD,bands=True,lid=True):
    """coffin standing on origin, length along av, width along au, depth along au x av"""
    au=V(au).normalized(); av=V(av).normalized(); an=au.cross(av).normalized(); O=V(origin)
    pts=[(-w*.34,0),(w*.34,0),(w*.5,L_*.72),(w*.33,L_),(-w*.33,L_),(-w*.5,L_*.72)]
    prism(name,pts,depth,m,au,av,O,.02)
    if lid: prism(name+' lid',[(u*1.06,v*1.02-.02*L_) for u,v in pts],depth*.18,m,au,av,O-an*depth*.55,.01)
    if bands:
        for t in(.15,.72):
            band(name+' band',O,au,av,an,0,L_*t,cw(w,L_,L_*t),depth)
    return O,au,av,an
def band(name,O,au,av,an,u0,v,w,depth,m=RUST):
    """a strap around a coffin at height v"""
    P=O+av*v; h=w*.5+.02; d=depth*.5+.03
    tb(name,[tuple(P+au*h+an*d),tuple(P-au*h+an*d),tuple(P-au*h-an*d),tuple(P+au*h-an*d)],.022,m,cyc=True)
def cw(w,L_,v):
    t=v/L_; return 2*w*((.34+.16*t/.72) if t<=.72 else (.5-.17*(t-.72)/.28))
def mound(loc,r,h,m=DIRT,seg=12,seed=0):
    q=random.Random(seed); x,y,z=loc
    lb('Mound',(x,y,z),(r,r*.8,h),m,(0,0,q.uniform(0,3)),seg,8)
    for i in range(2):
        a=q.uniform(0,math.tau); lb('Mound',(x+math.cos(a)*r*.5,y+math.sin(a)*r*.4,z),(r*.6,r*.5,h*.75),m,(0,0,a),10,6)
    for i in range(3):
        a=q.uniform(0,math.tau); d=q.uniform(.5,1.1); ico('Clod',(x+math.cos(a)*d*r,y+math.sin(a)*d*r*.8,z+.03),(q.uniform(.1,.16)*r,)*3,m,1,(q.uniform(0,3),0,q.uniform(0,3)))
def grave(gx,gy,ga,seed):
    q=random.Random(seed); c,s_=math.cos(ga),math.sin(ga)
    bx('Grave',(gx,gy,.005),(.9,1.8,.02),HOLE,(0,0,ga),.005)
    for u,v in((-.55,-.6),(-.55,0),(-.55,.6),(0,1.05),(0,-1.05),(.3,1.0),(-.3,1.0),(.3,-1.0),(-.3,-1.0)):
        lb('Grave lip',(gx+u*c-v*s_,gy+u*s_+v*c,.0),(.22,.34,.08),DIRT,(0,0,ga+q.uniform(-.3,.3)),10,6)
    for v in(-.45,.45): mound((gx+c*.95-v*s_,gy+s_*.95+v*c,0),.62,.3,DIRT,10,seed*7+int(v*10))
    hx,hy=gx-s_*1.15,gy+c*1.15
    o=bx('Headstone',(hx,hy,.4),(.62,.16,.8),STONE,(R(q.uniform(-14,-6)),R(q.uniform(-8,8)),ga),.03)
    lathe('Headstone top','R',(hx,hy-.08,.8),(hx,hy+.08,.8),[(0,.31),(1,.31)],STONE,14)

# =====================================================================================================
if KEY=='gravedigger_king':
    H=4.7
    # ---- open graves around him: black holes in the ground, dirt heaped beside them
    grave(-1.65,-1.15,R(18),5); grave(1.55,1.75,R(-30),6)
    # a coffin he already pulled out, lid kicked open
    coffin('Dug coffin',(-1.3,-2.25,.18),(math.cos(R(18)),math.sin(R(18)),0),(-math.sin(R(18)),math.cos(R(18)),0),1.5,.62,.3,WOOD,lid=False)
    prism('Coffin lid',[(-.2,0),(.2,0),(.3,1.05),(.2,1.45),(-.2,1.45),(-.3,1.05)],.05,WOOD,(math.cos(R(18)),math.sin(R(18)),0),(-.3,-.3,.9),(-1.75,-2.75,.05),.01)
    tb('Grasping arm',[(-1.0,-2.15,.35),(-.95,-2.3,.6),(-.9,-2.5,.72)],.03,BONE)
    for f in range(4): cone('Finger bone',(-.9,-2.5,.72),(-.95+.04*f,-2.62,.78-.02*f),.014,BONE,5)
    # ---- legs: thick, wrapped in burial cloth, caked in mud
    for x,knee,ank in((-1,(-.62,-.55,.9),(-.6,-.45,.18)),(1,(.62,.25,.86),(.68,.5,.18))):
        hip=(.48*x,.05,1.6)
        limb('Thigh',hip,knee,.3,.24,DEADWOOD,12); limb('Shin',knee,ank,.24,.2,DEADWOOD,12)
        lb('Knee',knee,(.22,.22,.2),DEADWOOD)
        for k in range(4):
            p=V(hip).lerp(V(knee),.2+.25*k) if k<2 else V(knee).lerp(V(ank),(k-1)*.3)
            lathe('Leg wrap','R',tuple(p+V((0,0,-.07))),tuple(p+V((0,0,.07))),[(0,.27 if k<2 else .23),(1,.26 if k<2 else .22)],CLOTH,12)
        lb('Boot',(ank[0],ank[1]-.12,.13),(.24,.36,.15),LEATHER); lb('Mud',(ank[0],ank[1]-.08,.22),(.27,.33,.12),DIRT)
        lb('Mud',(ank[0]+.05*x,ank[1],.45),(.21,.21,.2),DIRT)
    # ---- body: huge hunched trunk
    lb('Pelvis',(0,.05,1.62),(.62,.46,.36),LEATHER)
    lb('Belly',(0,-.2,2.05),(.72,.6,.56),DEADWOOD); lb('Chest',(0,-.3,2.6),(.9,.58,.5),DEADWOOD,(R(28),0,0)); lb('Hump',(0,.25,2.95),(.85,.6,.55),DEADWOOD,(R(25),0,0))
    for i in range(7): lb('Spine knob',(0,.72-.08*i,3.35-.14*i),(.08,.07,.06),BONE,seg=8,rings=5)
    for x in(-1,1): lb('Pec',(.38*x,-.75,2.55),(.36,.2,.24),DEADWOOD,(R(20),0,0)); lb('Trap',(.45*x,-.05,3.15),(.4,.35,.22),DEADWOOD)
    lb('Rot',(.5,-.75,2.2),(.18,.1,.22),HOLE,seg=10,rings=6)
    for i in range(4): tb('Bare rib',[(.38,-.65,2.42-.1*i),(.62,-.78,2.36-.1*i),(.72,-.6,2.3-.1*i)],.025,BONE)
    for (a1,b1) in [((-.55,-.82,2.5),(-.15,-.92,2.15)),((.2,.55,3.1),(-.45,.5,2.7))]:
        tb('Scar',[a1,b1],.018,ROBE)
        for k in range(6): pp=V(a1).lerp(V(b1),(k+.5)/6); bx('Stitch',tuple(pp),(.016,.02,.1),STRING,(0,0,R(40)),.004)
    tb('Belt',[(math.sin(i/14*math.tau)*.66,.05-math.cos(i/14*math.tau)*.5,1.78) for i in range(14)],.05,LEATHER,cyc=True)
    bx('Buckle',(0,-.47,1.78),(.18,.05,.14),RUST)
    # burial cloth: a shroud skirt of torn strips and a mantle over the shoulders
    for i in range(12):
        a=i/12*math.tau; rg('Shroud strip',(math.sin(a)*.6,.05-math.cos(a)*.47,1.8),.42,1.05+.25*(i%3),CLOTH,i,(R(-8),0,a+math.pi),4,5,.35)
    shell('Mantle',(0,.0,2.95),(1.08,.88,.58),ROBE,lambda v:v.z<-.35 or (v.y<-.55 and v.z<.6),.03)
    rg('Royal train',(0,.7,3.1),1.7,2.9,ROBE,4,(R(14),0,math.pi),8,8,.35,.12)
    for i in range(16): a=i/16*math.tau; lb('Fur',(math.sin(a)*.82,.0-math.cos(a)*.66,3.05+.12*math.cos(a)),(.2,.2,.15),LEATHER,(0,0,a),10,6)
    lathe('Mantle trim','R',(0,0,2.5),(0,0,2.58),[(0,1.02),(1,1.0)],BRASS,22,.82)
    tb('Shroud sash',[(-.85,-.35,3.15),(-.55,-.85,2.7),(0,-.9,2.15),(.55,-.7,1.85)],.11,CLOTH,[1,1.2,1.2,1])
    for p in((-.62,-.85,2.65),(.05,-.95,2.12)): rg('Sash end',p,.22,.6,CLOTH,int(p[0]*10)+40,(0,0,0),3,4,.3)
    for i in range(3): rg('Grave tag',(-.5+.5*i,-.5,1.75),.1,.28,PLASTER,30+i,(0,0,0),2,3)
    # ---- head: sunk low and forward, a long dead face under a cowl
    skull((0,-1.05,2.98),2.8,EYE,.8)
    lb('Brow',(0,-1.28,3.08),(.24,.1,.07),BONE,(R(-12),0,0))
    shell('Cowl',(0,-.95,3.05),(.4,.42,.42),CLOTH,lambda v:v.y<-.45 and v.z<.55,.025,18,11)
    # crown of coffin planks, nailed to an iron coffin-handle band
    cc=V((0,-.95,3.36)); rr=.36
    tb('Crown band',[tuple(cc+V((math.cos(i/12*math.tau)*rr,math.sin(i/12*math.tau)*rr,0))) for i in range(12)],.04,RUST,cyc=True)
    q=random.Random(4)
    for i in range(9):
        a=i/9*math.tau+.2; r_=V((math.cos(a),math.sin(a),0)); t=V((-math.sin(a),math.cos(a),0)); h=q.uniform(.38,.62)
        prism('Crown plank',[(-.075,0),(.075,0),(.08,h*.75),(.02,h),(-.06,h*.85)],.035,WOOD,tuple(t),tuple((r_*.28+V((0,0,1))).normalized()),tuple(cc+r_*rr+V((0,0,-.08))),.006)
        lb('Nail',tuple(cc+r_*(rr+.04)+V((0,0,.02))),(.025,.025,.025),RUST,seg=8,rings=5)
        cone('Coffin nail',tuple(cc+r_*(rr+.02)+V((0,0,h*.55))),tuple(cc+r_*(rr+.2)+V((0,0,h*.75))),.015,RUST,5)
    bx('Crown cross',(0,-1.33,3.62),(.06,.06,.34),STONE,bevel=.01); bx('Crown cross',(0,-1.33,3.68),(.22,.06,.06),STONE,bevel=.01)
    # ---- coffins strapped to his back, a gallows-pole lantern rising out of them
    O,au,av,an=coffin('Back coffin',(.0,.85,1.75),(0,.32,1),(1,0,0),2.2,.85,.42,WOOD,bands=False)
    for v in(.35,1.1,1.75): band('Coffin strap',O,au,av,an,0,v,cw(.85,2.2,v),.42)
    O2,au2,av2,an2=coffin('Back coffin',(-1.15,.95,2.15),(1,.1,.32),(0,-.25,1),2.1,.7,.36,DEADWOOD,bands=False)
    for v in(.3,1.0,1.8): band('Coffin strap',O2,au2,av2,an2,0,v,cw(.7,2.1,v),.36)
    chain('Coffin chain',[(-.8,.6,2.3),(-.3,-.05,3.15),(.5,-.2,3.15),(.85,.5,2.4)],.022,.1,RUST)
    tb('Lantern pole',[(.25,1.45,3.2),(.3,1.4,4.25),(.25,.9,4.7),(.15,.2,4.75),(.1,-.25,4.55)],.06,WOOD,[1.1,1,1,.9,.8])
    for p in((.27,1.43,3.4),(.28,1.42,3.75)): tb('Pole lashing',[(p[0]+.08*math.cos(i/6*math.tau),p[1]+.08*math.sin(i/6*math.tau),p[2]+.015*i) for i in range(6)],.02,STRING,cyc=True)
    chain('Lantern chain',[(.1,-.25,4.53),(.1,-.3,4.25)],.016,.07,IRON)
    lc=V((.1,-.3,3.98))
    lathe('Lantern cap','R',tuple(lc+V((0,0,.27))),tuple(lc+V((0,0,.17))),[(0,.04),(1,.17)],IRON,8)
    for i in range(6): a=i/6*math.tau; tb('Lantern bar',[tuple(lc+V((math.cos(a)*.15,math.sin(a)*.15,.17))),tuple(lc+V((math.cos(a)*.16,math.sin(a)*.16,0))),tuple(lc+V((math.cos(a)*.13,math.sin(a)*.13,-.17)))],.018,IRON)
    lb('Lantern flame',tuple(lc),(.11,.11,.14),FLAME); lathe('Lantern base','R',tuple(lc+V((0,0,-.17))),tuple(lc+V((0,0,-.23))),[(0,.15),(1,.1)],IRON,8)
    # ---- arms: both fists on the spade, driving it into the ground in front of him
    T=V((-.35,-1.5,2.25)); B=V((.75,-2.25,.85)); d=(B-T).normalized()
    hands=[T.lerp(B,.1),T.lerp(B,.42)]
    for x,hand,elb in((-1,hands[0],(-1.05,-.95,2.15)),(1,hands[1],(1.2,-1.05,1.85))):
        sh=V((.88*x,-.2,2.95)); lb('Shoulder',tuple(sh),(.38,.36,.34),DEADWOOD)
        limb('Upper arm',tuple(sh),elb,.3,.25,DEADWOOD,12); limb('Forearm',elb,tuple(hand),.27,.2,DEADWOOD,12)
        lb('Forearm mass',tuple(V(elb).lerp(hand,.35)),(.27,.27,.26),DEADWOOD); lb('Fist',tuple(hand),(.21,.19,.21),DEADWOOD)
        lathe('Arm wrap','R',tuple(V(elb).lerp(hand,.62)),tuple(V(elb).lerp(hand,.8)),[(0,.24),(1,.22)],CLOTH,12)
        for k in range(4): lb('Knuckle',tuple(hand+V((.06*(k-1.5),-.15,.07))),(.06,.06,.06),BONE,seg=8,rings=5)
        rg('Arm rag',tuple(V(sh).lerp(elb,.6)),.35,.75,CLOTH,7+x,(0,0,R(90*x)),3,5,.3)
    lathe('Spade handle','R',tuple(T-d*.3),tuple(B),[(0,.1),(.5,.095),(.9,.11),(1,.13)],WOOD,10)
    bx('Spade grip',tuple(T-d*.25),(.42,.09,.09),WOOD,(0,R(55),R(-35)),.02)
    au=V((.72,.69,0)).normalized()
    prism('Spade blade',[(-.5,0),(.5,0),(.56,.75),(.4,1.15),(0,1.32),(-.4,1.15),(-.56,.75)],.06,RUST,tuple(au),tuple(d),tuple(B-d*.05),.015)
    bx('Spade collar',tuple(B),(.3,.18,.18),IRON,(0,0,0),.03)
    prism('Spade notch',[(0,0),(.1,.08),(0,.15)],.06,HOLE,tuple(au),tuple(d),tuple(B+au*.22+d*.35))
    mound((1.75,-3.15,0),.6,.3,DIRT,14,3)
    for i in range(6): ico('Flung dirt',(1.0+.25*i,-2.4+.12*i,.75+.4*math.sin(i)),.07+.03*(i%3),DIRT,1)
    for i in range(3): ico('Mud on blade',tuple(B+au*(.18*(i-1))+d*.2+V((0,-.06,.04))),.1,DIRT,1)
    for i,(p,s) in enumerate([((-.3,-.55,1.0),.4),((.4,-.6,.6),.3)]): ico('Mud splat',p,s*.35,DIRT,1)
    os.environ.setdefault('Q','.8')
    finish(KEY,H,2.6,glows=[((.1,-.45,3.98),90,(1,.5,.18)),((.1,-1.5,3.0),5,(1,.2,.05))])

# =====================================================================================================
def rock(name,loc,size,m=STONE,rot=(0,0,0),seed=0,jit=.08,sub=2,cuts=8):
    if sub==2 and min(size)>=.5: sub=3
    q=random.Random(seed); o=ico(name,loc,size,m,sub,rot)
    for v in o.data.vertices: v.co*=1+q.uniform(-jit,jit)*(1 if sub<3 else .6)
    for c in range(cuts):
        n=V((q.uniform(-1,1),q.uniform(-1,1),q.uniform(-.6,1))).normalized(); k=q.uniform(.58,.82)
        for v in o.data.vertices:
            dd=v.co.dot(n)
            if dd>k: v.co-=n*(dd-k)
    e=o.modifiers.new('Edges','EDGE_SPLIT'); e.split_angle=R(28); return o
def crystal(name,a,b,r,m=None,seg=6):
    o=lathe(name,'R',a,b,[(0,r*.75),(.12,r),(.72,r*.92),(1,0)],m or CRYSTAL,seg); o.rotation_euler=(0,0,0)
    e=o.modifiers.new('Edges','EDGE_SPLIT'); e.split_angle=R(30); o['keep']=1; return o
def cluster(base,d,n,ln,r,seed,spread=.55,m=None):
    q=random.Random(seed); d=V(d).normalized(); b=V(base)
    t1=d.orthogonal().normalized(); t2=d.cross(t1)
    for i in range(n):
        a=q.uniform(0,math.tau); s=q.uniform(0,spread)*(0 if i==0 else 1); dd=(d+t1*math.cos(a)*s+t2*math.sin(a)*s).normalized()
        l=ln*(1 if i==0 else q.uniform(.35,.8)); rr=r*(1 if i==0 else q.uniform(.45,.8))
        p=b+t1*math.cos(a)*r*.8*(i>0)+t2*math.sin(a)*r*.8*(i>0)
        crystal('Crystal',tuple(p-dd*rr),tuple(p+dd*l),rr,m)

if KEY=='prism_warden':
    H=4.4
    MATS['CRYSTAL'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.4
    # ---- three great masses: the core torso and two shoulder-arm masses (it splits along these)
    # legs: short stone pillars
    for x in(-1,1):
        rock('Thigh',(.68*x,.25,1.0),(.42,.42,.48),STONE,(0,0,x),3+x)
        rock('Shin',(.78*x,.1,.42),(.38,.4,.42),STONE,(0,0,x*2),5+x)
        rock('Foot',(.82*x,-.12,.12),(.42,.5,.16),OBSIDIAN,(0,0,0),7+x)
        cluster((.95*x,.25,.65),(x,.3,.4),3,.5,.09,10+x)
    rock('Pelvis',(0,.25,1.4),(.72,.55,.42),OBSIDIAN,(0,0,0),9)
    # core mass: a huge faceted boulder leaning forward, the eye set in its chest
    rock('Core',(0,0,2.35),(1.05,.85,.95),STONE,(R(18),0,0),11,.1)
    rock('Core plate',(0,-.55,2.95),(.8,.45,.3),OBSIDIAN,(R(30),0,0),12)
    rock('Core plate',(0,-.6,1.75),(.7,.4,.28),OBSIDIAN,(R(-20),0,0),13)
    rock('Back slab',(0,.6,2.7),(.85,.4,.7),OBSIDIAN,(R(-15),0,0),14)
    # the eye: a faceted crystal heart in a stone socket, brow and cheek plates around it
    lb('Eye socket',(0,-.72,2.38),(.46,.25,.42),HOLE)
    ico('Eye',(0,-.86,2.38),(.3,.22,.3),CRYSTAL,2)
    lb('Pupil',(0,-1.07,2.38),(.09,.03,.13),HOLE,seg=10,rings=6)
    for i in range(10):
        a=i/10*math.tau; d=V((math.cos(a),0,math.sin(a)))
        crystal('Eye shard',tuple(V((0,-.8,2.38))+d*.4),tuple(V((0,-.95,2.38))+d*(.62+.12*(i%2))),.05)
    for k,(p,d) in enumerate([((-.55,-.55,3.1),(-.5,-.6,1)),((.6,-.5,3.05),(.6,-.5,1)),((-.65,-.75,1.6),(-.6,-.8,-.4)),((.6,-.75,1.55),(.7,-.7,-.4))]): cluster(p,d,4,.55,.09,100+k,.4)
    rock('Brow',(0,-.9,2.82),(.62,.22,.16),STONE,(R(-12),0,0),15,.08)
    for x in(-1,1): rock('Cheek',(.48*x,-.9,2.05),(.28,.22,.3),STONE,(0,0,0),16+x)
    # head: no face, a crown of crystal on a low stone knot
    rock('Head',(0,-.25,3.3),(.42,.4,.32),STONE,(0,0,.4),18)
    cluster((0,-.2,3.45),(0,-.15,1),7,1.15,.16,20,.6)
    # shoulder-arm masses: each a slab of rock with a crystal ridge, knuckles on the ground
    for x in(-1,1):
        sh=V((1.35*x,.1,3.0)); rock('Shoulder',tuple(sh),(.8,.7,.68),STONE,(0,R(20*x),0),21+x)
        rock('Shoulder cap',tuple(sh+V((.25*x,.05,.4))),(.55,.5,.3),OBSIDIAN,(0,R(30*x),0),23+x)
        el=V((1.85*x,-.25,1.95)); rock('Upper arm',tuple(sh.lerp(el,.5)),(.6,.58,.8),STONE,(0,R(-25*x),0),25+x)
        rock('Forearm',tuple(el+V((.03*x,-.22,-.55))),(.7,.66,.95),STONE,(R(18),R(10*x),0),27+x)
        rock('Forearm plate',tuple(el+V((.4*x,-.1,-.4))),(.35,.5,.65),OBSIDIAN,(R(18),0,0),35+x)
        rock('Fist',(1.95*x,-.8,.45),(.66,.62,.5),OBSIDIAN,(0,0,.5*x),29+x)
        for k in range(3): rock('Knuckle',(1.95*x+.24*(k-1),-1.22,.22),(.2,.18,.22),STONE,(0,0,0),31+k+3*x)
        cluster(tuple(sh+V((.3*x,.25,.5))),(.7*x,.35,1),7,1.55,.22,40+x,.5)
        cluster(tuple(el+V((.5*x,0,-.3))),(1*x,.1,.25),5,.9,.14,42+x,.45)
        cluster(tuple(el+V((.3*x,.35,-.9))),(.6*x,.7,-.1),4,.6,.1,46+x,.45)
        cluster((1.95*x,-.6,.85),(.5*x,-.2,1),3,.55,.09,48+x,.5)
        # the seam where this mass meets the core: a split full of light
        for k in range(3):
            p=V((.85*x,-.3+.35*k,2.1+.4*k)); crystal('Seam',tuple(p-V((.15*x,0,0))),tuple(p+V((.35*x,-.25,.15))),.08)
    for i in range(6):
        a=i/6*math.tau+.3; p=V((math.cos(a)*.95,math.sin(a)*.6+.1,2.35+.5*math.sin(a*2)))
        if p.y<-.3: continue
        cluster(tuple(p),(math.cos(a),math.sin(a)+.3,.4),3,.55,.09,90+i,.4)
    # the back: the biggest growth, the thing you see from above
    cluster((0,.8,2.95),(0,.8,1),7,1.6,.24,50,.5)
    cluster((-.45,.85,2.3),(-.4,1,.5),4,1.0,.16,51,.5); cluster((.5,.8,2.2),(.4,1,.4),4,1.1,.16,52,.5)
    # ground: shards and rubble shed around it
    q=random.Random(60)
    for i in range(10):
        a=q.uniform(0,math.tau); d=q.uniform(1.3,2.3); p=V((math.cos(a)*d,math.sin(a)*d*.9,0))
        if i%2: cluster(tuple(p),(q.uniform(-.4,.4),q.uniform(-.4,.4),1),3,q.uniform(.35,.6),.08,70+i,.6)
        else: rock('Rubble',tuple(p+V((0,0,.08))),(q.uniform(.12,.22),)*3,STONE,(0,0,0),80+i)
    finish(KEY,H,2.75,glows=[((0,-1.4,2.38),60,(.55,.3,1)),((0,.9,4.2),25,(.55,.3,1)),((0,-.4,3.9),20,(.55,.3,1))])

# =====================================================================================================
def weed(top,length,seed,sway=(0,0),r=.03,m=None):
    q=random.Random(seed); x,y,z=top; pts=[]
    for i in range(6): t=i/5; pts.append((x+math.sin(t*5+seed)*.07+sway[0]*t,y+sway[1]*t+math.cos(t*4+seed)*.05,z-length*t))
    tb('Bog weed',pts,r,m or LEAF,[1.2,1,1,.9,.7,.3])
if KEY=='old_sump':
    H=4.4; KEYC=(.55,.7,.6); WARMC=(.35,.6,.45)
    # ---- the bog: black water in uneven pools, scum, reeds, rings where it breaks the surface
    q=random.Random(21)
    for i in range(7):
        a=i/7*math.tau; lb('Bog water',(math.cos(a)*1.3,-.4+math.sin(a)*1.1,-.03),(q.uniform(1.4,1.9),q.uniform(1.1,1.5),.04),OBSIDIAN,(0,0,a),20,6)
    for i in range(7):
        a=q.uniform(0,math.tau); d=q.uniform(2.0,2.8); lb('Scum',(math.cos(a)*d,-.3+math.sin(a)*d*.8,.0),(q.uniform(.25,.5),q.uniform(.18,.35),.025),MOSS,(0,0,a),12,4)
    tb('Ripple',[(math.cos(i/16*math.tau)*(2.05+.12*math.sin(i*2.3)),-.3+math.sin(i/16*math.tau)*(1.85+.1*math.cos(i*1.7)),.015) for i in range(16)],.014,DEADWOOD,cyc=True)
    for i in range(12):
        a=q.uniform(0,math.tau); d=q.uniform(2.3,3.0); p=(math.cos(a)*d,-.3+math.sin(a)*d*.8,0)
        for k in range(3): cone('Reed',(p[0]+.05*k,p[1]+.03*k,0),(p[0]+.05*k+q.uniform(-.15,.15),p[1]+q.uniform(-.15,.15),q.uniform(.5,1.0)),.025,THATCH,5)
    # ---- the body: a vast rotten back breaking the water, furred with bog moss
    lb('Back',(0,.5,-.2),(1.75,1.7,1.3),DEADWOOD); lb('Hump',(0,.75,.7),(1.25,1.1,.75),DEADWOOD,(R(-8),0,0))
    for i in range(9):
        a=i/9*math.tau; lb('Moss hide',(math.cos(a)*.85,.7+math.sin(a)*.8,.95+.1*math.sin(a*3)),(.65,.55,.3),MOSS,(R(20*math.sin(a)),R(20*math.cos(a)),a),12,7)
    for x in(-1,1): lb('Flank',(1.3*x,.2,-.1),(.75,1.2,.6),DEADWOOD,(0,0,R(15*x)))
    for i in range(7): cone('Back spine',(0,1.55-.28*i,1.25+.12*math.sin(i*.6)),(0,1.75-.28*i,1.6+.1*math.sin(i)),.09,BONE,6)
    lb('Tail',(.3,2.2,-.1),(.6,.9,.35),DEADWOOD,(0,0,R(20))); lb('Tail',(.75,2.9,-.1),(.32,.6,.2),MOSS,(0,0,R(35)))
    # rot: a torn flank with ribs showing
    lb('Rot hole',(1.45,.2,.4),(.32,.5,.38),HOLE,(0,0,R(15)))
    for i in range(4): tb('Rib',[(1.28,-.15+.22*i,.85),(1.68,-.05+.22*i,.55),(1.75,0+.22*i,.15)],.04,BONE,[1,1,.7])
    # gas sacs: swollen blisters bulging between the moss
    for i,(p,s) in enumerate([((-.7,.95,1.05),.28),((.55,1.15,1.05),.32),((1.0,.55,.78),.2),((-1.05,.35,.7),.24)]):
        lb('Gas sac',p,(s,s,s*.8),MARBLE); lathe('Sac collar','R',(p[0],p[1],p[2]-s*.55),(p[0],p[1],p[2]-s*.25),[(0,s*1.15),(1,s*.95)],MOSS,10)
        for k in range(4): a=k*1.6+i; tb('Vein',[(p[0]+math.cos(a)*s*.25,p[1]+math.sin(a)*s*.25,p[2]+s*.78),(p[0]+math.cos(a)*s*.8,p[1]+math.sin(a)*s*.8,p[2]+s*.4),(p[0]+math.cos(a)*s*1.0,p[1]+math.sin(a)*s*1.0,p[2]-s*.2)],.014,ROBE)
    lb('Burst sac',(.95,1.45,.95),(.25,.25,.1),HOLE,seg=12,rings=6)
    # ---- the head: all mouth. upper jaw hauled up, lower jaw hanging under the waterline
    lb('Upper jaw',(0,-.95,1.0),(1.45,.95,.4),DEADWOOD,(R(-30),0,0))
    lb('Snout',(0,-1.45,1.2),(1.25,.5,.28),DEADWOOD,(R(-38),0,0))
    for i in range(9): lb('Wart',(-1.0+.25*i,-1.55+.12*abs(i-4)*.3,1.38-.03*abs(i-4)),(.12,.1,.08),MOSS if i%2 else DEADWOOD,seg=10,rings=6)
    lb('Throat',(0,-1.15,.42),(1.25,.85,.5),HOLE)
    lb('Lower jaw',(0,-1.45,-.16),(1.55,1.05,.28),DEADWOOD)
    tb('Lower lip',[(1.36*math.sin(t),-1.45-.92*math.cos(t)+.12,.0+.04*math.sin(t*7)) for t in [-1.3+2.6*i/12 for i in range(13)]],.1,DEADWOOD,[.5,.9,1.1,.8,1,1.2,.9,1.1,1,.8,1.1,.9,.5])
    for i in range(6): t=-1.0+2.0*i/5; x=1.1*math.sin(t); tb('Slime',[(x,-1.0-.8*math.cos(t)-.2,.8),(x*1.02,-1.05-.85*math.cos(t)-.2,.45),(x*1.04,-1.0-.9*math.cos(t),.1)],.012+.006*(i%2),STRING,[1,.5,1])
    for x in(-1,1): tb('Brow bone',[(.25*x,-.45,1.62),(.6*x,-.75,1.5),(.95*x,-.9,1.28)],.07,BONE,[.6,1,.4])
    lb('Tongue',(.1,-1.5,.12),(.55,.6,.14),ROBE,(0,0,R(10)))
    qq=random.Random(5)
    for i in range(19):
        t=-1.35+2.7*i/18; x=1.22*math.sin(t); y=-1.12-.85*math.cos(t)-.2; z=.95-.05*abs(math.sin(t))-.28*(1-math.cos(t))
        if i in(4,13): continue
        l=qq.uniform(.25,.5) if i%2 else qq.uniform(.14,.25); cone('Fang',(x,y,z),(x*.94+qq.uniform(-.05,.05),y+.05,z-l),.05 if i%2 else .035,BONE,6)
    for i in range(15):
        t=-1.3+2.6*i/14; x=1.3*math.sin(t); y=-1.5-.82*math.cos(t)+.18; z=.08
        if i in(3,10): continue
        l=qq.uniform(.18,.34) if i%2==0 else qq.uniform(.08,.16); cone('Fang',(x,y,z),(x*.97+qq.uniform(-.06,.06),y+.06,z+l),.04 if i%2==0 else .03,BONE,6)
    for x in(-1,1): lb('Jaw hinge',(1.42*x,-.55,.35),(.35,.45,.42),DEADWOOD)
    # eyes: clusters of small wet black beads sunk in lumps along the brow, one milky blind one
    for x in(-1,1):
        for k,(dx,dy,dz,s) in enumerate([(.62,-.62,1.55,.075),(.82,-.45,1.42,.06),(.45,-.42,1.65,.055),(.95,-.7,1.3,.05)]):
            lb('Eye lump',(dx*x,dy+.04,dz-.02),(s*1.9,s*1.7,s*1.3),DEADWOOD,seg=10,rings=6); lb('Eye',(dx*x,dy-.04,dz),(s,s*.8,s*.9),HOLE,seg=10,rings=6)
    lb('Blind eye',(-.25,-.7,1.6),(.11,.09,.1),MARBLE,seg=12,rings=7); lb('Eye lump',(-.25,-.62,1.6),(.17,.14,.13),DEADWOOD,seg=10,rings=6)
    # lures: stalks off the brow, each ending in a hanging glowing bulb
    LURES=[]
    for k,(x,top,tip) in enumerate([(-.3,(-.55,-.9,2.6),(-.75,-1.55,2.3)),(.15,(.1,-.6,3.0),(.25,-1.4,2.85)),(.45,(.75,-.85,2.5),(1.05,-1.45,2.15))]):
        base=(x,-.4,1.5); tb('Lure stalk',[base,(base[0]+.05,base[1]-.05,base[2]+.5),top,tip],.06,DEADWOOD,[1.4,1,.75,.5])
        for j in range(3): lb('Stalk wart',tuple(V(base).lerp(V(top),.3+.25*j)+V((.04,-.02,0))),(.05,.05,.05),MOSS,seg=8,rings=5)
        tb('Lure thread',[tip,(tip[0],tip[1]-.03,tip[2]-.2),(tip[0],tip[1]-.04,tip[2]-.38)],.015,DEADWOOD)
        bp=(tip[0],tip[1]-.04,tip[2]-.52); lb('Lure bulb',bp,(.1,.1,.15),GHOST); LURES.append(bp)
        lathe('Lure hood','R',(bp[0],bp[1],bp[2]+.17),(bp[0],bp[1],bp[2]-.06),[(0,.03),(.4,.11),(1,.14)],DEADWOOD,10).modifiers.new('T','SOLIDIFY').thickness=.015
        weed((bp[0],bp[1],bp[2]-.1),.3,60+k,(0,0),.015,MOSS)
    # bog weed draped over everything
    for i,(p,l) in enumerate([((-1.1,-.9,.95),.9),((-.6,-1.6,1.05),.8),((.4,-1.65,1.05),.75),((1.0,-1.1,.95),.85),((.0,-1.8,1.0),.5),((-1.4,-.2,.75),.8),((1.5,-.3,.7),.7),((-.9,1.0,1.2),1.2),((.8,1.5,.9),1.0),((0,1.9,.9),1.0)]):
        weed(p,l,i,(.05*(i%3-1),-.08),.035,LEAF if i%2 else MOSS)
    # arms: two long gaunt arms hauling it up onto the bank
    for x in(-1,1):
        sh=V((1.55*x,-.5,.15)); el=V((2.45*x,-1.0,.95)); wr=V((2.35*x,-2.0,.12))
        if x>0: el=V((2.5,-.6,1.25)); wr=V((2.55,-1.75,.15))
        lb('Shoulder',tuple(sh),(.45,.45,.4),LEATHER)
        limb('Upper arm',tuple(sh),tuple(el),.22,.16,DEADWOOD,10); limb('Forearm',tuple(el),tuple(wr),.16,.11,DEADWOOD,10)
        lb('Elbow',tuple(el),(.17,.17,.17),DEADWOOD); lb('Hand',tuple(wr),(.2,.22,.08),DEADWOOD)
        for f in range(4):
            a=R(-50+33*f)*x; tip=wr+V((math.sin(a)*.6,-math.cos(a)*.6,-.1)); mid=wr+V((math.sin(a)*.32,-math.cos(a)*.32,.12))
            tb('Finger',[tuple(wr),tuple(mid),tuple(tip)],.04,DEADWOOD,[1,.85,.4]); cone('Claw',tuple(tip),tuple(tip+V((math.sin(a)*.15,-math.cos(a)*.15,-.08))),.03,BONE,5)
        weed(tuple(el),.55,70+x,(0,0),.03,LEAF)
    # gas bubbles breaking the surface around it
    for i in range(14):
        a=q.uniform(0,math.tau); d=q.uniform(1.6,2.5); s=q.uniform(.06,.16); lb('Bubble',(math.cos(a)*d,-.3+math.sin(a)*d*.85,.0),(s,s,s*.8),MARBLE,seg=10,rings=6)
    gl=[(V(p)+V((0,-.15,0)),14,(.35,1,.55)) for p in LURES]; os.environ.setdefault('Q','.85')
    G=[(tuple(p),e,c) for p,e,c in gl]+[((0,-1.3,.6),6,(.35,1,.55))]
    if len(sys.argv)<3 or 'hero' in sys.argv[2:]: hero_low(KEY,H,G,.3,el=16)
    sys.argv=sys.argv[:2]+[m for m in(sys.argv[2:] or ['game','export']) if m!='hero']
    finish(KEY,H,3.4,glows=G)

# =====================================================================================================
if KEY=='lamplighter':
    H=5.3
    # ---- legs: long, thin, a little bowed, in tall pointed boots
    for x,knee,ank in((-1,(-.3,-.2,1.25),(-.36,.05,.12)),(1,(.32,-.05,1.3),(.4,.35,.12))):
        hip=(.2*x,.05,2.35); limb('Thigh',hip,knee,.11,.08,CLOTH,10); limb('Shin',knee,ank,.08,.06,CLOTH,10)
        lb('Knee',knee,(.09,.09,.09),CLOTH,seg=10,rings=6)
        lathe('Boot','R',(ank[0],ank[1],.0),(ank[0],ank[1],.65),[(0,.1),(.2,.085),(.8,.075),(1,.1)],LEATHER,10)
        tb('Boot toe',[(ank[0],ank[1]+.03,.06),(ank[0],ank[1]-.2,.05),(ank[0],ank[1]-.36,.1)],.07,LEATHER,[1,.7,.25])
    # ---- body: narrow, stooped, in a long soot-black coat
    lb('Pelvis',(0,.05,2.4),(.25,.18,.18),CLOTH)
    lathe('Waistcoat','R',(0,.0,2.35),(0,-.12,3.4),[(0,.22),(.4,.2),(.8,.24),(1,.2)],ROBE,12,.75)
    for i in range(5): lb('Button',(0,-.18-.02*i,2.55+.17*i),(.025,.02,.025),BRASS,seg=8,rings=5)
    shell('Coat',(0,.0,2.95),(.36,.3,.62),CLOTH,lambda v:(v.y<-.55 and abs(v.x)<.45) or v.z>.82,.025,18,12)
    # greatcoat skirt: long panels flaring out to the ankles, open at the front
    skirt('Greatcoat',2.6,.3,.32,.62,CLOTH,46,30,8,3,.04)
    for i in range(6): ang=R(160)*(1 if i%2 else -1)*(.5+.1*i); rg('Coat rag',(math.sin(ang)*.5,.04-math.cos(ang)*.42,.75),.2,.45,CLOTH,60+i,(0,0,ang+math.pi),2,4,.3)
    # caped collar: three short shoulder capes stacked, the coachman's kind
    for k,(z,sx,sy,sz) in enumerate([(3.5,.36,.3,.22),(3.38,.46,.38,.3),(3.24,.56,.46,.38)]):
        shell('Shoulder cape',(0,.04,z),(sx,sy,sz),CLOTH if k!=1 else OBSIDIAN,lambda v:v.z<-.05 or (v.y<-.7 and abs(v.x)<.35),.03,20,10)
    for i in range(10): ang=-2.4+4.8*i/9; rg('Cape fringe',(math.sin(ang)*.56,.04-math.cos(ang)*.46,3.27),.24,.3,CLOTH,40+i,(0,0,ang+math.pi),2,3,.2,0)
    shell('Collar',(0,.0,3.62),(.22,.2,.22),CLOTH,lambda v:v.z<-.2 or v.y<-.5,.03,14,9)
    tb('Belt',[(math.sin(i/12*math.tau)*.26,.02-math.cos(i/12*math.tau)*.2,2.42) for i in range(12)],.03,LEATHER,cyc=True)
    for k in range(5): a=-.7+.35*k; tb('Wick',[(math.sin(a)*.27,-math.cos(a)*.21,2.42),(math.sin(a)*.3,-math.cos(a)*.23-.02,2.2-.04*k)],.012,STRING)
    for i in range(3): lathe('Oil flask','R',(-.28+.07*i,.12,2.2),(-.28+.07*i,.13,2.42),[(0,.045),(.6,.05),(.8,.02),(1,.015)],BRASS if i==1 else IRON,8)
    # a short ladder strapped across his back
    for x in(-1,1): bx('Ladder rail',(.17*x,.35,3.0),(.04,.04,1.6),WOOD,(R(-8),0,0),.008)
    for i in range(6): bx('Ladder rung',(0,.35+.015*(i-3),2.35+.26*i),(.4,.03,.03),WOOD,(R(-8),0,0),.006)
    tb('Ladder strap',[(-.25,-.0,3.35),(0,.4,3.15),(.25,.0,3.35)],.02,LEATHER)
    # ---- head: a long gaunt face hung forward on a thin neck, under a tall crooked hat
    lathe('Neck','R',(0,-.02,3.4),(0,-.2,3.68),[(0,.06),(1,.05)],MARBLE,8)
    hx,hy,hz=0,-.32,3.86
    _n0=len(bpy.data.objects)
    lb('Head',(hx,hy+.03,hz+.04),(.13,.15,.19),MARBLE); lb('Jaw',(hx,hy-.04,hz-.13),(.09,.1,.1),MARBLE)
    for x in(-1,1):
        lb('Cheek hollow',(.09*x,hy-.08,hz-.05),(.035,.05,.06),HOLE,seg=8,rings=5)
        lb('Socket',(.055*x,hy-.12,hz+.04),(.04,.03,.035),HOLE,seg=10,rings=6); lb('Eye',(.055*x,hy-.145,hz+.04),(.02,.01,.018),FLAME,seg=8,rings=5)
    cone('Nose',(0,hy-.14,hz+.02),(0,hy-.24,hz-.06),.03,MARBLE,6)
    lb('Mouth',(0,hy-.13,hz-.13),(.055,.012,.012),HOLE,seg=8,rings=5)
    for i in range(5): bx('Stitch',(-.04+.02*i,hy-.14,hz-.13),(.005,.006,.04),STRING,bevel=.002)
    for i in range(6): tb('Lank hair',[(-.1+.04*i,hy+.1,hz+.1),(-.12+.048*i,hy+.15,hz-.05),(-.13+.052*i,hy+.13,hz-.25)],.012,OBSIDIAN,[1,.8,.3])
    for o in list(bpy.data.objects)[_n0:]: o.location=V((hx,hy,hz))+(o.location-V((hx,hy,hz)))*1.3; o.scale=o.scale*1.3
    lathe('Hat brim','R',(hx,hy+.02,hz+.2),(hx,hy+.02,hz+.23),[(0,.32),(1,.31)],CLOTH,16,.9)
    tb('Hat',[(hx,hy+.02,hz+.2),(hx+.01,hy+.06,hz+.5),(hx+.08,hy+.18,hz+.78),(hx+.25,hy+.38,hz+.95)],.17,CLOTH,[1,1.08,1.1,.95])
    tb('Hat band',[(hx+math.cos(i/12*math.tau)*.175,hy+.025+math.sin(i/12*math.tau)*.175,hz+.3) for i in range(12)],.03,BRASS,cyc=True)
    lb('Hat top',(hx+.25,hy+.38,hz+.95),(.16,.16,.05),CLOTH,(R(-50),R(40),0),12,6)
    # ---- right arm: high on the lamplighter's pole
    sh=V((.32,.02,3.4)); el=V((.62,-.05,2.95)); wr=V((.72,-.42,3.2))
    limb('Upper arm',tuple(sh),tuple(el),.1,.09,CLOTH,8); limb('Forearm',tuple(el),tuple(wr),.09,.12,CLOTH,8)
    rg('Cuff',tuple(el),.16,.4,CLOTH,30,(0,0,R(90)),2,4,.4)
    lb('Hand',tuple(wr),(.05,.05,.06),MARBLE,seg=10,rings=6)
    for f in range(4): limb('Finger',tuple(wr+V((-.03,-.02,.03*(f-1.5)))),tuple(wr+V((-.07,-.07,.03*(f-1.5)-.02))),.014,.01,MARBLE,5)
    P0=V((.82,-.55,0.0)); P1=V((.7,-.4,5.15)); pd=(P1-P0).normalized()
    lathe('Pole','R',tuple(P0),tuple(P1),[(0,.035),(.5,.04),(1,.035)],WOOD,8)
    for t in(.25,.6): lathe('Pole ring','R',tuple(P0.lerp(P1,t)),tuple(P0.lerp(P1,t+.012)),[(0,.05),(1,.05)],BRASS,8)
    # the head of the pole: an iron hook, a brass wick-holder with the flame, a snuffer bell on a side arm
    T=P1; tb('Hook',[tuple(T),tuple(T+V((0,-.05,.22))),tuple(T+V((.0,-.25,.38))),tuple(T+V((0,-.42,.28))),tuple(T+V((0,-.4,.14)))],.025,IRON,[1,1,1,.8,.4])
    lathe('Wick holder','R',tuple(T+V((0,.02,-.05))),tuple(T+V((.0,.04,.3))),[(0,.04),(.7,.045),(1,.06)],BRASS,8)
    lathe('Pole flame','R',tuple(T+V((0,.04,.28))),tuple(T+V((-.03,.08,.8))),[(0,.06),(.3,.12),(.7,.07),(1,0)],FLAME,8)
    tb('Snuffer arm',[tuple(T+V((0,.0,-.15))),tuple(T+V((.12,.08,-.05))),tuple(T+V((.24,.12,.08)))],.015,IRON)
    lathe('Snuffer','R',tuple(T+V((.26,.12,.32))),tuple(T+V((.26,.12,.05))),[(0,.01),(.2,.05),(.7,.08),(1,.1)],BRASS,10).modifiers.new('T','SOLIDIFY').thickness=.01
    # ---- left arm: forward, a cage-lantern swinging from it
    sh=V((-.32,.02,3.4)); el=V((-.55,-.25,2.9)); wr=V((-.62,-.62,2.75))
    limb('Upper arm',tuple(sh),tuple(el),.1,.09,CLOTH,8); limb('Forearm',tuple(el),tuple(wr),.09,.12,CLOTH,8)
    rg('Cuff',tuple(el),.16,.4,CLOTH,31,(0,0,R(-80)),2,4,.4)
    lb('Hand',tuple(wr),(.05,.05,.06),MARBLE,seg=10,rings=6)
    for f in range(4): limb('Finger',tuple(wr+V((.03*(f-1.5),-.03,-.02))),tuple(wr+V((.03*(f-1.5),-.06,-.09))),.013,.009,MARBLE,5)
    chain('Lantern chain',[tuple(wr+V((0,-.03,-.08))),tuple(wr+V((0,-.06,-.42)))],.01,.045,IRON)
    lc=wr+V((0,-.06,-.72))
    lathe('Lantern roof','R',tuple(lc+V((0,0,.32))),tuple(lc+V((0,0,.2))),[(0,.03),(1,.17)],IRON,6)
    for i in range(6):
        a=i/6*math.tau; tb('Cage bar',[tuple(lc+V((math.cos(a)*.16,math.sin(a)*.16,.2))),tuple(lc+V((math.cos(a)*.15,math.sin(a)*.15,-.05))),tuple(lc+V((math.cos(a)*.11,math.sin(a)*.11,-.2)))],.014,IRON)
    lathe('Lantern floor','R',tuple(lc+V((0,0,-.2))),tuple(lc+V((0,0,-.25))),[(0,.13),(1,.09)],IRON,6)
    lathe('Lantern candle','R',tuple(lc+V((0,0,-.2))),tuple(lc+V((0,0,-.05))),[(0,.05),(1,.045)],PLASTER,8)
    lathe('Lantern flame','R',tuple(lc+V((0,0,-.05))),tuple(lc+V((0,0,.14))),[(0,.04),(.35,.06),(1,0)],FLAME,8)
    # soot and ash under him
    q=random.Random(9)
    k_=1.15; J['R'].scale=(k_,)*3; upd()
    finish(KEY,H*k_,1.3,glows=[(tuple((P1+V((0,-.1,.5)))*k_),55,(1,.55,.2)),(tuple((lc+V((0,-.15,0)))*k_),22,(1,.55,.2)),(tuple(V((0,-.75,3.9))*k_),2,(1,.4,.1))])
