# concept bosses, third batch. usage: flock /tmp/blender.lock python3 bosses3.py <key> [hero] [game] [export]
import sys
KEY=sys.argv[1]
exec(open('/home/claude/v3/kit.py').read())
exec(open('/home/claude/v3/art/foes/common.py').read())
rnd=random.Random(13)
HAZE.update({'jarl':(.35,.7,1),'foreman':(1,.5,.15),'hollow_stag':(.3,1,.55),'carrion_matron':(1,.38,.12)})
V=Vector

# ------------------------------------------------------------------ helpers (copied/adapted from bosses2, that file is not touched)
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
    o=lathe(name,'R',a,b,[(0,r*.75),(.12,r),(.72,r*.92),(1,0)],m or CRYSTAL,seg)
    e=o.modifiers.new('Edges','EDGE_SPLIT'); e.split_angle=R(30); o['keep']=1; return o
def shard(name,a,b,r,m=ICE,seg=5):
    o=lathe(name,'R',a,b,[(0,r*.8),(.15,r),(.5,r*.7),(1,0)],m,seg)
    e=o.modifiers.new('Edges','EDGE_SPLIT'); e.split_angle=R(30); o['keep']=1; return o
def mound(loc,r,h,m=DIRT,seg=12,seed=0):
    q=random.Random(seed); x,y,z=loc
    lb('Mound',(x,y,z),(r,r*.8,h),m,(0,0,q.uniform(0,3)),seg,8)
    for i in range(2):
        a=q.uniform(0,math.tau); lb('Mound',(x+math.cos(a)*r*.5,y+math.sin(a)*r*.4,z),(r*.6,r*.5,h*.75),m,(0,0,a),10,6)
def ring(name,c,r,z,m,rad=.03,n=12,flat=1,tilt=None):
    c=V(c); pts=[]
    for i in range(n):
        a=i/n*math.tau; pts.append(tuple(c+V((math.cos(a)*r,math.sin(a)*r*flat,z))))
    return tb(name,pts,rad,m,cyc=True)
def fist(p,s,m,face=V((0,-1,0)),name='Fist'):
    p=V(p); lb(name,tuple(p),(s,s*.9,s*1.05),m)
    side=face.cross(V((0,0,1))).normalized()
    for k in range(4): lb('Knuckle',tuple(p+face*s*.75+side*s*.36*(k-1.5)+V((0,0,s*.3))),(s*.27,)*3,m,seg=8,rings=5)
    lb('Thumb',tuple(p+face*s*.5-side*s*.75),(s*.35,s*.3,s*.3),m,seg=8,rings=5)
def arm(sh,el,wr,r1,r2,m,seg=12):
    limb('Upper arm',tuple(sh),tuple(el),r1,r1*.85,m,seg); limb('Forearm',tuple(el),tuple(wr),r1*.9,r2,m,seg)
    lb('Elbow',tuple(el),(r1*.85,)*3,m,seg=10,rings=6)
    lb('Forearm mass',tuple(V(el).lerp(V(wr),.3)),(r1*.95,r1*.95,r1*.9),m,seg=12,rings=8)
def feather(name,root,dirv,side,l,w,m,thick=.02,rag=0,seed=0):
    q=random.Random(seed); pts=[(-w*.5,0),(w*.5,0),(w*.55,l*.55),(w*.35,l*.85)]
    if rag: pts+=[(w*.1,l*(.78+q.uniform(-.08,.05))),(-w*.05,l*.95)]
    else: pts+=[(0,l)]
    pts+=[(-w*.4,l*.8),(-w*.55,l*.5)]
    return prism(name,pts,thick,m,tuple(V(side).normalized()),tuple(V(dirv).normalized()),tuple(root),.004)
def game_fit(key,H,glows=(),samples=20,px=480,pad=.45,gap=.6,spin=0):
    """same look as common.game_shot, but the frame is fitted to the model so wide bosses are not cut"""
    kill_lights(); s=max(1,H/1.8)
    if spin:
        J['R'].rotation_euler=(0,0,R(spin)); upd(); M=J['R'].matrix_world.copy(); glows=[(tuple(M@V(p)),e_,c) for p,e_,c in glows]
    objs=[o for o in bpy.data.objects if o.type in('MESH','CURVE')]
    P=[o.matrix_world@V(b) for o in objs for b in o.bound_box]
    x0=min(p.x for p in P); x1=max(p.x for p in P); gx=x1+gap
    sun=bpy.data.lights.new('moon','SUN'); sun.energy=1.5; sun.color=(.5,.66,1); sun.angle=.05; so=bpy.data.objects.new('moon',sun); col.objects.link(so); so.rotation_euler=(R(35),0,R(30))
    L('Warm local','POINT',(-1.2*s,-1.4*s,1.6*s),90*s*s,(1,.55,.25),.3*s)
    L('Warm ghoul','POINT',(gx-.8,-1.2,1.6),40,(1,.55,.25),.3)
    for p,e,c in glows: L('Glow','POINT',p,e,c,.05)
    wd=sc.world; wd.node_tree.nodes['Background'].inputs[0].default_value=(.02,.025,.04,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.6
    g=ghoul(gx,0,-20); fl=fadefloor(max(H,3)*1.6,(.075,.07,.065),True)
    e=R(50); up=V((0,math.sin(e),math.cos(e))); P+= [V((gx,0,0)),V((gx+.5,0,1.7))]
    vs=[p.dot(up) for p in P]; xs=[p.x for p in P]+[gx+.5]
    v0,v1=min(vs),max(vs); xa,xb=min(xs),max(xs)
    cd.type='ORTHO'; cd.ortho_scale=max(xb-xa,v1-v0)+2*pad; tg=V(((xa+xb)*.5,0,0))+up*((v0+v1)*.5)
    cam.location=tg+V((0,-math.cos(e),math.sin(e)))*14; cam.rotation_euler=(tg-cam.location).to_track_quat('-Z','Y').to_euler()
    engine(px,samples); sc.render.film_transparent=False; sc.render.filepath=OUTD+key+'_game.png'; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(fl); bpy.data.objects.remove(g)
    if spin: J['R'].rotation_euler=(0,0,0); upd()
def finish3(key,H,glows=(),gglows=None,yaw=-32,el=12,samples=32,tz=.52,spin=0):
    mode=sys.argv[2:] or ['hero','game','export']
    if 'hero' in mode:
        kill_lights(); s=H/1.8; t=V((0,0,H*tz))
        L('Key','AREA',(-2.6*s,-2.4*s,3.2*s),70*s*s,globals().get('KEYC',(1,.78,.55)),1.2*s,t)
        L('Rim cold','AREA',(2.4*s,2.6*s,2.6*s),420*s*s,globals().get('COLDC',(.4,.62,1)),.6*s,t)
        L('Rim warm','AREA',(-2.6*s,2.2*s,1.6*s),220*s*s,globals().get('WARMC',(1,.55,.3)),.6*s,t)
        L('Fill','AREA',(2.6*s,-2.4*s,.8*s),5*s*s,(.7,.6,.85),2.5*s,t)
        for p,e_,c in glows: L('Glow','POINT',p,e_,c,.05)
        wd=sc.world; wd.node_tree.nodes['Background'].inputs[0].default_value=(.004,.0035,.004,1); wd.node_tree.nodes['Background'].inputs[1].default_value=1
        fl=fadefloor(H*1.1); cd.type='PERSP'; cd.lens=55; a=R(yaw); e=R(el); dist=H*2.35
        d=V((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))); cam.location=t+d*dist; cam.rotation_euler=(t-cam.location).to_track_quat('-Z','Y').to_euler()
        hz=haze(key,t,H,d)
        engine(768,samples); sc.render.film_transparent=False; sc.render.filepath=OUTD+key+'_hero.png'; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(fl); bpy.data.objects.remove(hz)
    if 'game' in mode: game_fit(key,H,gglows if gglows is not None else glows,spin=spin)
    if 'export' in mode:
        objs=[o for o in bpy.data.objects if o.type in('MESH','CURVE')]; mx=max(max(abs(c) for c in (o.matrix_world@V(b))) for o in objs for b in o.bound_box)
        try: export(OUTD+key+'.json',objs,[None],None,float(os.environ.get('Q','1')),scale=mx*1.1+.1)
        except Exception as ex: print('EXPORT FAIL',ex)

