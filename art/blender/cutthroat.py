# A5 prototype (night of 22 Dec, experiment only): the bandit cutthroat on the shared humanoid skeleton of the archer and ghoul.
# Same joints and the same walk, a flesh body instead of bones, a dagger, a stab. Exports to /home/claude/v3/out/cutthroat.json.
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
# a lean body in a leather jerkin and dark trousers
lathe('Neck','Neck',(0,.0,-.03),(0,-.01,.1),[(0,.05),(1,.045)],SKIN,12)
ball('Head','Head',(0,.0,.09),(.095,.11,.115),SKIN); ball('Jaw','Head',(0,-.04,.02),(.075,.07,.05),SKIN)
ball('Scarf','Head',(0,-.05,.035),(.088,.075,.055),CLOTH)   # a scarf over the mouth and nose: only the eyes show
for x in(1,-1): ball('Eye','Head',(.038*x,-.1,.085),(.014,.008,.009),EYE)
lathe('Jerkin','Chest',(0,0,-.02),(0,-.005,.33),[(0,.13),(.3,.15),(.6,.17),(.85,.17),(1,.11)],LEATHER,18)
lathe('Belly','Spine',(0,.01,-.04),(0,0,.24),[(0,.12),(.5,.125),(1,.13)],LEATHER,16)
lathe('Hips','Hips',(0,.01,-.08),(0,.01,.06),[(0,.12),(1,.125)],CLOTH,16)
for i in range(4): box('Strap','Chest',(-.12+i*.08,-.155,.07+.06*i),(.03,.012,.03),IRON,(0,0,0),.006)
tube('Bandolier','Chest',[(.15,-.1,.3),(0,-.17,.15),(-.14,-.1,.0),(-.15,.08,.05),(0,.15,.18),(.15,.08,.3)],.014,LEATHER,True)
for s in'LR':
    lathe('Sleeve','Shoulder.'+s,(0,0,.02),(0,0,-.3),[(0,.06),(.5,.052),(1,.045)],CLOTH,12); lathe('Forearm','Elbow.'+s,(0,0,0),(0,0,-.27),[(0,.045),(.5,.04),(1,.033)],SKIN,12)
    lathe('Glove','Elbow.'+s,(0,0,-.16),(0,0,-.29),[(0,.042),(1,.036)],LEATHER,12); ball('Hand','Wrist.'+s,(0,-.01,-.045),(.035,.025,.05),LEATHER)
    lathe('Thigh','Hip.'+s,(0,0,.02),(0,0,-.43),[(0,.075),(.5,.066),(1,.05)],CLOTH,12); lathe('Shin','Knee.'+s,(0,0,0),(0,0,-.4),[(0,.052),(.5,.05),(1,.04)],CLOTH,12)
    lathe('Boot','Knee.'+s,(0,0,-.2),(0,0,-.42),[(0,.05),(1,.052)],LEATHER,12); box('Boot foot','Ankle.'+s,(0,-.05,-.055),(.05,.1,.04),LEATHER,bevel=.02)
