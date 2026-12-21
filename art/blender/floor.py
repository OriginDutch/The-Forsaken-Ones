# crypt floor, tiles without a seam: worn flagstones, chipped edges, cracks, dirt and gravel in the gaps
import numpy as np
from PIL import Image
from scipy import ndimage as nd
N=1536; P=8.0; rng=np.random.default_rng(11)          # 8 units of ground
def noise(cells,octs=5,seed=0,gain=.5):               # periodic value noise
    out=np.zeros((N,N),np.float32);a=1;t=0
    for o in range(octs):
        c=cells*2**o
        if c>N//2: break
        g=np.random.default_rng(seed*100+o).random((c,c)).astype(np.float32); z=nd.zoom(np.pad(g,3,mode='wrap'),N/c,order=3,mode='grid-wrap',grid_mode=True); m=round(3*N/c); out+=a*z[m:m+N,m:m+N]; t+=a; a*=gain
    return out/t
yy,xx=np.mgrid[0:N,0:N].astype(np.float32)/N*P
wx=(noise(10,4,1)-.5)*.16+(noise(60,3,2)-.5)*.035; wy=(noise(10,4,3)-.5)*.16+(noise(60,3,4)-.5)*.035
X=(xx+wx)%P; Y=(yy+wy)%P
rows=np.array([1.15,.85,1.3,.95,1.2,.8,1.0,.75]); rows=rows/rows.sum()*P; ry=np.concatenate([[0],np.cumsum(rows)])
h=np.zeros((N,N),np.float32); edge=np.full((N,N),-1,np.float32); sid=np.zeros((N,N),np.int32); lx=np.zeros((N,N),np.float32); ly=lx.copy(); k=0; S=[]
for r in range(8):
    w=rng.uniform(1.05,2.1,5); w=w[:4] if rng.random()<.5 else w; w=w/w.sum()*P; o=rng.uniform(0,P); x=o
    for b in w:
        cx=(x+b/2)%P; cy=(ry[r]+ry[r+1])/2; dx=(X-cx+P/2)%P-P/2; dy=(Y-cy+P/2)%P-P/2; hx,hy=b/2-.022,rows[r]/2-.022; R=.07
        qx=np.abs(dx)-hx+R; qy=np.abs(dy)-hy+R; d=-(np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-R) # distance to the rim, inside is positive
        m=d>0; k+=1; edge[m]=d[m]; sid[m]=k; lx[m]=dx[m]; ly[m]=dy[m]; S.append((rng.uniform(-.018,.018),rng.uniform(-.018,.018),rng.uniform(-.03,.03),rng.random(),b,rows[r])); x+=b
S=np.array([(0,0,0,0,1,1)]+S,np.float32); stone=sid>0
big=noise(5,5,5); fine=noise(48,5,6,.6); pits=noise(90,3,7)
chip=noise(14,4,8); e=edge-np.clip(chip-.56,0,1)*.55        # corners that broke off
top=S[sid,2]+S[sid,0]*lx+S[sid,1]*ly
rim=1-np.exp(-np.clip(e,0,1)*15)
hs=.10*rim+top+(big-.5)*.045+(fine-.5)*.018-np.clip(.34-pits,0,1)*.09
# cracks: thin valleys of a noise field, only on some slabs
cn=noise(2,5,21,.42); cr=np.abs(cn-.5)/ (np.hypot(*np.gradient(nd.gaussian_filter(cn,1.5,mode='wrap')))*N/P+.05); has=(S[sid,3]<.42)&stone; crack=np.where(has,np.exp(-(cr/.016)**2),0); crack=crack*np.clip((noise(6,3,10)-.40)*6,0,1); hs-=crack*.07
# dirt: fills gaps, creeps over the low stones; gravel lies in it
dirt=.004+(noise(12,5,12)-.5)*.07+(noise(110,3,13)-.5)*.02
grav=np.zeros((N,N),np.float32)
for i in range(900):
    r=rng.gamma(2.2,.0085)+.010; cx,cy=rng.uniform(0,P,2); ix,iy=int(cx/P*N),int(cy/P*N)
    if stone[iy,ix] and e[iy,ix]>.05 and rng.random()<.9: continue
    n=int(r*2/P*N)+3; a=(np.arange(iy-n,iy+n+1))%N; b=(np.arange(ix-n,ix+n+1))%N; gy,gx=np.mgrid[-n:n+1,-n:n+1]/N*P; th=rng.uniform(0,3.14); u=gx*np.cos(th)+gy*np.sin(th); v=-gx*np.sin(th)+gy*np.cos(th); q=(u/r)**2+(v/(r*rng.uniform(.55,.95)))**2+.25*np.sin(u/r*4+i)*v/r; z=np.sqrt(np.clip(1-q,0,1))*r*1.25
    sub=np.ix_(a,b); grav[sub]=np.maximum(grav[sub],z)