# =====================================================================================================
if KEY=='jarl':
    H=4.6; KEYC=(.8,.88,1); COLDC=(.45,.75,1); WARMC=(.9,.6,.4)
    # ---- the ice block he is tearing out of: cracked chunks round the shins, shards bursting outward
    q=random.Random(3)
    for i in range(9):
        a=i/9*math.tau+.2; r_=.95+q.uniform(-.1,.15); p=V((math.cos(a)*r_*1.05,math.sin(a)*r_*.8+.1,q.uniform(.3,.55)))
        if math.sin(a)<-.6 and i%2: continue  # front is burst open
        rock('Ice block',tuple(p),(q.uniform(.38,.55),q.uniform(.32,.45),q.uniform(.38,.62)),ICE,(q.uniform(-.3,.3),q.uniform(-.3,.3),a),40+i,.1)
    for i in range(14):
        a=i/14*math.tau+q.uniform(-.15,.15); d=V((math.cos(a),math.sin(a)*.85,0)); b=V((0,.1,.15))+d*q.uniform(.7,1.0)
        shard('Ice shard',tuple(b),tuple(b+d*q.uniform(.5,1.0)+V((0,0,q.uniform(.5,1.2)))),q.uniform(.1,.18))
    for i in range(10):
        a=q.uniform(0,math.tau); dd=q.uniform(1.5,2.3); rock('Ice chunk',(math.cos(a)*dd,math.sin(a)*dd*.9,.06),(q.uniform(.1,.22),q.uniform(.1,.2),q.uniform(.07,.14)),ICE,(0,0,a),60+i,.12,2,5)
    for i in range(7):
        a=i/7*math.tau+.3; lb('Snow drift',(math.cos(a)*1.45,math.sin(a)*1.25+.1,0),(.55,.4,.1),SNOW,(0,0,a+1.57),14,6)
    lb('Ice floor',(0,.1,.0),(1.7,1.5,.05),ICE,(0,0,0),20,5)
    # ---- legs: fur-wrapped boots stuck in the ice, thick thighs in hide trousers
    for x,knee,ank in((-1,(-.72,-.3,1.0),(-.78,-.2,.2)),(1,(.72,.3,1.0),(.8,.45,.2))):
        hip=(.48*x,.05,1.8)
        limb('Thigh',hip,knee,.32,.25,CLOTH,12); limb('Shin',knee,ank,.25,.22,LEATHER,12)
        lb('Knee',knee,(.24,.24,.22),CLOTH)
        for k in range(5): lb('Boot fur',tuple(V(knee).lerp(V(ank),.15)+V((math.cos(k*1.3)*.22,math.sin(k*1.3)*.2,-.02))),(.14,.14,.12),LEATHER,seg=10,rings=6)
        for k in range(4):
            p=V(knee).lerp(V(ank),.3+.18*k); ring('Boot lace',tuple(p),.255,0,STRING,.018,10)
        lb('Boot',(ank[0],ank[1]-.12,.14),(.26,.38,.16),LEATHER)
        lb('Rime',(ank[0]+.1*x,ank[1],.6),(.2,.2,.3),ICE)
    # ---- body
    lb('Pelvis',(0,.05,1.85),(.66,.48,.38),CLOTH)
    lb('Belly',(0,-.15,2.25),(.74,.6,.52),SKIN); lb('Chest',(0,-.25,2.82),(.92,.6,.52),SKIN,(R(18),0,0)); lb('Back',(0,.25,3.0),(.88,.6,.58),SKIN,(R(20),0,0))
    for x in(-1,1): lb('Pec',(.4*x,-.72,2.82),(.38,.2,.26),SKIN,(R(20),0,0)); lb('Trap',(.45*x,-.02,3.3),(.42,.36,.22),SKIN)
    for i in range(3):
        for x in(-1,1): lb('Abs',(.16*x,-.66+.02*i,2.45-.17*i),(.14,.08,.08),SKIN,seg=10,rings=6)
    tb('Torc',[(math.sin(i/12*math.tau)*.5,-.35-math.cos(i/12*math.tau)*.38,3.28-.12*math.cos(i/12*math.tau)) for i in range(12)],.05,BRASS,cyc=True)
    for x in(-1,1): lb('Torc end',(.12*x,-.74,3.12),(.08,.07,.08),BRASS,seg=10,rings=6)
    # frost-bitten skin: blue patches cracking through
    for p,s,r_ in[((-.45,-.78,2.95),(.22,.09,.2),(R(20),0,.3)),((.25,-.7,2.3),(.16,.08,.14),(0,0,-.2)),((.55,-.35,3.25),(.2,.12,.12),(0,0,0)),((-.2,.6,3.15),(.3,.15,.22),(0,0,0))]:
        lb('Frostbite',p,s,ICE,r_,12,7)
    for a1,b1 in[((-.6,-.82,3.05),(-.25,-.86,2.6)),((.1,-.84,2.9),(.4,-.78,2.55))]: tb('Scar',[a1,b1],.02,ROBE)
    tb('Belt',[(math.sin(i/14*math.tau)*.72,.05-math.cos(i/14*math.tau)*.54,2.0) for i in range(14)],.08,LEATHER,cyc=True)
    lathe('Belt boss','R',(0,-.5,2.0),(0,-.62,2.0),[(0,.2),(.6,.19),(1,.12)],IRON,14); lb('Boss stud',(0,-.63,2.0),(.06,.04,.06),STEEL,seg=8,rings=5)
    tb('Harness',[(-.7,-.35,3.3),(-.35,-.8,2.9),(.3,-.78,2.35),(.68,-.45,2.05)],.06,LEATHER)
    for t in(.3,.65): lathe('Harness ring','R',(-.35+.65*t*1.0-.33,-.86,2.9-.6*t),(-.35+.65*t-.33,-.8,2.9-.6*t),[(0,.07),(1,.07)],IRON,10)
    # hide loincloth front and back
    rg('Loin hide',(0,-.5,1.95),.62,.95,LEATHER,3,(R(-5),0,0),5,6,.2)
    rg('Loin hide',(0,.5,1.95),.75,1.0,LEATHER,4,(0,0,math.pi),5,6,.25)
    # ---- fur mantle and a long cloak
    shell('Mantle',(0,.05,3.15),(1.12,.88,.55),LEATHER,lambda v:v.z<-.3 or (v.y<-.55 and v.z<.55),.03)
    for i in range(18):
        a=i/18*math.tau
        if math.cos(a)>.75: continue
        p=V((math.sin(a)*.98,.05-math.cos(a)*.78,3.12+.1*math.cos(a))); o_=V((math.sin(a),-math.cos(a),0))
        lb('Fur',tuple(p),(.2,.19,.15),DEADWOOD,(0,0,a),10,6)
        for k in range(2): cone('Fur tuft',tuple(p+V((0,0,.05*k))),tuple(p+o_*(.22+.08*k)+V((math.sin(a*3+k)*.08,0,-.28-.1*k))),.07,DEADWOOD,5)
    for i in range(9):
        a=-1.3+2.6*i/8+math.pi; lb('Snow on fur',(math.sin(a)*.75,.1-math.cos(a)*.55,3.52),(.3,.25,.09),SNOW,(0,0,a),12,6)
    for x in(-1,1): lb('Snow on fur',(.85*x,-.1,3.55),(.3,.3,.1),SNOW,(0,0,0),12,6)
    rg('Cloak',(0,.72,3.25),1.6,3.05,LEATHER,8,(R(12),0,math.pi),8,8,.35,.15)
    rg('Cloak lining',(0,.66,3.15),1.4,2.6,CLOTH,9,(R(10),0,math.pi),6,6,.3,.12)
    for i in range(5): shard('Cloak icicle',(-.55+.28*i,.98,1.0-.12*(i%2)),(-.55+.28*i,1.0,.55-.15*(i%3)),.04)
    # ---- the great axe slung across the back, blade over the left shoulder
    A0=V((.75,.95,1.6)); A1=V((-.85,1.0,4.25)); ad=(A1-A0).normalized()
    lathe('Axe haft','R',tuple(A0),tuple(A1),[(0,.06),(.5,.055),(1,.06)],WOOD,8)
    for t in(.08,.14,.2): lathe('Haft wrap','R',tuple(A0.lerp(A1,t)),tuple(A0.lerp(A1,t+.04)),[(0,.075),(1,.075)],LEATHER,8)
    side=V((0,1,0)).cross(ad).normalized()
    prism('Axe blade',[(-.08,-.05),(.15,-.05),(.55,-.3),(.75,-.1),(.78,.3),(.6,.55),(.35,.45),(.12,.3),(-.08,.25)],.05,STEEL,tuple(-side),tuple(ad),tuple(A1-ad*.35),.012)
    prism('Axe back',[(0,0),(-.28,.05),(-.3,.2),(0,.25)],.07,IRON,tuple(-side),tuple(ad),tuple(A1-ad*.3),.01)
    bx('Axe socket',tuple(A1-ad*.2),(.12,.12,.3),IRON,ad.to_track_quat('Z','Y').to_euler(),.02)
    tb('Axe strap',[(-.7,-.2,3.35),(-.2,.7,3.3),(.4,1.05,2.6),(.6,.85,2.0)],.04,LEATHER)
    # ---- head: sunk forward between the shoulders, a wild braided beard frozen stiff
    hc=V((0,-.8,3.7))
    lb('Neck',(0,-.5,3.48),(.34,.32,.3),SKIN)
    lb('Head',tuple(hc),(.3,.3,.33),SKIN); lb('Brow',tuple(hc+V((0,-.2,.08))),(.24,.1,.08),SKIN,(R(-10),0,0))
    for x in(-1,1):
        lb('Socket',tuple(hc+V((.1*x,-.22,.02))),(.07,.04,.05),HOLE,seg=10,rings=6); lb('Eye',tuple(hc+V((.1*x,-.25,.02))),(.03,.015,.022),GHOST,seg=8,rings=5)
        lb('Cheek',tuple(hc+V((.15*x,-.18,-.08))),(.1,.08,.08),SKIN,seg=10,rings=6); lb('Ear',tuple(hc+V((.25*x,0,.0))),(.04,.08,.1),SKIN,seg=8,rings=5)
    lb('Nose',tuple(hc+V((0,-.28,-.05))),(.065,.08,.09),SKIN,(R(-20),0,0),10,6)
    lb('Frost cheek',tuple(hc+V((-.18,-.15,.05))),(.08,.06,.1),ICE,seg=10,rings=6)
    # beard: a big mass and three long braids, iron rings and icicles
    lb('Beard',tuple(hc+V((0,-.14,-.34))),(.29,.19,.24),BARK,(R(25),0,0)); lb('Mouth',tuple(hc+V((0,-.29,-.16))),(.09,.03,.025),HOLE,seg=8,rings=5)
    for x in(-1,1): tb('Moustache',[tuple(hc+V((.04*x,-.3,-.1))),tuple(hc+V((.16*x,-.3,-.16))),tuple(hc+V((.22*x,-.28,-.34)))],.045,BARK,[1,1,.5])
    for k,x in enumerate((-.14,0,.14)):
        top=hc+V((x,-.32,-.42)); pts=[tuple(top+V((0,-.02*j*(1 if j<3 else 0),-.18*j))+V((math.sin(j*1.3+k)*.03,-.1*j*(j<3),0))) for j in range(6)]
        tb('Braid',pts,.06 if k==1 else .05,BARK,[1.2,1,1,.95,.85,.5])
        for j in(1,3): lathe('Braid ring','R',tuple(V(pts[j])+V((0,0,.05))),tuple(V(pts[j])-V((0,0,.05))),[(0,.072),(1,.072)],IRON,10)
        shard('Beard icicle',tuple(V(pts[-1])+V((0,0,.02))),tuple(V(pts[-1])-V((0,0,.28+.06*k))),.045)
    for i in range(5): shard('Beard icicle',tuple(hc+V((-.2+.1*i,-.35,-.45))),tuple(hc+V((-.2+.1*i,-.37,-.62-.04*(i%2)))),.03)
    for i in range(6): tb('Hair braid',[tuple(hc+V((-.22+.09*i,.12,.2))),tuple(hc+V((-.26+.1*i,.3,0))),tuple(V((-.3+.12*i,.55,3.2)))],.04,BARK,[1,1,.6])
    # iron crown: a heavy band with uneven blade-like points, frost forming on it
    cc=hc+V((0,.02,.24)); rr=.27
    ring('Crown band',tuple(cc),rr,0,IRON,.05,14); ring('Crown band',tuple(cc),rr*1.02,-.08,RUST,.035,14)
    for i in range(10):
        a=i/10*math.tau; r_=V((math.cos(a),math.sin(a),0)); t=V((-math.sin(a),math.cos(a),0)); h=.32 if i%2 else .2
        if abs(math.sin(a)+1)<.05: h=.45
        prism('Crown point',[(-.07,0),(.07,0),(.02,h),(-.02,h*.9)],.03,IRON,tuple(t),tuple((r_*.18+V((0,0,1))).normalized()),tuple(cc+r_*rr),.006)
    shard('Crown frost',tuple(cc+V((.15,-.2,.05))),tuple(cc+V((.22,-.3,.3))),.04); shard('Crown frost',tuple(cc+V((-.2,.1,.05))),tuple(cc+V((-.28,.15,.28))),.035)
    # ---- right arm: high and back, the harpoon cocked to throw
    sh=V((.98,-.12,3.15)); el=V((1.45,.15,3.45)); wr=V((1.25,-.2,4.05))
    lb('Shoulder',tuple(sh),(.42,.4,.38),SKIN); arm(sh,el,wr,.3,.22,SKIN)
    lathe('Bracer','R',tuple(el.lerp(wr,.45)),tuple(el.lerp(wr,.85)),[(0,.25),(1,.22)],IRON,12)
    for k in range(4): lb('Bracer stud',tuple(el.lerp(wr,.5+.1*k)+V((.2,0,0))),(.04,.04,.04),STEEL,seg=8,rings=5)
    fist(wr,.2,SKIN,V((0,-1,.3)).normalized())
    lb('Frostbite',tuple(sh.lerp(el,.5)+V((.1,-.2,0))),(.15,.08,.12),ICE,seg=10,rings=6)
    # harpoon: a heavy whaling spear, barbed iron head, a ring for the chain at the butt
    P0=V((1.3,1.2,4.35)); P1=V((1.15,-2.1,3.45)); pd=(P1-P0).normalized(); ps=V((1,0,0))
    lathe('Harpoon shaft','R',tuple(P0),tuple(P1),[(0,.055),(.5,.05),(1,.045)],WOOD,8)
    for t in(.25,.32,.55): lathe('Shaft binding','R',tuple(P0.lerp(P1,t)),tuple(P0.lerp(P1,t+.03)),[(0,.065),(1,.065)],STRING,8)
    lathe('Harpoon socket','R',tuple(P1-pd*.2),tuple(P1+pd*.08),[(0,.06),(1,.075)],IRON,8)
    up=pd.cross(ps).normalized()
    prism('Harpoon head',[(-.09,0),(.09,0),(.11,.12),(.06,.5),(0,.7),(-.06,.5),(-.11,.12)],.05,STEEL,tuple(up),tuple(pd),tuple(P1),.008)
    for s_ in(1,-1): prism('Harpoon barb',[(0,0),(.05,.03),(.24*s_*0+.22,-.18),(.18,-.2),(.04,-.05)],.04,STEEL,tuple(up*s_),tuple(pd),tuple(P1+pd*.22+up*.07*s_),.006)
    lathe('Butt ring','R',tuple(P0-pd*.02),tuple(P0+pd*.04),[(0,.08),(1,.08)],IRON,10)
    # chain: from the butt ring down over his right shoulder blade, round the left fist, piled at his feet
    wl=V((-1.05,-1.05,2.2))
    chain('Harpoon chain',[tuple(P0+V((0,.05,-.05))),(1.25,1.15,3.6),(1.15,.85,2.8),(.95,.1,2.4),(.3,-.95,2.15),tuple(wl+V((.1,0,0)))],.028,.13,IRON)
    chain('Harpoon chain',[tuple(wl+V((-.05,-.05,-.12))),(-1.15,-1.3,1.4),(-1.05,-1.5,.7),(-.6,-1.7,.12),(-.1,-1.85,.1),(-.3,-1.45,.1),(-.75,-1.4,.12)],.028,.13,IRON)
    # ---- left arm: forward, the chain wound round the fist
    sh=V((-.98,-.12,3.15)); el=V((-1.4,-.35,2.45))
    lb('Shoulder',tuple(sh),(.42,.4,.38),SKIN); arm(sh,el,wl,.3,.22,SKIN)
    prism('Pauldron',[(-.45,-.4),(.45,-.4),(.5,.15),(.2,.45),(-.25,.42),(-.5,.1)],.06,IRON,(0,1,0),(1,0,.0),tuple(sh+V((-.08,.0,.3))),.02)
    shell('Pauldron dome',tuple(sh+V((-.05,0,.1))),(.48,.46,.38),IRON,lambda v:v.z<-.1,.03,16,10)
    for k in range(3): shard('Pauldron frost',tuple(sh+V((-.2+.15*k,.1,.42))),tuple(sh+V((-.3+.2*k,.2,.75+.1*(k%2)))),.05)
    lathe('Bracer','R',tuple(el.lerp(wl,.45)),tuple(el.lerp(wl,.85)),[(0,.25),(1,.22)],IRON,12)
    fist(wl,.2,SKIN,V((.3,-1,0)).normalized())
    for k in range(3): ring('Chain wrap',tuple(el.lerp(wl,.62+.12*k)),.23,0,IRON,.03,10)
    # rime still clinging: ice crusted up the left thigh, frost on both shoulders and the back
    rock('Thigh ice',(-.68,-.2,1.25),(.33,.32,.4),ICE,(0,.3,0),91,.1)
    for k in range(3): shard('Thigh shard',(-.75,-.35+.1*k,1.3+.1*k),(-1.05,-.5+.15*k,1.75+.15*k),.07)
    for p_,s_ in[((.95,-.25,3.4),(.22,.2,.1)),((-.4,.55,3.5),(.3,.2,.1)),((1.35,.05,3.0),(.14,.1,.16)),((-1.3,-.55,2.7),(.12,.14,.1))]: lb('Frostbite',p_,s_,ICE,(0,0,0),12,7)
    os.environ.setdefault('Q','.66')
    G=[(tuple(hc+V((0,-.45,.05))),4,(.3,.9,1)),((0,-1.4,1.3),30,(.4,.75,1))]
    finish3(KEY,H,G,G)

