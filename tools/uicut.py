# Cuts the ChatGPT UI sheets into single pieces (by transparency), trimmed, in reading order.
import cv2,numpy as np,os,sys
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def parts(name,minarea=2000):
    im=np.array(Image.open(ROOT+'art/ui/'+name+'.png').convert('RGBA'));a=(im[:,:,3]>40).astype(np.uint8)
    a=cv2.dilate(a,np.ones((9,9),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(a)
    bx=[tuple(st[i][:4]) for i in range(1,n) if st[i][4]>=minarea]
    bx.sort(key=lambda b:(round((b[1]+b[3]/2)/120),b[0]))
    out=[]
    for x,y,w,h in bx:
        c=im[y:y+h,x:x+w].copy();m=c[:,:,3]>8;ys,xs=np.where(m);c=c[ys.min():ys.max()+1,xs.min():xs.max()+1]
        c[:,:,3]=np.where(c[:,:,3]<12,0,c[:,:,3]);out.append(Image.fromarray(c))
    return out
if __name__=='__main__':
    for n in sys.argv[1:]:
        for i,p in enumerate(parts(n)):p.save(ROOT+f'art/ui/cut/{n}_{i}.png');print(n,i,p.size)
