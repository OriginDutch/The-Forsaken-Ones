# A5 prototype (night of 22 Dec, experiment only): the barbarian raider on the shared humanoid skeleton (second one, after the cutthroat).
# Bare arms, a fur mantle, a horned helm and a beard, a two-handed axe, an overhead chop. Exports to /home/claude/v3/out/raider.json.
# run: flock /tmp/blender.lock blender -b -P cutthroat.py   (or via the python3 bpy module like the other scripts)
import sys,os
exec(open('/home/claude/art/archer.py').read())
kit=open('/home/claude/v3/kit.py').read(); exec(kit[kit.index("NAMES=["):kit.index("PAL={")]); exec(kit[kit.index("def export("):])
for n in('BONE','IRON','LEATHER','CLOTH','WOOD','STRING','HOLE','EYE','FEATHER'): globals()[n].name=n
SKIN=mat('SKIN',(.52,.33,.24),(.30,.16,.11),.6); STEEL=mat('STEEL',(.42,.44,.48),(.13,.135,.15),.35,1)
def drop(*names):
    for o in list(bpy.data.objects):
        if o.type!='EMPTY' and any(o.name.startswith(n) for n in names):
            if o in CLOTHS: CLOTHS.remove(o)
            bpy.data.objects.remove(o)
# away with the bow, the quiver and every bone; the hood, mantle, cape, belt and boot straps stay
drop('Bow','String','Quiver','Arrow','Feather','Grip','Shaft','Fletching','Shoulder plate','Bracer','Skull','Brow','Cheeks','Upper jaw','Jaw','Tooth','Socket','Eye','Nose',
     'Neck bone','Spine bone','Spine spike','Back bone','Rib','Breastbone','Collarbone','Shoulder blade','Pelvis','Hip wing','Upper arm','Forearm','Palm','Finger','Thigh','Kneecap','Shin','Calf bone','Heel','Toe','Loincloth','Cape')
for n in('Nocked arrow','Quiver'): bpy.data.objects.remove(J.pop(n))
# a heavy body: bare arms, a fur mantle (the archer's, kept), a horned helm, a beard
drop('Hood')
lathe('Neck','Neck',(0,.0,-.03),(0,-.01,.1),[(0,.06),(1,.055)],SKIN,12)
ball('Head','Head',(0,.0,.09),(.1,.112,.115),SKIN); ball('Beard','Head',(0,-.07,-.01),(.085,.06,.1),LEATHER)
for x in(1,-1): ball('Eye','Head',(.038*x,-.1,.085),(.014,.008,.009),EYE)
lathe('Helm','Head',(0,.0,.1),(0,.0,.24),[(0,.115),(.5,.11),(1,.03)],IRON,16); lathe('Helm rim','Head',(0,0,.095),(0,0,.12),[(0,.12),(1,.12)],IRON,16)
for x in(1,-1): lathe('Horn','Head',(.1*x,0,.16),(.2*x,-.04,.3),[(0,.03),(.6,.02),(1,.003)],BONE,8)
lathe('Chest','Chest',(0,0,-.02),(0,-.005,.33),[(0,.16),(.3,.18),(.6,.2),(.85,.2),(1,.13)],SKIN,18)
lathe('Belly','Spine',(0,.01,-.04),(0,0,.24),[(0,.15),(.5,.155),(1,.16)],LEATHER,16)
lathe('Hips','Hips',(0,.01,-.08),(0,.01,.06),[(0,.14),(1,.145)],CLOTH,16)
tube('Strap','Chest',[(.17,-.12,.3),(0,-.2,.15),(-.16,-.12,.0),(-.17,.09,.05),(0,.17,.18),(.17,.09,.3)],.02,LEATHER,True)
for s_ in'LR':
    lathe('Arm','Shoulder.'+s_,(0,0,.03),(0,0,-.3),[(0,.07),(.5,.062),(1,.05)],SKIN,12); lathe('Forearm','Elbow.'+s_,(0,0,0),(0,0,-.27),[(0,.055),(.5,.05),(1,.04)],SKIN,12)
    lathe('Bracer','Elbow.'+s_,(0,0,-.12),(0,0,-.27),[(0,.052),(1,.045)],LEATHER,12); ball('Hand','Wrist.'+s_,(0,-.01,-.045),(.04,.03,.055),SKIN)
    lathe('Thigh','Hip.'+s_,(0,0,.02),(0,0,-.43),[(0,.085),(.5,.075),(1,.056)],CLOTH,12); lathe('Shin','Knee.'+s_,(0,0,0),(0,0,-.4),[(0,.058),(.5,.055),(1,.045)],CLOTH,12)
    lathe('Fur boot','Knee.'+s_,(0,0,-.18),(0,0,-.42),[(0,.065),(.5,.07),(1,.06)],LEATHER,12); box('Boot foot','Ankle.'+s_,(0,-.05,-.055),(.055,.11,.045),LEATHER,bevel=.02)
