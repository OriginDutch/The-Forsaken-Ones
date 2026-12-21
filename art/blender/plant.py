exec(open('/home/claude/art/archer.py').read())
G=.58; per=2*STEP/G; print('ground per cycle',round(per,3),'blender units,',round(per*126/3.3,1),'game units')
# is the ankle really still while it is on the ground, when the body moves by that much?
for q,o in(('L',0),('R',.5)):
    ys=[]
    for i in range(0,60):
        t=i/100-o-.04; pose('walk',t,0); ys.append(J['Ankle.'+q].matrix_world.translation.y-per*t)
    fl=ys[2:40]; print(q,'slides',round((max(fl)-min(fl))*126/3.3,2),'game units while planted')
engine(300,8)
for i in range(16): shot(f'/home/claude/art/t/w{i}.png','walk',i/16,75)