# =====================================================================================================
def keg(name,a,b,r,m=WOOD,hoops=3):
    a,b=V(a),V(b); lathe(name,'R',tuple(a),tuple(b),[(0,r*.82),(.15,r*.93),(.5,r),(.85,r*.93),(1,r*.82)],m,14)
    for t in([.12,.88] if hoops==2 else [.12,.5,.88]):
        p=a.lerp(b,t); d=(b-a).normalized()*.025; rr=r*(.93 if t!=.5 else 1.0)+.012
        lathe(name+' hoop','R',tuple(p-d),tuple(p+d),[(0,rr),(1,rr)],IRON,14)
    lathe(name+' lid','R',tuple(b),tuple(b+(b-a).normalized()*.01),[(0,r*.8),(1,r*.75)],DEADWOOD,14)
def sack(p,s,m=CLOTH,seed=0):
    p=V(p); lb('Powder bag',tuple(p),(s,s*.85,s*1.1),m,(0,0,seed),10,7)
    lathe('Bag neck','R',tuple(p+V((0,0,s*.9))),tuple(p+V((0,0,s*1.35))),[(0,s*.32),(.5,s*.2),(1,s*.35)],m,8)
    ring('Bag tie',tuple(p),s*.28,s*1.08,STRING,s*.08,8)
