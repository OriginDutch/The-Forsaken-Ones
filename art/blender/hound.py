# A5 prototype, part two (night of 22 Dec, experiment only): a four-legged skeleton for beasts, first used by the hound.
# Joints: Root, Hips, Spine, Chest, Neck, Head, Jaw, Tail, and per side Shoulder/Elbow/Wrist (front) and Hip/Stifle/Hock (hind).
# Clips: idle, run (a bounding gallop), act (a lunging bite), leap. Exports to /home/claude/v3/out/hound.json.
import sys,os
exec(open('/home/claude/art/archer.py').read())
kit=open('/home/claude/v3/kit.py').read(); exec(kit[kit.index("NAMES=["):kit.index("PAL={")]); exec(kit[kit.index("def export("):])
for n in('BONE','IRON','LEATHER','CLOTH','WOOD','STRING','HOLE','EYE','FEATHER'): globals()[n].name=n
# start from an empty scene: keep the lights, camera and materials of the archer file, nothing of his body
for o in list(bpy.data.objects):
    if o.type in('MESH','CURVE','EMPTY'): bpy.data.objects.remove(o)
J.clear(); CLOTHS.clear()
FUR=mat('DIRT',(.095,.072,.052),(.040,.030,.022),.9)
# ---------------------------------------------------------------- joints (it looks towards -Y)
joint('Root',None,(0,0,0)); joint('Hips','Root',(0,.3,.66)); joint('Spine','Hips',(0,-.2,.03)); joint('Chest','Spine',(0,-.22,.02)); joint('Neck','Chest',(0,-.13,.07))
joint('Head','Neck',(0,-.1,.15)); joint('Jaw','Head',(0,-.03,-.05)); joint('Tail','Hips',(0,.11,.05))
for s,x in(('L',1),('R',-1)):
    joint('Shoulder.'+s,'Chest',(.1*x,-.03,-.06)); joint('Elbow.'+s,'Shoulder.'+s,(0,0,-.3)); joint('Wrist.'+s,'Elbow.'+s,(0,0,-.26))
    joint('Hip.'+s,'Hips',(.1*x,.02,-.04)); joint('Stifle.'+s,'Hip.'+s,(0,0,-.29)); joint('Hock.'+s,'Stifle.'+s,(0,0,-.27))
# ---------------------------------------------------------------- body: lean, ribs showing, a ridge of bone along the back
ball('Ribcage','Chest',(0,.0,-.04),(.12,.19,.16),FUR); ball('Brisket','Chest',(0,-.1,-.1),(.09,.08,.09),FUR)
ball('Waist','Spine',(0,.0,-.0),(.085,.17,.1),FUR); ball('Haunch','Hips',(0,-.02,-.02),(.115,.14,.12),FUR)
for x in(1,-1):
    for i in range(4): tube('Rib','Chest',[(.0,.0+.05*i-.06,.11),(.11*x,.0+.05*i-.06,.04),(.12*x,.005+.05*i-.06,-.07),(.07*x,.01+.05*i-.06,-.17)],.012,BONE)
for i in range(7): lathe('Spine ridge','Chest' if i<4 else 'Spine',(0,-.1+.07*(i%4),.15 if i<4 else .09),(0,-.08+.07*(i%4),.21 if i<4 else .14),[(0,.018),(1,.002)],BONE,5)
lathe('Neck','Neck',(0,.03,-.02),(0,-.07,.15),[(0,.085),(.5,.075),(1,.065)],FUR,12)
for i in range(5): lathe('Hackle','Neck',(.0,.04-.025*i,.05+.03*i),(.0,.09-.02*i,.12+.03*i),[(0,.02),(1,.002)],FUR,5)
ball('Skull','Head',(0,.01,.0),(.075,.095,.07),FUR); lathe('Muzzle','Head',(0,-.06,-.015),(0,-.21,-.035),[(0,.052),(.6,.04),(1,.028)],FUR,12)
ball('Nose','Head',(0,-.215,-.03),(.022,.018,.017),HOLE)
for x in(1,-1):
    ball('Eye','Head',(.045*x,-.07,.03),(.014,.01,.01),EYE); lathe('Ear','Head',(.045*x,.03,.05),(.07*x,.06,.15),[(0,.028),(.6,.02),(1,.002)],FUR,6)
lathe('Lower jaw','Jaw',(0,-.03,-.0),(0,-.17,-.015),[(0,.035),(1,.018)],FUR,10)
for x in(1,-1):
    for i in range(3): lathe('Fang','Head',(.025*x,-.17+.03*i,-.05),(.024*x,-.17+.03*i,-.08),[(0,.007),(1,.001)],BONE,5)
for s in'LR':
    lathe('Upper arm','Shoulder.'+s,(0,0,.06),(0,0,-.3),[(0,.07),(.5,.055),(1,.04)],FUR,10); lathe('Foreleg','Elbow.'+s,(0,0,0),(0,0,-.26),[(0,.035),(.5,.028),(1,.024)],FUR,8)
    ball('Front paw','Wrist.'+s,(0,-.03,-.025),(.035,.05,.025),FUR)
    lathe('Thigh','Hip.'+s,(0,0,.05),(0,0,-.29),[(0,.085),(.4,.075),(1,.042)],FUR,10); lathe('Gaskin','Stifle.'+s,(0,0,0),(0,0,-.27),[(0,.04),(1,.026)],FUR,8)
    lathe('Hind cannon','Hock.'+s,(0,0,0),(0,0,-.16),[(0,.025),(1,.022)],FUR,8); ball('Hind paw','Hock.'+s,(0,-.03,-.18),(.035,.05,.025),FUR)
