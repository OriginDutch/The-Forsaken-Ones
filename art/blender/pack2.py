from PIL import Image
import json,base64,os
PX=330;k=PX/416;it=[]
for d in range(8):
    for a,n in(('w',20),('s',30)):
        for f in range(n):
            i=Image.open(f'fr/{a}{d}_{f}.png').resize((PX,PX),Image.LANCZOS);b=i.getbbox();it.append((f'{a}{d}_{f}',i.crop(b),b))
it.sort(key=lambda q:-q[1].height);W=4096;x=y=h=0;pos={}
for n,i,b in it:
    if x+i.width+2>W: x=0;y+=h+2;h=0
    pos[n]=[x,y,i.width,i.height,b[0],b[1]];h=max(h,i.height);x+=i.width+2
S=Image.new('RGBA',(W,y+h))
for n,i,b in it: S.paste(i,tuple(pos[n][:2]))
S.save('atlas.webp',quality=80,method=6);print(S.size,round(S.size[0]*S.size[1]*4/1e6),'MB in memory',os.path.getsize('atlas.webp')//1024,'KB')
o=json.load(open('old.json'));o['new']='data:image/webp;base64,'+base64.b64encode(open('atlas.webp','rb').read()).decode();o['pos']=pos;o['px']=PX
h=open('preview_v2.tpl').read().replace('/*DATA*/',json.dumps(o,separators=(',',':')));open('preview.html','w').write(h);print(len(h)//1024,'KB page')
