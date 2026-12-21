# archer and ghoul for the game, built from the archer file
import sys,re
WHICH=sys.argv[-1]
exec(open('/home/claude/art/archer.py').read())
kit=open('/home/claude/v3/kit.py').read(); exec(kit[kit.index("NAMES=["):kit.index("PAL={")]); exec(kit[kit.index("def export("):])
import os
for n in('BONE','IRON','LEATHER','CLOTH','WOOD','STRING','HOLE','EYE','FEATHER'): globals()[n].name=n
def drop(*names):
    for o in list(bpy.data.objects):
        if o.type!='EMPTY' and any(o.name.startswith(n) for n in names):
            if o in CLOTHS: CLOTHS.remove(o)
            bpy.data.objects.remove(o)
sock=[o for o in bpy.data.objects if o.name.startswith(('Skull','Hood'))]
for o in sock: o['keep']=.45
def idle(t):
    base(); J['Root'].rotation_euler=(0,0,0); w=t*math.tau; s=math.sin(w); J['Hips'].location=(.015,-.01,.835+.006*s); rot('Hips',7,0,8); rot('Spine',8+s,0,-4); rot('Chest',13+1.6*s,0,-4); rot('Neck',-9); rot('Head',-13-1.5*s,4,6)
    rot('Shoulder.L',-12+s,-16,-8); rot('Elbow.L',-34); rot('Wrist.L',-20,0,68); rot('Shoulder.R',4-s,14,6); rot('Elbow.R',-38); upd(); leg('L',.10,-.09,0,0,8); leg('R',.11,.13,0,6,-22); cloth(w,.25,(9,0,-5,6)); return 0
if WHICH=='archer':
    E1=joint('String a',None,(0,0,0));E2=joint('String b',None,(0,0,0))
    for m_,e_ in((S1,E1),(S2,E2)): m_.parent=e_; m_.matrix_parent_inverse=Matrix(); m_.location=(0,0,0); m_.rotation_mode='XYZ'; m_.rotation_euler=(0,0,0); m_.scale=(1,1,1)
    S1,S2=E1,E2; bones=list(J.values())
    def clip(f,arrow): return lambda t:(J['Root'].__setattr__('rotation_euler',(0,0,0)),string(f(t),arrow and .2<t<=LOOSE))
    clips=[('idle',16,True,clip(idle,0)),('run',32,True,clip(walk,0)),('act',48,False,clip(shoot,1))]
    for e_ in(E1,E2): e_.rotation_mode='QUATERNION'