if KEY=='foreman':
    H=4.4; KEYC=(1,.8,.6); WARMC=(1,.5,.25); COLDC=(.45,.6,.9)
    q=random.Random(5)
    # ---- a stretch of mine rail to his left, an ore cart on it
    RX=-2.4
    for x in(-.42,.42): bx('Rail',(RX+x,.2,.07),(.07,4.6,.09),IRON,(0,0,0),.01)
    for i in range(9): bx('Sleeper',(RX+q.uniform(-.04,.04),-1.9+.52*i,.03),(1.15,.2,.06),WOOD,(0,0,q.uniform(-.08,.08)),.015)
    bx('Rail stop',(RX,2.45,.25),(1.1,.22,.22),WOOD,(0,0,0),.02); bx('Rail stop post',(RX-.45,2.55,.3),(.14,.14,.6),WOOD); bx('Rail stop post',(RX+.45,2.55,.3),(.14,.14,.6),WOOD)
    cy=1.35
    for x in(-.47,.47):
        for y in(-.42,.42):
            lathe('Cart wheel','R',(RX+x*1.05,cy+y,.22),(RX+x*1.2,cy+y,.22),[(0,.21),(1,.21)],IRON,12)
    bx('Cart bed',(RX,cy,.42),(.9,1.25,.12),IRON)
    prism('Cart side',[(-.65,0),(.65,0),(.78,.62),(-.78,.62)],.06,WOOD,(0,1,0),(0,0,1),(RX-.5,cy,.42)).rotation_euler=(0,0,0)
    prism('Cart side',[(-.62,0),(.62,0),(.75,.62),(-.75,.62)],.06,WOOD,(0,1,0),(0,0,1),(RX+.5,cy,.42))
    for x_ in(-.5,.5): prism('Cart side',[(-.47,0),(.47,0),(.58,.62),(-.58,.62)],.06,WOOD,(1,0,0),(0,0,1),(RX,cy+x_*1.3,.42))
    for x_ in(-.55,.55):
        for y_ in(-.7,.7): bx('Cart corner',(RX+x_*1.0,cy+y_,.75),(.08,.08,.7),IRON,(R(8*(1 if y_>0 else -1)),R(-8*(1 if x_>0 else -1)),0),.01)
    for y_ in(-.3,.3): tb('Cart band',[(RX-.6,cy+y_,1.02),(RX+.6,cy+y_,1.02)],.025,RUST)
    for i in range(9): rock('Ore',(RX+q.uniform(-.45,.45),cy+q.uniform(-.55,.55),1.05+q.uniform(0,.2)),(q.uniform(.16,.26),)*3,STONE,(0,0,0),100+i)
    for i in range(4): rock('Gold seam',(RX+q.uniform(-.35,.35),cy+q.uniform(-.45,.45),1.2+q.uniform(0,.12)),(.1,.09,.08),BRASS,(0,0,0),120+i,.1,1,4)
    for i in range(6): rock('Spilled ore',(RX+.9+q.uniform(-.3,.6),cy+q.uniform(-1.6,.8),.08),(q.uniform(.08,.15),)*3,STONE,(0,0,0),130+i,.1,1,4)
    # ---- legs: short, thick, bowed, in iron-capped boots
    for x,knee,ank in((-1,(-.8,-.25,.8),(-.82,-.2,.18)),(1,(.82,.05,.82),(.86,.2,.18))):
        hip=(.55*x,.1,1.45); limb('Thigh',hip,knee,.36,.3,CLOTH,12); limb('Shin',knee,ank,.3,.26,CLOTH,12)
        lb('Knee pad',tuple(V(knee)+V((0,-.18,0))),(.26,.16,.24),LEATHER)
        lb('Boot',(ank[0],ank[1]-.12,.16),(.32,.44,.18),LEATHER); lb('Toe cap',(ank[0],ank[1]-.38,.14),(.26,.18,.13),IRON)
        lathe('Boot cuff','R',(ank[0],ank[1],.3),(ank[0],ank[1],.5),[(0,.31),(1,.33)],LEATHER,12)
        for k in range(3): ring('Leg wrap',tuple(V(knee).lerp(V(hip),.25+.22*k)),.33,0,LEATHER,.025,10)
    # ---- body: a vast gut and a hunched slab of a back
    lb('Pelvis',(0,.1,1.5),(.72,.52,.4),CLOTH)
    lb('Gut',(0,-.3,1.95),(.88,.78,.68),SKIN); lb('Chest',(0,-.2,2.6),(1.02,.68,.56),SKIN,(R(25),0,0)); lb('Hump',(0,.35,2.98),(.98,.72,.62),SKIN,(R(20),0,0))
    for x in(-1,1): lb('Trap',(.5*x,.05,3.3),(.45,.4,.26),SKIN)
    lb('Navel',(.05,-1.06,1.85),(.06,.03,.05),HOLE,seg=8,rings=5)
    for p_,s_ in[((.45,-.85,2.5),(.2,.08,.16)),((-.3,-.98,1.7),(.25,.09,.15)),((-.6,.4,3.2),(.3,.2,.12)),((.7,-.55,2.85),(.15,.1,.12))]: lb('Soot',p_,s_,DIRT,(0,0,0),12,7)
    for a1,b1 in[((-.5,-.9,2.4),(-.1,-1.02,2.1)),((.2,-.95,2.6),(.55,-.75,2.3))]: tb('Scar',[a1,b1],.022,ROBE)
    # heavy belt, a leather apron, and the charges
    tb('Belt',[(math.sin(i/14*math.tau)*.84,.05-math.cos(i/14*math.tau)*.74,1.55+.06*math.cos(i/14*math.tau)) for i in range(14)],.08,LEATHER,cyc=True)
    bx('Buckle',(0,-.75,1.49),(.26,.08,.2),IRON,(R(-10),0,0),.02)
    rg('Apron',(0,-.82,1.55),.95,1.05,LEATHER,7,(R(-6),0,0),6,6,.25,.02)
    for x in(-.35,.35): bx('Apron rivet',(x,-.86,1.48),(.05,.03,.05),BRASS,bevel=.01)
    rg('Back flap',(0,.62,1.55),.9,.85,LEATHER,8,(0,0,math.pi),5,5,.2)
    bpts=[(-.92,-.35,3.15),(-.55,-.82,2.85),(-.05,-1.02,2.4),(.45,-1.0,2.0),(.82,-.62,1.7)]
    tb('Bandolier',bpts,.07,LEATHER)
    tb('Bandolier',[(-.92,-.35,3.15),(-.7,.45,3.2),(.1,.85,2.4),(.82,.4,1.75)],.07,LEATHER)
    for i,t in enumerate([.12,.3,.48,.66,.84]):
        k=int(t*4); u=t*4-k; p=V(bpts[k]).lerp(V(bpts[min(k+1,4)]),u)+V((0,-.12,-.05))
        sack(tuple(p),.12,CLOTH if i%2 else LEATHER,i)
        tb('Fuse',[tuple(p+V((0,0,.17))),tuple(p+V((.06,-.05,.24))),tuple(p+V((.1,-.08,.18)))],.01,STRING)
    for x in(-.6,.6): keg('Belt keg',(x*1.08,-.42,1.25),(x*1.08,-.42,1.65),.17,WOOD,2)
    for x in(-.25,.3): sack((x,.7,1.45),.13,CLOTH,int(x*10))
    # ---- kegs and a coil of rope strapped to his hump
    keg('Back keg',(-.62,.92,3.2),(.62,.92,3.2),.32)
    keg('Back keg',(-.5,1.05,2.6),(.5,1.05,2.6),.27)
    for x in(-.3,.3): tb('Keg strap',[(x,.2,3.55),(x,.95,3.58),(x,1.32,3.0),(x,1.3,2.45),(x,.75,2.2)],.035,LEATHER)
    bpy.ops.mesh.primitive_torus_add(major_segments=20,minor_segments=6,major_radius=.34,minor_radius=.07); o=bpy.context.object; o.location=(.0,.62,3.62); o.rotation_euler=(R(-25),0,0); o['keep']=1; put(o,'Rope coil','R',THATCH)
    bpy.ops.mesh.primitive_torus_add(major_segments=20,minor_segments=6,major_radius=.3,minor_radius=.06); o=bpy.context.object; o.location=(.0,.62,3.72); o.rotation_euler=(R(-25),0,0); o['keep']=1; put(o,'Rope coil','R',THATCH)
    # ---- head: small, low and forward, tusked underbite, leather cap with the lamp
    hc=V((0,-.95,3.0))
    lb('Neck',(0,-.55,3.05),(.38,.35,.3),SKIN)
    lb('Head',tuple(hc),(.27,.27,.27),SKIN); lb('Jaw',tuple(hc+V((0,-.1,-.16))),(.3,.24,.15),SKIN)
    lb('Brow',tuple(hc+V((0,-.2,.06))),(.25,.09,.07),SKIN,(R(-10),0,0))
    for x in(-1,1):
        lb('Socket',tuple(hc+V((.1*x,-.22,-.01))),(.06,.035,.04),HOLE,seg=10,rings=6); lb('Eye',tuple(hc+V((.1*x,-.245,-.01))),(.022,.012,.018),EYE,seg=8,rings=5)
        cone('Tusk',tuple(hc+V((.13*x,-.28,-.22))),tuple(hc+V((.19*x,-.38,.08))),.055,BONE,6)
        lb('Ear',tuple(hc+V((.27*x,.02,.0))),(.05,.1,.12),SKIN,(0,0,R(20*x)),8,5)
    lb('Nose',tuple(hc+V((0,-.29,-.06))),(.08,.07,.07),SKIN,seg=10,rings=6)
    lb('Mouth',tuple(hc+V((0,-.31,-.2))),(.14,.03,.025),HOLE,seg=8,rings=5)
    shell('Cap',tuple(hc+V((0,.02,.06))),(.3,.3,.27),LEATHER,lambda v:v.z<.05,.03,16,10)
    ring('Cap rim',tuple(hc+V((0,.02,0))),.3,.08,IRON,.03,14)
    lc=hc+V((0,-.3,.2)); ld=V((0,-1,.12)).normalized()
    lathe('Lamp body','R',tuple(lc-ld*.12),tuple(lc+ld*.06),[(0,.07),(.6,.1),(1,.13)],BRASS,12)
    lathe('Lamp lens','R',tuple(lc+ld*.06),tuple(lc+ld*.075),[(0,.11),(1,.1)],FLAME,12)
    lathe('Lamp chimney','R',tuple(lc+V((0,.03,.08))),tuple(lc+V((0,.05,.24))),[(0,.035),(1,.025)],BRASS,8)
    # ---- right arm: the great pick shouldered, head up behind him
    sh=V((1.12,-.1,3.0)); el=V((1.6,-.35,2.25)); wr=V((1.3,-.95,2.55))
    lb('Shoulder',tuple(sh),(.5,.46,.44),SKIN); arm(sh,el,wr,.36,.26,SKIN)
    lathe('Gauntlet','R',tuple(el.lerp(wr,.45)),tuple(el.lerp(wr,.92)),[(0,.3),(1,.27)],IRON,12)
    for k in range(3): ring('Gauntlet band',tuple(el.lerp(wr,.5+.15*k)),.31,0,RUST,.02,12)
    for k,(dz,sx) in enumerate([(.42,.55),(.28,.6),(.12,.62)]):
        prism('Shoulder plate',[(-sx*.8,-.3),(sx*.8,-.3),(sx,.0),(sx*.8,.3),(-sx*.8,.3),(-sx,0)],.05,IRON if k!=1 else RUST,(0,1,0),(1,0,-.55),tuple(sh+V((-.05+.2*k,0,dz+.05))),.015)
    for k in range(3): lb('Plate rivet',tuple(sh+V((.05+.2*k,-.35,.5-.14*k))),(.04,.04,.03),BRASS,seg=8,rings=5)
    fist(wr,.24,SKIN,V((-.3,-1,0)).normalized())
    for p_,s_ in[((1.5,-.2,2.6),(.18,.2,.15)),((-1.55,-.3,2.6),(.2,.16,.15)),((-1.0,-.05,3.4),(.25,.2,.08)),((.6,.3,3.45),(.3,.25,.1)),((.2,-.6,3.05),(.2,.15,.06))]: lb('Soot',p_,s_,DIRT,(0,0,0),12,7)
    B0=V((1.36,-1.35,2.25)); B1=V((1.1,1.05,4.15)); bd=(B1-B0).normalized()
    lathe('Pick haft','R',tuple(B0),tuple(B1),[(0,.075),(.5,.07),(1,.085)],WOOD,8)
    for t in(.03,.09): lathe('Haft band','R',tuple(B0.lerp(B1,t)),tuple(B0.lerp(B1,t+.03)),[(0,.09),(1,.09)],IRON,8)
    pp=(bd.cross(V((0,0,1))).normalized()+V((0,0,.25))).normalized()
    if pp.x<0: pp=-pp
    pc=B1-bd*.12
    lathe('Pick spike','R',tuple(pc),tuple(pc+pp*1.3-bd*.3),[(0,.17),(.3,.14),(.75,.08),(1,0)],IRON,8)
    lathe('Pick chisel','R',tuple(pc),tuple(pc-pp*1.05-bd*.25),[(0,.17),(.4,.13),(.85,.1),(1,.08)],IRON,6,.45)
    bx('Pick eye',tuple(pc),(.24,.24,.32),RUST,bd.to_track_quat('Z','Y').to_euler(),.03)
    for i in range(3): lb('Pick wedge',tuple(pc+bd*.17+pp*(.06*(i-1))),(.04,.04,.03),IRON,seg=8,rings=5)
    # ---- left arm: holding out a powder keg, fuse burning
    sh=V((-1.12,-.1,3.0)); el=V((-1.65,-.45,2.3)); wr=V((-1.45,-1.25,2.45))
    lb('Shoulder',tuple(sh),(.5,.46,.44),SKIN); arm(sh,el,wr,.36,.26,SKIN)
    shell('Shoulder pad',tuple(sh+V((-.05,0,.08))),(.56,.52,.46),LEATHER,lambda v:v.z<-.05,.04,16,10)
    for k in range(5): a=k/4*2.6-1.3; lb('Pad stud',tuple(sh+V((-.05+math.sin(a)*.38,math.cos(a)*.0-.0+.1*math.sin(a*2),.4+.1*math.cos(a)))),(.05,.05,.04),IRON,seg=8,rings=5)
    lathe('Wrist wrap','R',tuple(el.lerp(wr,.6)),tuple(el.lerp(wr,.9)),[(0,.29),(1,.27)],LEATHER,12)
    kc=V((-1.15,-1.62,2.38))
    keg('Powder keg',tuple(kc-V((0,0,.38))),tuple(kc+V((0,0,.38))),.3)
    fist(wr+V((-.02,0,.05)),.24,SKIN,V((1,-.3,0)).normalized())
    ft=kc+V((.0,.05,.38))
    tb('Lit fuse',[tuple(ft),tuple(ft+V((.05,-.04,.15))),tuple(ft+V((.15,-.1,.22))),tuple(ft+V((.22,-.12,.15)))],.018,STRING)
    sp=ft+V((.24,-.13,.14)); ico('Spark',tuple(sp),.06,FLAME,1)
    for i in range(5): a=i/5*math.tau; cone('Spark ray',tuple(sp),tuple(sp+V((math.cos(a)*.15,math.sin(a)*.1,.08+.05*math.sin(a*2)))),.018,FLAME,4)
    bx('Keg mark',tuple(kc+V((0,-.31,0))),(.18,.02,.18),HOLE,(0,0,0),.005)
    os.environ.setdefault('Q','.8')
    lamp=lc+ld*.35
    G=[(tuple(lamp),45,(1,.7,.35)),(tuple(sp+V((0,-.1,.05))),30,(1,.5,.15)),((RX+.4,cy-1.0,1.6),8,(1,.6,.3))]
    finish3(KEY,H,G,G)