lathe('Tail','Tail',(0,0,0),(0,.36,.12),[(0,.035),(.5,.022),(1,.004)],FUR,8)
tube('Collar','Neck',[(0,-.08,.03),(.08,.0,.04),(0,.08,.05),(-.08,.0,.04)],.014,IRON,True)
bones=list(J.values())
# ---------------------------------------------------------------- poses: angles about X, positive swings a downward bone backwards
def rot(n,x=0,y=0,z=0): J[n].rotation_euler=(R(x),R(y),R(z))
def stance():
    for n in J: J[n].rotation_euler=(0,0,0)
    J['Hips'].location=(0,.3,.66)
def legs(f,h):
    """f, h: per side (L, R) tuples of three angles for the front (shoulder, elbow, wrist) and hind (hip, stifle, hock) legs"""
    for s in'LR':
        a,b,c=f[s]; rot('Shoulder.'+s,a); rot('Elbow.'+s,b); rot('Wrist.'+s,c)
        a,b,c=h[s]; rot('Hip.'+s,a); rot('Stifle.'+s,b); rot('Hock.'+s,c)
STAND_F=(14,-22,10); STAND_H=(-24,46,-30)
def idle(t):
    stance(); w=t*math.tau; s=math.sin(w); J['Hips'].location=(0,.3,.66+.006*s)
    rot('Hips',-2); rot('Spine',1+s); rot('Chest',2*s); rot('Neck',-14-2*s); rot('Head',10+2*s,0,6*math.sin(w*.5)); rot('Jaw',-4-3*max(0,s)); rot('Tail',30+6*s,0,10*math.sin(w))
    legs({'L':STAND_F,'R':STAND_F},{'L':STAND_H,'R':STAND_H})
def gait(t,ph):
    """one leg over a stride: back on the ground, then a quick fold forward"""
    p=(t+ph)%1; G=.45
    if p<G: u=p/G; return mix(-30,32,u),0   # swing back along the ground
    u=(p-G)/(1-G); return mix(32,-30,ease(u)),math.sin(u*math.pi)
def run(t):
    stance(); w=t*math.tau; flex=math.sin(w)
    J['Hips'].location=(0,.3,.62+.05*abs(math.sin(w)))
    rot('Hips',-4+6*flex); rot('Spine',-6*flex); rot('Chest',-6*flex); rot('Neck',-6+8*flex); rot('Head',4-6*flex); rot('Jaw',-12); rot('Tail',12+10*flex)
    F={};H={}
    for s,o in(('L',0),('R',.08)):
        a,l=gait(t,o); F[s]=(a,-20-70*l,10+30*l)
    for s,o in(('L',.5),('R',.58)):
        a,l=gait(t,o); H[s]=(-24-a*.9,46+50*l,-30-30*l)
    legs(F,H)
def bite(t): # crouch to .36, lunge and snap at .5, back
    idle(0); u=seg(t,0,.36)*(1-seg(t,.40,.5)); h=seg(t,.40,.5)*(1-seg(t,.7,1)); j=seg(t,.38,.46)*(1-seg(t,.5,.6))
    J['Hips'].location=(0,.3-.25*h+.04*u,.66-.08*u+.02*h)
    rot('Hips',-2+8*u-6*h); rot('Spine',1+6*u-8*h); rot('Chest',8*u-10*h); rot('Neck',-14+20*u-30*h); rot('Head',10-10*u+20*h); rot('Jaw',-4-40*j); rot('Tail',30-20*u+10*h)
    legs({'L':(14+10*u-40*h,-22-30*u+20*h,10+20*u),'R':(14+10*u-30*h,-22-30*u+20*h,10+20*u)},{'L':(-24-20*u+30*h,46+30*u-20*h,-30-20*u+20*h),'R':(-24-20*u+30*h,46+30*u-20*h,-30-20*u+20*h)})
def leap(t): # crouch to .5, then stretched out in the air
    idle(0); c=seg(t,0,.45)*(1-seg(t,.5,.6)); f=seg(t,.5,.62)*(1-.6*seg(t,.85,1))
    J['Hips'].location=(0,.3,.66-.16*c)
    rot('Hips',6*c-10*f); rot('Spine',4*c-6*f); rot('Chest',4*c); rot('Neck',-14+10*c-10*f); rot('Head',10+10*f); rot('Jaw',-4-30*f); rot('Tail',30-30*f)
    legs({'L':(14+20*c-60*f,-22-40*c+10*f,10+30*c),'R':(14+20*c-55*f,-22-40*c+10*f,10+30*c)},{'L':(-24-30*c+60*f,46+50*c-40*f,-30-30*c+20*f),'R':(-24-30*c+55*f,46+50*c-40*f,-30-30*c+20*f)})
clips=[('idle',16,True,idle),('run',32,True,run),('act',32,False,bite),('leap',24,False,leap)]
objs=[o for o in bpy.data.objects if o.type in('MESH','CURVE')]
os.makedirs('/home/claude/v3/out',exist_ok=True)
export('/home/claude/v3/out/hound.json',objs,bones,clips,1.0)
export('/home/claude/v3/out/hound_low.json',[o for o in objs if not o.name.startswith(('Rib','Fang','Hackle','Eye'))],bones,None,.3)
if os.environ.get('SHOTS'):
    engine(300,10)
    for i,(f,t) in enumerate([(idle,.2),(run,.1),(run,.35),(run,.6),(bite,.3),(bite,.48),(leap,.4),(leap,.7)]):
        f(t); J['Root'].rotation_euler=(0,0,R(70)); upd(); sc.render.filepath=f'/home/claude/v3/hd{i}.png'; bpy.ops.render.render(write_still=True); J['Root'].rotation_euler=(0,0,0)
