import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
import json,glob,os,base64,re,subprocess
R_=ROOT; s=open(R_+'src/game2d.html').read(); e=open(R_+'src/engine.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
e=re.sub(r'\blight\(','lamp(',e); e=e.replace('const light=(X','const lamp=(X'); e=re.sub(r'\bground\(px','floorAt(px',e); e=e.replace('stick.sx','stick.dx').replace('stick.sy','stick.dy').replace('/*SMALL*/','')
ns={}; k=open(R_+'art/kit.py').read(); exec('PAL='+re.search(r"PAL=(\{.*?\n.*?\n.*?\}) *\n",k,re.S).group(1).replace('# light colour, dark colour, metal, glow. The game draws with these same numbers (linear).',''),ns); exec(re.search(r"NAMES=\[.*?\]",k).group(0),ns)
import sys;sys.path.insert(0,R_+'tools');import beachpatch;e=beachpatch.engine(e)
import lighting_experiment;e=lighting_experiment.engine(e)
e=e.replace('/*PAL*/',json.dumps([ns['PAL'][n] for n in ns['NAMES']]))
i=s.index('function draw(now){');j=s.index("const mc=$('map').getContext('2d');"); s=s[:i]+e+s[j:]
b=lambda f:'data:image/webp;base64,'+base64.b64encode(open(R_+'assets/textures/'+f,'rb').read()).decode()
m={os.path.basename(f)[:-5]:json.load(open(f)) for f in sorted(glob.glob(R_+'assets/models/*.json')) if not os.path.basename(f).startswith('_')}
if _os.environ.get('EXP'): m.update({os.path.basename(f)[:-5]:json.load(open(f)) for f in sorted(glob.glob(R_+'art/exp_models/*.json'))})
info={};f=R_+'assets/crypt_info.json'
if os.path.exists(f):
    for n,q in json.load(open(f)).items():
        if isinstance(q,dict): info[n]={'flame':q.get('flame') or q.get('flame_position') or q.get('flamePosition')}
hero=json.load(open(R_+'assets/hero_info.json')) if os.path.exists(R_+'assets/hero_info.json') else {}
import iconpatch
# skins that share their animation with another model store it once (B9, about 0.6 MB)
seen={}
for k in sorted(m):
    an=m[k].get('anim')
    if isinstance(an,str) and len(an)>1000:
        if an in seen: m[k]['anim']='@'+seen[an]
        else: seen[an]=k
art='<script>const ART='+json.dumps({'fa':b('fa.webp'),'fb':b('fb.webp'),'fg':b('fg.webp'),'m':m,'info':info,'hero':hero,'ic':iconpatch.icons()},separators=(',',':'))+';for(const k in ART.m){const q=ART.m[k];if(typeof q.anim===\'string\'&&q.anim[0]===\'@\')q.anim=ART.m[q.anim.slice(1)].anim}</script>\n'
k=s.rindex('<script>'); s=s[:k]+art+s[k:]
r('<canvas id="c" aria-label="Game view"></canvas>','<canvas id="gl" aria-label="Game view"></canvas><canvas id="c" aria-hidden="true"></canvas>')
s=s.replace("getContext('2d',{alpha:false})","getContext('2d')");assert "('2d',{alpha" not in s
s=s.replace('exile.save','exile3.save'); r('<title>Untitled exile game</title>','<title>Untitled exile game 3D</title>')
# moving and aiming follow the camera
r('function wish(){if(bot)return bot;if(pad.move)return pad.move;','function wish(){if(bot)return bot;const[x,y]=wish0();return turnIn(x,y)}\nfunction wish0(){if(pad.move)return pad.move;')
r("const aimSpot=()=>{const sp=BS.s[aimer.i],p=S.p;if(sp.kind==='line'){const d=Math.hypot(aimer.dx,aimer.dy)||1;return{x:p.x+aimer.dx/d*sp.range,y:p.y+aimer.dy/d*sp.range}}return reach(p.x+aimer.dx/PULL*sp.range,p.y+aimer.dy/PULL*sp.range,sp)}","const aimSpot=()=>{const sp=BS.s[aimer.i],p=S.p,[ax,ay]=turnIn(aimer.dx,aimer.dy);if(sp.kind==='line'){const d=Math.hypot(ax,ay)||1;return{x:p.x+ax/d*sp.range,y:p.y+ay/d*sp.range}}return reach(p.x+ax/PULL*sp.range,p.y+ay/PULL*sp.range,sp)}")
r("x=(mouse[0]-W/2)/Z+S.cam.x,y=(mouse[1]-H/2)/Z+S.cam.y-8;","[x,y]=floorAt(mouse[0],mouse[1],0);")
r("&&Math.abs(m.x-S.cam.x)<hw&&Math.abs(m.y-S.cam.y)<hh&&","&&onScreen(m.x,m.y)&&",2)
# the hero turns to what he shoots at
r("function castMain(t,m=1){const p=S.p,","function castMain(t,m=1){const p=S.p;p.aimX=t.x;p.aimY=t.y;p.aimT=.5;p.act='cast';p.actN=(p.actN|0)+1;const ")
r("p.lock=.28;p.recoil=1;","p.lock=.28;p.recoil=1;p.aimX=t.x;p.aimY=t.y;p.aimT=.55;p.act=sp.kind==='lob'?'throw':'cast';p.actN=(p.actN|0)+1;")
r("body:1,big:m.rare,","body:1,mt:m.type,mid:m.id,big:m.rare,")
# size, with a lower resolution when it gets slow
r("cv.width=W*DPR;cv.height=H*DPR;","cv.width=W*DPR;cv.height=H*DPR;fit();")
r("function size(){","let res3=1;function fit(){const c=$('gl');c.width=Math.round(W*DPR*res3);c.height=Math.round(H*DPR*res3)}\nfunction size(){")
r("else if(avg<.0185)qual=Math.min(1,qual+.004);FX.quality(qual)}","else if(avg<.0185)qual=Math.min(1,qual+.004);if(now-resT>1600){resT=now;if(avg>.0235&&res3>.55){res3*=.86;fit()}else if(avg<.0172&&res3<1&&resUp++>4){resUp=0;res3=Math.min(1,res3*1.1);fit()}}fpsN++;if(now-fpsT>800){$('fps').textContent=Math.round(fpsN*1000/(now-fpsT))+' fps'+(res3<.99?', '+Math.round(res3*100)+'% sharp':'');fpsN=0;fpsT=now}}")
r("let avg=.016,qual=1;","let avg=.016,qual=1,resT=0,resUp=0,fpsN=0,fpsT=0;")
r('<span id="saved"></span>','<span id="saved"></span>'); r('<div id="note"','<div id="fps" aria-hidden="true"></div><div id="note"')
r(".gem.on{","#fps{position:fixed;right:14px;bottom:4px;font-size:13px;color:#a89d8b99;pointer-events:none;z-index:1}#c{touch-action:none}\n.gem.on{")
r("res<70","res3<70")
# the right stick turns the camera while it is pressed in
r("  pad.move=null;\n  if(mode==='play'){","  pad.move=null;if(mode==='play'&&down[11]){pad.r3=(pad.r3||0)+1;const x=g.axes[2]||0,y=g.axes[3]||0;if(Math.abs(x)>.2){cam.want+=x*.052;pad.spun=1}if(Math.abs(y)>.5&&Math.abs(x)<.3){cam.wz=clamp(cam.wz*(1-y*.018),.62,1.9);pad.spun=1}}else{if(pad.r3&&!pad.spun&&pad.r3<22)snap();pad.r3=pad.spun=0}\n  if(mode==='play'){")
r("if(A_&&(aimer.id===null||aimer.id==='pad'))","if(A_&&!down[11]&&(aimer.id===null||aimer.id==='pad'))")
r("A controller works too.</span>","Hold Alt and move the mouse to turn the camera, scroll to zoom. On a controller, press the right stick in and turn it.</span>")
r("window.exile={T,FX,","window.exile={T,FX,cam,K3,get L3(){return L3},get HERO(){return HERO},get draws(){return{lights:LG.length,puffs:PF.length/12,lines:LN.length/12,flats:FL.length/12}},onScreen,floorAt,project,heroLook,")
r("function lob(fx,fy,x,y,sp,m,o={}){if(S.lobs.length<40&&!solid(x,y+FOOT))","function lob(fx,fy,x,y,sp,m,o={}){if(!los(fx,fy,x,y)){const d=Math.hypot(x-fx,y-fy)||1,ux=(x-fx)/d,uy=(y-fy)/d;let l=0;while(l<d&&!solid(fx+ux*(l+12),fy+uy*(l+12)+FOOT))l+=6;if(l<20)return;x=fx+ux*l;y=fy+uy*l} // a split bomb never lands behind a wall\n  if(S.lobs.length<40&&!solid(x,y+FOOT))")
i=s.index("      const bx=m.hx-m.x,by=m.hy-m.y,hd=Math.hypot(bx,by)");j=s.index("return}",i)+7
s=s[:i]+"""      // a sleeping pack strolls somewhere near home, stops, looks around, and picks a new spot
      if(k.tk!==S.tick){k.tk=S.tick;if(k.wait===undefined){k.wait=rnd(3);k.ox=k.oy=0}if(k.wait>0){k.wait-=dt;if(k.wait<=0){const a=rnd(TAU),r=rnd(130,40);k.ox=Math.cos(a)*r;k.oy=Math.sin(a)*r*.85;k.go=rnd(4.5,2.5)}}else if((k.go-=dt)<=0)k.wait=rnd(3.5,1)}
      m.breath=(m.breath||0)+dt;if(k.wait>0)return;const gx=m.hx+k.ox-m.x,gy=m.hy+k.oy-m.y,gd=Math.hypot(gx,gy);if(gd<8)return;const v=Math.min(34,gd*3)*(.85+.3*((m.id*.37)%1)),vx=gx/gd*v,vy=gy/gd*v;m.vx=vx;m.vy=vy;move(m,vx*dt,vy*dt,12);turn(m,vx,dt);m.walk+=v*dt*.07;return}"""+s[j:]
import sys;sys.path.insert(0,R_);import sndpatch;beachpatch.game(r);sndpatch.apply(r,None,None);iconpatch.game(r);import uipatch;uipatch.game(r);import uiart;uiart.game(r,uiart.assets());import systems;systems.game(r);import inventory;inventory.game(r);import skills;skills.game(r);skills.game2(r);import polish;polish.game(r);
if _os.environ.get('EXP'):
    import bigzone;bigzone.game(r);import interact;interact.game(r);import riggedfoe;riggedfoe.game(r);import texmodel;texmodel.game(r)
k=s.rindex('<script>');s=s[:k]+sndpatch.bank()+s[k:]
_os.makedirs(R_+'dist',exist_ok=True);open(R_+('dist/exp.html' if _os.environ.get('EXP') else 'dist/index.html'),'w').write(s); js=re.findall(r'<script>(.*?)</script>',s,re.S)[-1]; open('/tmp/p3.js','w').write(js); print(len(s)//1024,'KB'); print(subprocess.run(['node','--check','/tmp/p3.js'],capture_output=True,text=True).stderr[:900] or 'syntax ok')
fn=re.findall(r'^\s*(?:async )?function (\w+)',js,re.M); print('double functions',sorted({f for f in fn if fn.count(f)>1}))