joint('Cape top','Chest',(0,.125,.3)) if 'Cape top' not in J else None
rag('Short cape','Cape top',(0,0,0),.28,.5,CLOTH,-.1,5,14,12,-.03,.4)
rag('Tabard','Cloth front',(0,0,0),.14,.3,CLOTH,.02,2)
# the dagger in the right hand, blade forward; a second, sheathed, on the belt
joint('Dagger','Wrist.R',(0,-.01,-.06)); J['Dagger'].rotation_euler=(R(-90),0,0)
lathe('Dagger grip','Dagger',(0,0,-.05),(0,0,.04),[(0,.014),(1,.014)],LEATHER,8); box('Dagger guard','Dagger',(0,0,.045),(.05,.012,.01),IRON,bevel=.003)
prism('Dagger blade',[(-.018,0),(.018,0),(.012,.2),(0,.24),(-.012,.2)],.006,STEEL,(1,0,0),(0,0,1),(0,0,.05)) if 'prism' in globals() else lathe('Dagger blade','Dagger',(0,0,.05),(0,0,.27),[(0,.018),(.8,.012),(1,.001)],STEEL,4)
lathe('Sheath','Hips',(-.12,.0,.0),(-.15,.02,-.2),[(0,.022),(1,.012)],LEATHER,8)
bones=list(J.values())
# ---------------------------------------------------------------- clips
def idle(t):
    base(); J['Root'].rotation_euler=(0,0,0); w=t*math.tau; s=math.sin(w); J['Hips'].location=(.015,-.01,.835+.006*s); rot('Hips',7,0,8); rot('Spine',8+s,0,-4); rot('Chest',13+1.6*s,0,-4); rot('Neck',-9); rot('Head',-13-1.5*s,4,6)
    rot('Shoulder.L',-12+s,-16,-8); rot('Elbow.L',-34); rot('Wrist.L',-20,0,68); rot('Shoulder.R',4-s,14,6); rot('Elbow.R',-38); upd(); leg('L',.10,-.09,0,0,8); leg('R',.11,.13,0,6,-22); cloth(w,.25,(9,0,-5,6)); return 0
def arms(a,b,e1,e2,sp=14): rot('Shoulder.L',a,-sp,-8); rot('Shoulder.R',b,sp,8); rot('Elbow.L',e1); rot('Elbow.R',e2); rot('Wrist.L',-12); rot('Wrist.R',-12)
def cidle(t): idle(t); s=math.sin(t*math.tau); rot('Chest',16+1.5*s,0,-6); rot('Head',-10-s,0,6); arms(-14+2*s,-30-2*s,-36,-62,10); J['Dagger'].rotation_euler=(R(-90),0,0)
def crun(t): walk(t); w=t*math.tau; a=math.cos(w-.25); rot('Chest',20,0,-11*math.cos(w)); rot('Head',-14,0,5*math.cos(w)); arms(-20-34*a,-36+30*a,-48-10*a,-74+10*a,12)
def stab(t): # crouch and draw back to .36, lunge at .5, recover
    idle(0); u=seg(t,0,.36)*(1-seg(t,.40,.5)); h=seg(t,.40,.5)*(1-seg(t,.7,1))
    J['Hips'].location=(0,mix(.0,.05,u)-.2*h,.835-.06*u-.07*h); rot('Hips',7+4*u+8*h,0,-12*u+14*h); rot('Spine',8+6*u+10*h,0,-8*u+6*h); rot('Chest',16-4*u+20*h,0,-22*u+18*h); rot('Head',-10-10*h)
    rot('Shoulder.R',mix(-30,40,u)-110*h,mix(14,30,u),8); rot('Elbow.R',mix(-62,-110,u)+mix(0,95,h)); rot('Wrist.R',-12+20*h)
    rot('Shoulder.L',-14+30*u-20*h,-20,-8-20*u); rot('Elbow.L',-36-30*u); rot('Wrist.L',-12)
    upd(); leg('L',.09,mix(-.02,.04,u)-.36*h,0,-10*h); leg('R',.1,mix(.02,.12,u)+.2*h,0,12*h)
clips=[('idle',16,True,cidle),('run',32,True,crun),('act',32,False,stab)]
objs=[o for o in bpy.data.objects if o.type in('MESH','CURVE')]
os.makedirs('/home/claude/v3/out',exist_ok=True)
export('/home/claude/v3/out/cutthroat.json',objs,bones,clips,1.0)
export('/home/claude/v3/out/cutthroat_low.json',[o for o in objs if not o.name.startswith(('Strap','Eye'))],bones,None,.3)
if os.environ.get('SHOTS'):
    engine(300,10)
    for i,(f,t) in enumerate([(cidle,.2),(crun,.1),(crun,.35),(stab,.3),(stab,.48),(stab,.62)]):
        f(t); J['Root'].rotation_euler=(0,0,R(35)); upd(); sc.render.filepath=f'/home/claude/v3/ct{i}.png'; bpy.ops.render.render(write_still=True); J['Root'].rotation_euler=(0,0,0)