else:
    drop('Bow','String','Quiver','Arrow','Feather','Grip','Shaft','Fletching','Cape','Hood','Mantle','Shoulder plate','Bracer','Wrap'); S1=S2=A_=None
    for n in('Nocked arrow','Quiver','Cape top'): bpy.data.objects.remove(J.pop(n))
    # claws, a heavier jaw, a rusty collar with a chain, torn rags
    for q,x in(('L',1),('R',-1)):
        for i in range(4): lathe('Claw','Wrist.'+q,((i-1.5)*.02,-.035,-.085),((i-1.5)*.032,-.085,-.20),[(0,.012),(.3,.0125),(.7,.007),(1,.001)],BONE,6)
    for i in range(5): lathe('Spike','Chest',(0,.085,.02+i*.06),(0,.17+.02*(i%2),.05+i*.062),[(0,.022),(.5,.012),(1,.002)],BONE,6)
    tube('Collar','Neck',[(0,-.085,-.03),(.085,0,-.02),(0,.08,.0),(-.085,0,-.02)],.018,IRON,True)
    for i in range(6): tube('Chain','Chest',[(.02*(i%2),-.17+.002*i,.27-i*.045),(.018-.02*(i%2)+.015,-.175,.25-i*.045),(.02*(i%2),-.17,.225-i*.045),(-.015,-.175,.25-i*.045)],.006,IRON,True)
    rag('Sash','Chest',(.07,-.135,.27),.12,.40,CLOTH,.03,21,6,8)
    bones=list(J.values())
    def gw(amp): J['Cloth front'].rotation_euler=(R(-8-amp),0,0); J['Cloth back'].rotation_euler=(R(10+amp),0,0)
    _cloth=cloth
    def cloth(w,amp,sw):
        for i,o in enumerate(CLOTHS): k=o.data.shape_keys.key_blocks; k['Wave a'].value=amp*math.cos(w-i*.8); k['Wave b'].value=amp*math.sin(w-i*.8)
        J['Cloth front'].rotation_euler=(R(sw[2]),0,0); J['Cloth back'].rotation_euler=(R(sw[3]),0,0)
    def arms(a,b,e1,e2,sp=14): rot('Shoulder.L',a,-sp,-8); rot('Shoulder.R',b,sp,8); rot('Elbow.L',e1); rot('Elbow.R',e2); rot('Wrist.L',-12); rot('Wrist.R',-12)
    def gidle(t): idle(t); s=math.sin(t*math.tau); rot('Chest',24+2*s); rot('Head',-26-2*s,5,8); arms(-6+2*s,0-2*s,-30,-36)
    def grun(t): walk(t); a=math.cos(t*math.tau-.25); rot('Chest',24,0,-11*math.cos(t*math.tau)); rot('Head',-24,0,5*math.cos(t*math.tau)); arms(-58-20*a,-58+20*a,-38-8*a,-38+8*a)
    def slash(t): # up .36, strike .5
        idle(.0); u=seg(t,0,.36)*(1-seg(t,.40,.52)); h=seg(t,.38,.52)*(1-seg(t,.68,1)); J['Hips'].location=(0,mix(-.01,.05,u)-.16*h,.835-.05*u-.05*h); rot('Hips',7-8*u+10*h,0,8-16*u+10*h); rot('Spine',8-14*u+12*h,0,-4); rot('Chest',24-34*u+24*h,0,-14*u+12*h); rot('Head',-26+22*u-14*h,0,8); arms(-6-150*u-70*h,-150*u-62*h,-30-20*u+14*h,-36-16*u+20*h,14+14*u-6*h); upd(); leg('L',.11,-.09-.22*h,.03*math.sin(math.pi*seg(t,.36,.52)),0,8); leg('R',.12,.15,0,8*h+6,-22); cloth(t*9,.4,(0,0,-8-12*h,8+14*u))
    def leap(t): # crouch to .5, then in the air
        idle(0); c=seg(t,0,.45)*(1-seg(t,.5,.6)); f=seg(t,.5,.62)*(1-.6*seg(t,.85,1)); J['Hips'].location=(0,.02*c-.05*f,.835-.27*c+.0*f); rot('Hips',7+18*c+28*f); rot('Spine',8+12*c+4*f); rot('Chest',24+14*c-4*f); rot('Head',-26-26*c-20*f); arms(-6+38*c-128*f,38*c-120*f,-30-20*c+10*f,-36-14*c+14*f,14+10*f); upd(); leg('L',.13,-.08+.26*f,.30*f,-40*f,10); leg('R',.14,.12+.30*f,.16*f,-50*f,-14); cloth(t*9,.5,(0,0,-8-30*f,8+34*f))
    clips=[('idle',16,True,gidle),('run',32,True,grun),('act',32,False,slash),('leap',24,False,leap)]
objs=[o for o in bpy.data.objects if o.type in('MESH','CURVE')]
for o in objs:
    if o.name.startswith('Claw'): o['keep']=.6
export(f'/home/claude/v3/out/{WHICH}.json',objs,bones,clips,1.0)
for o in objs:
    if o.name.startswith(('Tooth','Nose','Skull crack','Feather','Buckle','Chain')): objs=[q for q in objs if q!=o]
export(f'/home/claude/v3/out/{WHICH}_low.json',objs,bones,None,.3)
if WHICH=='ghoul':
    cam=bpy.data.objects['Game camera']; engine(300,10); J['Root'].rotation_euler
    for i,(f,t) in enumerate([(gidle,.2),(grun,.1),(grun,.35),(slash,.34),(slash,.46),(slash,.55),(leap,.45),(leap,.7)]):
        f(t); J['Root'].rotation_euler=(0,0,R(35)); upd(); sc.render.filepath=f'/home/claude/v3/g{i}.png'; bpy.ops.render.render(write_still=True); J['Root'].rotation_euler=(0,0,0)
