import sys,os
from PIL import Image,ImageDraw
D='/home/claude/v3/art/items/'
keys=sys.argv[2:] if len(sys.argv)>2 else sorted(f[:-4] for f in os.listdir(D) if f.endswith('.png') and f not in('sheet.png','inv_phone.png','inv_desktop.png') and not f.startswith('_'))
out=sys.argv[1] if len(sys.argv)>1 else D+'sheet.png'
ims=[(k,Image.open(D+k+'.png')) for k in keys if os.path.exists(D+k+'.png')]
cw,ch=280,420; cols=8; rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*cw,rows*ch),(22,19,18)); d=ImageDraw.Draw(S)
for i,(k,im) in enumerate(ims):
    x,y=(i%cols)*cw,(i//cols)*ch; d.rectangle([x+8,y+8,x+8+im.width,y+8+im.height],fill=(34,30,28),outline=(70,60,50))
    S.paste(im,(x+8,y+8),im); d.text((x+8,y+ch-22),k,fill=(220,200,170))
S.save(out); print(out,S.size)
