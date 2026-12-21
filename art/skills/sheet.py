import cv2, numpy as np, os, sys
D='/home/claude/v3/art/skills/'
keys=['bolt','spear','arc','bomb','spikes','storm','raise','cage','nova','siphon','wail','mark','colossus','totem','armor']
sups=['fork','chain','echo','volley','burst','heavy','haste','burn','chill','leech','thrift','mleech','wide','pull','linger','pierce']
def row(names,size):
    ims=[]
    for k in names:
        p=D+k+'.png'
        im=cv2.imread(p,cv2.IMREAD_UNCHANGED) if os.path.exists(p) else np.zeros((256,256,3),np.uint8)
        if im.shape[2]==4:
            a=im[...,3:]/255.0; im=(im[...,:3]*a+30*(1-a)).astype(np.uint8)
        ims.append(cv2.resize(im,(size,size),interpolation=cv2.INTER_AREA))
        ims.append(np.full((size,8,3),30,np.uint8))
    return np.hstack(ims)
rows=[row(keys[:7],128),row(keys[7:],128),row(keys,64)]
sk=[s for s in sups if os.path.exists(D+'sup_'+s+'.png')]
if sk:
    rows+= [row(['sup_'+s for s in sups[:7]],128),row(['sup_'+s for s in sups[7:]],128),row(['sup_'+s for s in sups],64)]
hud=['hud_life','hud_mana','hud_dash','hud_portal','hud_pause','hud_skill_empty']
rows+=[row(hud,128),row(hud,64)]
w=max(r.shape[1] for r in rows)
out=[]
for r in rows:
    out.append(np.pad(r,((0,0),(0,w-r.shape[1]),(0,0)),constant_values=30)); out.append(np.full((10,w,3),30,np.uint8))
cv2.imwrite(D+'sheet.png',np.vstack(out))