# =====================================================================================================
def tuft(p,d,s,q,m=PINE,n=5):
    """a pine needle tuft: a fan of thin cones around direction d"""
    p=V(p); d=V(d).normalized(); t1=d.orthogonal().normalized(); t2=d.cross(t1)
    d=(d+V((0,0,.8))).normalized()
    for k,(rr,hh) in enumerate([(.42,.5),(.32,.45),(.2,.4)]):
        b0=p+d*s*(.12+.28*k); lathe('Pine tier','R',tuple(b0),tuple(b0+d*s*hh),[(0,s*rr*.35),(.15,s*rr),(1,0)],m,7)
def branch(p,d,l,r,depth,q,m=BARK,side=V((1,0,0))):
    p=V(p); d=V(d).normalized(); pts=[p]; cur=p.copy(); dd=d.copy()
    for i in range(4):
        dd=(dd+V((q.uniform(-.35,.35),q.uniform(-.35,.35),q.uniform(-.2,.3)))).normalized(); cur=cur+dd*l/4; pts.append(cur.copy())
    tb('Antler branch',[tuple(x) for x in pts],r,m,[1,.85,.7,.5,.3])
    if depth>0:
        for k,i in enumerate((2,3) if depth>1 else (2,)):
            nd=(dd+side*q.uniform(.3,.8)+V((0,q.uniform(-.6,.1),q.uniform(.3,.8)))).normalized()
            if k%2: nd=(dd+V((0,-.9,.5))+side*.2).normalized()
            branch(pts[i],nd,l*.55,r*.6,depth-1,q,m,side)
    tuft(pts[-1],dd,.32 if depth<2 else .4,q)
    if q.random()<.6: tuft(pts[2],dd+V((0,0,.5)),.25,q)
    if q.random()<.4: lb('Antler moss',tuple(pts[1]),(r*2.2,r*2.2,r*1.6),MOSS,(0,0,q.uniform(0,3)),8,5)