rag('Kilt front','Cloth front',(0,0,0),.2,.34,CLOTH,.02,2); rag('Kilt back','Cloth back',(0,0,0),.22,.36,CLOTH,-.03,9)
# the two-handed axe: a long haft in the right hand, a crescent head
joint('Axe','Wrist.R',(0,-.01,-.06)); J['Axe'].rotation_euler=(R(-90),0,0)
lathe('Haft','Axe',(0,0,-.35),(0,0,.75),[(0,.02),(1,.018)],WOOD,8)
for i in range(3): lathe('Haft wrap','Axe',(0,0,-.05+i*.1),(0,0,.0+i*.1),[(0,.023),(1,.023)],LEATHER,8)
for k in range(9):
    a=(k-4)/4*.9; ball('Axe blade','Axe',(.2*math.cos(a)-.02,0,.62+.22*math.sin(a)),(.08,.012,.05),IRON,(0,a,0))
ball('Axe cheek','Axe',(.05,0,.62),(.07,.03,.08),IRON)
bones=list(J.values())
# ---------------------------------------------------------------- clips
def idle(t):
    base(); J['Root'].rotation_euler=(0,0,0); w=t*math.tau; s=math.sin(w); J['Hips'].location=(.015,-.01,.835+.006*s); rot('Hips',7,0,8); rot('Spine',8+s,0,-4); rot('Chest',13+1.6*s,0,-4); rot('Neck',-9); rot('Head',-13-1.5*s,4,6)
    rot('Shoulder.L',-12+s,-16,-8); rot('Elbow.L',-34); rot('Wrist.L',-20,0,68); rot('Shoulder.R',4-s,14,6); rot('Elbow.R',-38); upd(); leg('L',.10,-.09,0,0,8); leg('R',.11,.13,0,6,-22); cloth(w,.25,(9,0,-5,6)); return 0
def arms(a,b,e1,e2,sp=14): rot('Shoulder.L',a,-sp,-8); rot('Shoulder.R',b,sp,8); rot('Elbow.L',e1); rot('Elbow.R',e2); rot('Wrist.L',-12); rot('Wrist.R',-12)
def cidle(t): idle(t); s=math.sin(t*math.tau); rot('Chest',10+1.5*s,0,-6); rot('Head',-6-s,0,6); arms(-10+2*s,-40-2*s,-30,-70,16)
def crun(t): walk(t); w=t*math.tau; a=math.cos(w-.25); rot('Chest',14,0,-9*math.cos(w)); rot('Head',-8,0,4*math.cos(w)); arms(-24-26*a,-52+12*a,-40-8*a,-80+6*a,16)
def stab(t): # the axe goes up over the head to .36, comes down at .5, stuck in the ground, then back
    idle(0); u=seg(t,0,.36)*(1-seg(t,.40,.5)); h=seg(t,.40,.5)*(1-seg(t,.72,1))
    J['Hips'].location=(0,mix(.0,.04,u)-.12*h,.835+.02*u-.1*h); rot('Hips',7-6*u+10*h); rot('Spine',8-10*u+14*h); rot('Chest',10-18*u+30*h,0,-10*u); rot('Head',-6+8*u-14*h)
    rot('Shoulder.R',mix(-40,-170,u)+mix(0,-40,h),16,8); rot('Elbow.R',mix(-70,-60,u)+mix(0,50,h)); rot('Wrist.R',-12-30*u+20*h)
    rot('Shoulder.L',mix(-10,-160,u)+mix(0,-62,h),-16,-8); rot('Elbow.L',-30-40*u+20*h); rot('Wrist.L',-12)
    upd(); leg('L',.1,mix(-.02,-.06,u)-.28*h,0,-8*h); leg('R',.11,mix(.03,.1,u)+.16*h,0,10*h)
clips=[('idle',16,True,cidle),('run',32,True,crun),('act',32,False,stab)]
objs=[o for o in bpy.data.objects if o.type in('MESH','CURVE')]
os.makedirs('/home/claude/v3/out',exist_ok=True)
export('/home/claude/v3/out/raider.json',objs,bones,clips,1.0)
export('/home/claude/v3/out/raider_low.json',[o for o in objs if not o.name.startswith(('Strap','Eye'))],bones,None,.3)
if os.environ.get('SHOTS'):
    engine(300,10)
    for i,(f,t) in enumerate([(cidle,.2),(crun,.1),(crun,.35),(stab,.3),(stab,.48),(stab,.62)]):
        f(t); J['Root'].rotation_euler=(0,0,R(35)); upd(); sc.render.filepath=f'/home/claude/v3/rd{i}.png'; bpy.ops.render.render(write_still=True); J['Root'].rotation_euler=(0,0,0)