H=np.where(stone,hs,-1); cover=1/(1+np.exp(-(dirt-H)*220)); H=np.maximum(H,dirt); peb=grav>.002; H=H+grav
gx=(np.roll(H,-1,1)-np.roll(H,1,1))*N/P/2; gy=(np.roll(H,-1,0)-np.roll(H,1,0))*N/P/2; nrm=np.dstack([-gx,gy,np.ones_like(H)]); nrm/=np.linalg.norm(nrm,axis=2,keepdims=True)
ao=np.ones_like(H)
for s,w in((3,2.2),(9,2.6),(28,2.4),(70,1.4)): ao*=1-np.clip((nd.gaussian_filter(H,s,mode='wrap')-H)*w*3.2,0,.75)
var=S[sid,3][...,None]; a=np.array([.150,.140,.134]); b=np.array([.205,.180,.150]); c=np.array([.112,.114,.120]); col=a*(1-var)+b*var; col=np.where(var>.72,c,col)
col=col*(.62+.8*big[...,None])*(.75+.5*fine[...,None]); col*=1-.55*crack[...,None]; col=col+np.clip(.09-e,0,.09)[...,None]*stone[...,None]*np.array([.9,.8,.65])*.9 # worn pale edges
stain=np.clip((noise(4,5,14)-.55)*5,0,1)[...,None]; col=col*(1-.45*stain)+np.array([.055,.042,.030])*.45*stain
dc=np.array([.070,.054,.040])*(.6+.9*noise(30,5,15)[...,None]); col=col*(1-cover[...,None])+dc*cover[...,None]
pc=(np.array([.20,.18,.155])*(.5+noise(40,3,16)[...,None])); col=np.where(peb[...,None],pc,col)
moss=np.clip((noise(6,5,17)-.66)*7,0,1)*np.clip(1-np.abs(H-.04)*9,0,1)*(1-peb); col=col*(1-.7*moss[...,None])+np.array([.055,.075,.030])*.7*moss[...,None]
wet=np.clip(stain[...,0]*.9+np.clip(.02-H,0,.1)*4,0,1); gloss=np.clip(.16+.5*wet+.2*(big-.5)-.3*cover,0.02,1)
sr=np.clip(col,0,1)**(1/2.2); A=np.dstack([sr,gloss]); Image.fromarray((np.clip(A,0,1)*255).astype(np.uint8),'RGBA').save('live/fa.png')
B=np.dstack([nrm[...,0]*.5+.5,nrm[...,1]*.5+.5,ao]); Image.fromarray((np.clip(B,0,1)*255).astype(np.uint8)).save('live/fb.png')
Image.fromarray((np.clip(sr,0,1)*255).astype(np.uint8)).save('live/fa.webp',quality=86); Image.fromarray((np.clip(B,0,1)*255).astype(np.uint8)).save('live/fb.webp',quality=90); Image.fromarray((gloss*255).astype(np.uint8)).resize((512,512)).save('live/fg.webp',quality=85)
L=np.array([-.5,.45,.62]);L/=np.linalg.norm(L); d=np.clip(nrm@L,0,1); prev=np.clip(col*(d[...,None]*3.2+.5)*ao[...,None],0,1)**(1/2.2); p=Image.fromarray((prev*255).astype(np.uint8)); t=Image.new('RGB',(N*2,N)); t.paste(p,(0,0)); t.paste(p,(N,0)); t.resize((1600,800),Image.LANCZOS).save('floor.png')
import os; print([ (f,os.path.getsize('live/'+f)//1024) for f in('fa.webp','fb.webp','fg.webp')], 'stones',k)