if KEY=='hollow_stag':
    H=4.4; KEYC=(.75,.85,.7); WARMC=(.4,.65,.45); COLDC=(.4,.7,.85)
    q=random.Random(17)
    # ---- ground: torn-up earth and needles under the hooves
    for i in range(6):
        a=q.uniform(0,math.tau); d=q.uniform(1.2,2.0); p=V((math.cos(a)*d*.8,math.sin(a)*d*1.2-.2,.0))
        tb('Fallen branch',[tuple(p),tuple(p+V((math.cos(a+1.4)*.35,math.sin(a+1.4)*.35,.03))),tuple(p+V((math.cos(a+1.6)*.7,math.sin(a+1.6)*.7,.02)))],.03,DEADWOOD,[1,.8,.4])
        lathe('Pine cone','R',tuple(p+V((.2,.1,.05))),tuple(p+V((.32,.1,.08))),[(0,.04),(.5,.05),(1,.01)],BARK,6)
    for p in((-.55,-2.0,.05),(.6,-1.85,.05),(-.2,-2.3,.06)): ico('Clod',p,(.13,.11,.08),DIRT,1)
    # ---- legs: long, thin, rotted to the bone at the joints
    hoofs=[]
    for x,pts in((-1,[(-.48,-1.0,2.55),(-.52,-1.05,1.75),(-.5,-1.45,.92),(-.5,-1.62,.22),(-.5,-1.72,.1)]),
                 (1,[(.48,-1.0,2.55),(.5,-.8,1.7),(.5,-.95,.88),(.5,-.85,.2),(.5,-.95,.1)]),
                 (-1,[(-.46,1.4,2.6),(-.52,1.05,1.8),(-.5,1.75,1.0),(-.5,1.6,.22),(-.5,1.5,.1)]),
                 (1,[(.46,1.4,2.6),(.52,1.15,1.8),(.5,1.95,1.05),(.5,1.95,.22),(.5,1.85,.1)])):
        P=[V(p) for p in pts]
        limb('Upper leg',tuple(P[0]),tuple(P[1]),.2,.12,DEADWOOD,10)
        limb('Lower leg',tuple(P[1]),tuple(P[2]),.12,.08,DEADWOOD,8)
        limb('Cannon',tuple(P[2]),tuple(P[3]),.065,.055,BONE,8)
        lb('Joint',tuple(P[1]),(.12,.12,.12),BONE,seg=10,rings=6); lb('Joint',tuple(P[2]),(.085,.085,.09),BONE,seg=10,rings=6)
        lb('Fetlock',tuple(P[3]),(.08,.09,.08),DEADWOOD,seg=10,rings=6)
        for s_ in(-1,1): cone('Hoof',(P[3].x+.045*s_,P[3].y+.02,.14),(P[4].x+.05*s_,P[4].y-.18,.0),.06,OBSIDIAN,6)
        rg('Leg hide',tuple(P[1].lerp(P[2],.1)),.18,.45,LEATHER,int(P[0].y*10+x*3),(0,0,R(90*x)),2,4,.3)
    # ---- the body: a spine like a ridge-beam, hide stretched only over shoulders and haunches
    for i in range(16):
        t=i/15; y=-1.15+2.85*t; z=3.25-.25*t+.15*math.sin(t*math.pi)
        lb('Vertebra',(0,y,z),(.1,.09,.08),BONE,seg=8,rings=5)
        h=.45*(1-t)**1.5+.08
        cone('Spine process',(0,y,z),(0,y+.06,z+h),.04,BONE,5)
    lb('Withers',(0,-.95,2.95),(.36,.45,.38),DEADWOOD)
    for x in(-1,1): lb('Shoulder blade',(.33*x,-.95,2.75),(.17,.4,.45),DEADWOOD,(R(-15),0,0))
    lb('Haunch',(0,1.35,2.75),(.48,.6,.45),DEADWOOD)
    for x in(-1,1): lb('Thigh',(.34*x,1.4,2.55),(.19,.45,.5),DEADWOOD,(R(10),0,0))
    lb('Rump bone',(0,1.75,2.9),(.22,.2,.15),BONE)
    cone('Tail',(0,1.9,2.85),(0,2.2,2.55),.09,DEADWOOD,6)
    # ribs: bare hoops, the chest hollow and empty
    for i in range(9):
        y=-.75+.2*i; sz=1-.25*abs(i-3)/5
        for x in(-1,1):
            tb('Rib',[(.06*x,y,3.15-.02*i),(.48*x*sz,y+.08,2.95),(.6*x*sz,y+.15,2.45),(.45*x*sz,y+.22,1.95),(.12*x,y+.25,1.75+.05*i)],.038,BONE,[1.2,1,.9,.75,.5])
    tb('Sternum',[(0,-.95,2.0),(0,-.6,1.72),(0,-.1,1.7),(0,.3,1.78)],.05,BONE,[1.2,1,.8,.4])
    # torn hide hanging off the ribs in strips, moss growing on the back
    for i,(p,w,l,a) in enumerate([((.5,-.55,2.9),.45,.85,90),((-.52,-.4,2.95),.4,.7,-90),((.55,.65,2.9),.4,1.0,90),((-.55,.8,2.85),.45,.7,-90),((-.5,.2,3.0),.25,.5,-90)]):
        rg('Hide strip',p,w*.8,l*1.45,DEADWOOD,20+i,(0,0,R(a)),4,6,.35,.04)
    for i in range(7):
        t=q.uniform(0,1); y=-1.0+2.7*t; lb('Back moss',(q.uniform(-.25,.25),y,3.2-.25*t+.05),(q.uniform(.18,.3),q.uniform(.2,.35),.09),MOSS,(0,0,q.uniform(0,3)),10,6)
    for i in range(4): tuft((q.uniform(-.25,.25),-.6+.6*i,3.25),(q.uniform(-.5,.5),q.uniform(-.3,.3),1),.28,q)
    # inside the hollow chest: a cold green heart-light caught in roots
    lb('Heart wisp',(0,-.15,2.35),(.17,.17,.2),GHOST)
    for i in range(5):
        a=i/5*math.tau; tb('Heart root',[(math.cos(a)*.1,-.15+math.sin(a)*.1,2.4),(math.cos(a)*.3,-.1+math.sin(a)*.3,2.65),(math.cos(a)*.2,-.05+math.sin(a)*.4,3.05)],.03,BARK,[1,.8,.5])
    # ---- neck and head: long neck dropped low, skull thrust forward to charge
    limb('Neck',(0,-1.1,2.95),(0,-2.0,2.05),.26,.16,DEADWOOD,12)
    for i in range(6): t=i/5; p_=V((0,-1.15-.85*t,3.2-1.0*t)); cone('Neck spine',tuple(p_),tuple(p_+V((0,.1,.22-.1*t))),.05,BONE,5)
    for i in range(8):
        t=i/7; p=V((0,-1.2-.8*t,2.95-.9*t)); xs=(-1)**i*.12
        tb('Mane moss',[tuple(p+V((xs,0,0))),tuple(p+V((xs*1.4,-.05,-.3))),tuple(p+V((xs*1.2,.0,-.6-.15*(i%3))))],.035,MOSS,[1,.8,.4])
    hc=V((0,-2.2,1.85))
    lb('Cranium',tuple(hc),(.23,.28,.21),BONE,(R(-20),0,0))
    limb('Snout',tuple(hc+V((0,-.15,-.05))),tuple(hc+V((0,-.65,-.38))),.15,.08,BONE,10,flat=1)
    lb('Nose hole',tuple(hc+V((0,-.62,-.32))),(.05,.04,.04),HOLE,seg=8,rings=5)
    limb('Jaw',tuple(hc+V((0,-.05,-.18))),tuple(hc+V((0,-.55,-.52))),.08,.05,BONE,8)
    for k in range(4): cone('Tooth',tuple(hc+V((.04*(k-1.5),-.5,-.44))),tuple(hc+V((.04*(k-1.5),-.53,-.38))),.015,BONE,4)
    for x in(-1,1):
        lb('Socket',tuple(hc+V((.14*x,-.15,.03))),(.08,.07,.07),HOLE,seg=10,rings=6)
        lb('Eye',tuple(hc+V((.14*x,-.2,.03))),(.04,.025,.035),GHOST,seg=8,rings=5)
        rg('Ear hide',tuple(hc+V((.2*x,.08,.1))),.1,.3,LEATHER,40+x,(R(60),0,R(90*x)),2,3,.2)
        lb('Burr',tuple(hc+V((.12*x,-.02,.2))),(.08,.08,.07),BONE,seg=10,rings=6)
    rg('Face hide',tuple(hc+V((0,.08,.18))),.32,.4,DEADWOOD,44,(R(-60),0,math.pi),3,3,.2)
    # antlers: twisted pine boughs, pitched forward like a battering ram
    for x in(-1,1):
        qa=random.Random(50 if x>0 else 51)
        b0=hc+V((.12*x,-.05,.2))
        branch(tuple(b0),(.75*x,-.35,1),2.1,.09,2,qa,BARK,V((x,0,0)))
        branch(tuple(b0+V((0,-.05,.05))),(.4*x,-.9,.5),1.1,.06,1,qa,DEADWOOD,V((x,0,0)))
    os.environ.setdefault('Q','.85')
    G=[(tuple(hc+V((0,-.5,.05))),5,(.3,1,.55)),((0,-.15,2.35),18,(.3,1,.55)),((-1.2,-.2,2.4),6,(.3,1,.55))]
    finish3(KEY,H,G,G,yaw=-38,spin=-60)

# =====================================================================================================
def wrinkly(name,pts,r,m,n=14,amp=.12):
    """a bare neck: a tube of stacked rings, each a little fatter or thinner"""
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=3; c.resolution_u=8
    s_=c.splines.new('POLY'); P=[]
    for i in range(len(pts)-1):
        for k in range(n//(len(pts)-1)): P.append(V(pts[i]).lerp(V(pts[i+1]),k/(n//(len(pts)-1))))
    P.append(V(pts[-1])); s_.points.add(len(P)-1)
    for i,(pt,p) in enumerate(zip(s_.points,P)): pt.co=(*p,1); pt.radius=(1+amp*((-1)**i))*(1-.25*i/len(P))
    o=bpy.data.objects.new(name,c); col.objects.link(o); o.parent=J['R']; c.materials.append(m); return o
if KEY=='carrion_matron':
    H=4.9; KEYC=(1,.72,.5); WARMC=(1,.45,.2); COLDC=(.5,.6,.95)
    q=random.Random(23)
    # ---- the spire: a broken column of banded red rock, streaked white below the nest
    def spire(name,z0,z1,r0,r1,m,seed,seg=9):
        qq=random.Random(seed); prof=[]
        for k in range(11): t=k/10; prof.append((t,(r0+(r1-r0)*t)*qq.uniform(.88,1.08)))
        o=lathe(name,'R',(0,.1,z0),(qq.uniform(-.05,.05),.1+qq.uniform(-.05,.05),z1),prof,m,seg)
        for v in o.data.vertices: v.co.x+=qq.uniform(-.05,.05); v.co.y+=qq.uniform(-.05,.05)
        e=o.modifiers.new('Edges','EDGE_SPLIT'); e.split_angle=R(35); o['keep']=1; return o
    rock('Spire',(0,.1,1.15),(.92,.85,1.2),TILE,(0,0,.4),1,.06,3,10)
    rock('Spire',(.42,.5,.8),(.55,.5,.85),SAND,(0,0,1.3),2,.06,3,9)
    rock('Spire',(-.45,-.05,.65),(.55,.5,.7),TILE,(0,0,2.2),3,.06,3,9)
    rock('Spire',(.1,-.35,.45),(.6,.5,.5),SAND,(0,0,.9),4,.06,3,8)
    rock('Spire cap',(0,.1,2.2),(.95,.9,.24),TILE,(0,0,.2),5,.05,3,6)
    rock('Spire spur',(.75,.55,1.0),(.42,.38,.75),TILE,(0,.25,0),6)
    rock('Spire spur',(-.85,.35,.65),(.45,.45,.6),SAND,(0,-.3,0),7)
    rock('Fallen slab',(-.95,-.75,.15),(.5,.35,.18),TILE,(0,.2,.6),8)
    for i in range(10):
        a=q.uniform(0,math.tau); d=q.uniform(1.3,2.0); rock('Rubble',(math.cos(a)*d,math.sin(a)*d*.9+.1,.1),(q.uniform(.12,.25),)*3,TILE if i%2 else SAND,(0,0,a),10+i)
    for i in range(8):
        a=q.uniform(0,math.tau); d=q.uniform(1.1,1.9); p=V((math.cos(a)*d,math.sin(a)*d*.9+.1,.05))
        bone('Dropped bone','R',tuple(p),tuple(p+V((math.cos(a*3)*.35,math.sin(a*3)*.35,.02))),.025)
    skull((1.3,-.9,.1),1.2,HOLE,.6,pre='Dropped skull')
    # ---- the nest: a ring of sticks and long bones, eggs in the middle
    NZ=2.4
    for i in range(26):
        a=i/26*math.tau*1.9+q.uniform(-.2,.2); r1=q.uniform(.75,1.15); a2=a+q.uniform(.6,1.1)
        tb('Nest stick',[(math.cos(a)*r1,.1+math.sin(a)*r1,NZ+q.uniform(-.05,.18)),(math.cos((a+a2)/2)*(r1+.1),.1+math.sin((a+a2)/2)*(r1+.1),NZ+q.uniform(.05,.25)),(math.cos(a2)*r1,.1+math.sin(a2)*r1,NZ+q.uniform(-.05,.2))],q.uniform(.025,.04),DEADWOOD if i%3 else WOOD)
    for i in range(7):
        a=i/7*math.tau+.3; r1=1.0; p=V((math.cos(a)*r1,.1+math.sin(a)*r1,NZ+.12))
        bone('Nest bone','R',tuple(p),tuple(p+V((-math.sin(a)*.55,math.cos(a)*.5,.06))),.03)
    lb('Nest bed',(0,.1,NZ-.05),(.95,.9,.14),DIRT)
    for k,(x,y) in enumerate([(.62,.3),(.75,-.05),(.5,.6)]):
        lb('Egg',(x,y,NZ+.18),(.13,.13,.18),MARBLE,(R(15*(k-1)),R(20*(k-1)),0),12,8)
    lb('Egg crack',(.6,.18,NZ+.27),(.05,.03,.06),HOLE,seg=8,rings=5)
    skull((-.7,.3,NZ+.2),1.3,HOLE,.3,(0,-1,0),pre='Nest skull')
    # ---- legs: scaled shanks, talons hooked over the nest rim
    for x in(-1,1):
        kn=V((.38*x,-.3,3.05)); ft=V((.45*x,-.72,NZ+.12))
        lb('Thigh feathers',tuple(kn+V((0,.1,.12))),(.26,.3,.3),CLOTH)
        limb('Shank',tuple(kn),tuple(ft),.1,.08,SKIN,8)
        for k in range(4): ring('Scale ring',tuple(kn.lerp(ft,.3+.15*k)),.095,0,DEADWOOD,.015,8)
        for k,a in enumerate((-35,0,35,180)):
            d=V((math.sin(R(a))*1,-math.cos(R(a)),0)); l=.32 if a!=180 else .2
            tb('Toe',[tuple(ft),tuple(ft+d*l*.6+V((0,0,.03))),tuple(ft+d*l+V((0,0,-.08)))],.04,SKIN,[1,.8,.6])
            cone('Talon',tuple(ft+d*l+V((0,0,-.08))),tuple(ft+d*(l+.12)+V((0,0,-.22))),.035,OBSIDIAN,5)
    # ---- body: a great dark hunched bulk
    bc=V((0,.05,3.55))
    lb('Body',tuple(bc),(.62,.85,.7),CLOTH,(R(-25),0,0))
    lb('Breast',tuple(bc+V((0,-.45,-.2))),(.5,.4,.5),LEATHER,(R(-20),0,0))
    lb('Back',tuple(bc+V((0,.3,.25))),(.55,.6,.45),LEATHER,(R(-25),0,0))
    for row in range(4):
        for i in range(5):
            u=(i-2)/2; p=bc+V((u*.45*(1-.1*row),-.72+.1*row,.05-.25*row))
            feather('Breast feather',tuple(p),(u*.15,-.25,-1),(1,0,0),.42,.2,CLOTH if (row+i)%2 else LEATHER,.025,1,500+row*5+i)
    for row in range(4):
        for i in range(5):
            u=(i-2)/2; p=bc+V((u*.45,-.1+.28*row,.62-.15*row-.08*abs(u)))
            feather('Back feather',tuple(p),(u*.25,.75,-.5),(1,-u*.2,0),.55,.24,CLOTH if (row+i)%2 else LEATHER,.025,1,row*5+i)
    for i in range(7):
        u=(i-3)/3; feather('Tail',tuple(bc+V((u*.2,.65,-.25))),(u*.6,1,-.75),(1,-u*.4,0),1.0-.15*abs(u),.26,LEATHER,.03,1,40+i)
    # ruff of blood-red plumage at the base of the neck
    for i in range(16):
        a=i/16*math.tau; d=V((math.sin(a),-math.cos(a)*.9,0)); p=bc+V((0,-.4,.45))+d*.38
        feather('Ruff',tuple(p),tuple(d+V((0,0,-.35))),(math.cos(a),math.sin(a),0),.45,.2,FEATHER,.025,1,60+i)
    lb('Ruff core',tuple(bc+V((0,-.4,.45))),(.42,.38,.25),FEATHER)
    # ---- the bare wrinkled neck: up out of the ruff, then hooked forward and down
    n0=bc+V((0,-.45,.45)); n1=bc+V((0,-.7,1.1)); n2=bc+V((0,-1.1,1.3)); hc=bc+V((0,-1.38,1.02))
    wrinkly('Neck',[tuple(n0),tuple(n1),tuple(n2),tuple(hc+V((0,.1,.06)))],.15,SKIN,21,.16)
    # bone ornaments: rings through the neck skin, a string of finger bones and a small skull
    for t in(.3,.5): p=n0.lerp(n1,t*1.6) if t<.5 else n1.lerp(n2,.3); lathe('Neck ring','R',tuple(p+V((0,0,-.03))),tuple(p+V((0,0,.03))),[(0,.17),(1,.17)],BONE,12)
    nk=[tuple(bc+V((math.sin(a)*.46,-.4-math.cos(a)*.42,.35+.05*math.cos(a)))) for a in [i/12*math.tau for i in range(12)]]
    tb('Charm string',nk,.015,STRING,cyc=True)
    for i in range(0,12,2):
        if 3<i<9: continue
        p=V(nk[i]); bone('Charm bone','R',tuple(p),tuple(p+V((0,-.05,-.22))),.015)
    skull(tuple(V(nk[0])+V((0,-.08,-.2))),.9,HOLE,.4,pre='Charm skull')
    # head: bald, wrinkled, a heavy hooked beak
    _h0=len(bpy.data.objects)
    lb('Head',tuple(hc),(.17,.22,.16),SKIN,(R(-25),0,0))
    lb('Brow',tuple(hc+V((0,-.08,.1))),(.15,.12,.05),SKIN,(R(-25),0,0))
    for x in(-1,1):
        lb('Socket',tuple(hc+V((.11*x,-.1,.05))),(.04,.04,.035),HOLE,seg=8,rings=5)
        lb('Eye',tuple(hc+V((.125*x,-.115,.05))),(.022,.02,.02),EYE,seg=8,rings=5)
    lb('Wattle',tuple(hc+V((0,-.02,-.16))),(.1,.12,.1),ROBE)
    lb('Wattle',tuple(hc+V((0,.04,-.27))),(.07,.08,.08),ROBE,seg=10,rings=6)
    b0=hc+V((0,-.18,-.02))
    lathe('Beak','R',tuple(b0),tuple(b0+V((0,-.3,-.04))),[(0,.1),(.4,.085),(1,.06)],BONE,10,.8)
    tb('Beak hook',[tuple(b0+V((0,-.28,-.03))),tuple(b0+V((0,-.4,-.06))),tuple(b0+V((0,-.42,-.18))),tuple(b0+V((0,-.36,-.26)))],.055,BONE,[1,.85,.55,.15])
    cone('Beak tip',tuple(b0+V((0,-.41,-.14))),tuple(b0+V((0,-.37,-.28))),.035,OBSIDIAN,6)
    lb('Nostril',tuple(b0+V((0,-.15,.07))),(.06,.04,.025),HOLE,seg=8,rings=5)
    lathe('Lower beak','R',tuple(b0+V((0,0,-.07))),tuple(b0+V((0,-.26,-.12))),[(0,.07),(1,.035)],BONE,8,.8)
    for o in list(bpy.data.objects)[_h0:]:
        if o.type=='MESH': o.location=hc+(o.location-hc)*1.5; o.scale=o.scale*1.5
        else: o.location=hc+(o.location-hc)*1.5; o.scale=o.scale*1.5
    # ---- wings: half raised, mantling over the nest, ragged at the tips
    for x in(-1,1):
        S=bc+V((.48*x,.0,.35)); E=bc+V((1.05*x,.3,.75)); W=bc+V((1.55*x,.05,1.1)); T=bc+V((2.0*x,-.25,.75))
        tb('Wing arm',[tuple(S),tuple(E),tuple(W),tuple(T)],.1,LEATHER,[1.4,1.1,.8,.4])
        side=lambda a,b:(V(b)-V(a)).normalized()
        for i in range(10):
            t=i/9; p=S.lerp(E,t*2) if t<.5 else E.lerp(W,(t-.5)*2); sd=side(S,E) if t<.5 else side(E,W)
            feather('Secondary',tuple(p),(.12*x,.45,-1),tuple(sd),1.05+.35*t,.26,CLOTH if i%2 else LEATHER,.03,i%3==0,100+i+50*x)
        for i in range(8):
            t=i/7; p=W.lerp(T,t*.9); a=R(-62+11*i)
            d=V((math.cos(a)*x,-.15-.05*i,math.sin(a))); 
            if i==5 and x>0: continue   # a missing primary, the ragged gap
            feather('Primary',tuple(p),tuple(d),tuple(V((0,1,0)).cross(d).normalized()*x if False else side(W,T)),1.25+.25*math.sin(t*3),.24,LEATHER,.03,1,200+i+50*x)
        for i in range(7):
            t=i/6; p=S.lerp(E,t*2) if t<.5 else E.lerp(W,(t-.5)*2); sd=side(S,E) if t<.5 else side(E,W)
            feather('Covert',tuple(p+V((0,-.04,.06))),(.1*x,.3,-1),tuple(sd),.5,.22,LEATHER if i%2 else CLOTH,.03,1,300+i+50*x)
    os.environ.setdefault('Q','.8')
    G=[(tuple(hc+V((0,-.4,.1))),5,(1,.25,.05)),((0,-1.6,1.2),12,(1,.5,.2))]
    finish3(KEY,H,G,G,tz=.55)
