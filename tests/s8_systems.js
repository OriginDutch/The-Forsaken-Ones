// Step 2 systems: targeting modes and focus, summoned enemies give nothing, boss camera, edge warnings, taunt.
const L=require('./lib3.js');
const ok=(c,m,v='')=>console.log((c?'ok  ':'FAIL')+' '+m+' '+v);
(async()=>{const{b,p}=await L({w:1280,h:720});
 await p.evaluate(()=>document.getElementById('go').click());await p.waitForTimeout(600);
 // a run with an awake pack in front of us
 let r=await p.evaluate(()=>{const E=exile;run0(3);const k=toPack(k=>!k.rare&&k.mobs.length>=3,150);const S=E.S;for(const q of S.packs)if(q!==k){q.awake=false;for(const m of q.mobs){m.x+=5000}}k.mobs.forEach(m=>m.pack.awake=true);vid(4);const pl=S.p,ms=k.mobs.filter(m=>E.los(pl.x,pl.y,m.x,m.y)&&E.onScreen(m.x,m.y)).sort((a,b)=>Math.hypot(a.x-pl.x,a.y-pl.y)-Math.hypot(b.x-pl.x,b.y-pl.y));
   if(ms.length<2)return{skip:ms.length};const near=ms[0],far=ms[ms.length-1],o={};
   E.TMODE='smart';o.smartNear=E.autoTarget(pl,600)===near;
   far.doomT=5;o.smartDoom=E.autoTarget(pl,600)===far;
   E.TMODE='nearest';o.nearestIgnoresDoom=E.autoTarget(pl,600)===near;far.doomT=0;
   E.TMODE='smart';far.prio=1;o.smartPrio=E.autoTarget(pl,600)===far;far.prio=0;
   near.lid=Math.atan2(pl.y-near.y,pl.x-near.x);o.shieldSkipped=E.autoTarget(pl,600)!==near;near.lid=null;
   E.TMODE='manual';S.focus=null;o.manualNone=E.autoTarget(pl,600)===null;
   o.focusAt=E.focusAt(far.x,far.y-4)&&S.focus===far;o.manualFocus=E.autoTarget(pl,600)===far;
   E.TMODE='smart';o.focusBeatsSmart=E.autoTarget(pl,600)===far;
   E.cycleFocus();o.cycle=S.focus&&S.focus!==far;
   E.kill(S.focus,0,0,null,0);o.focusClearedOnKill=S.focus===null;
   return o});
 if(r.skip!==undefined)ok(false,'needs two enemies in sight',r.skip);else for(const k in r)ok(r[k],'targeting: '+k);
 // a click on an enemy focuses it
 r=await p.evaluate(()=>{const E=exile,S=E.S;S.focus=null;const m=S.mobs.find(m=>m.life>0&&m.pack.awake&&E.onScreen(m.x,m.y));if(!m)return null;const q=E.project(m.x/E.T.U||0,0,0);return{id:m.id}});
 r=await p.evaluate(()=>{const E=exile,S=E.S,m=S.mobs.find(m=>m.life>0&&m.pack.awake&&E.onScreen(m.x,m.y));window.__m=m;let best=null,bd=1e9;for(let y=40;y<E.H-40;y+=8)for(let x=40;x<E.W-40;x+=8){const f=E.floorAt(x,y,0),d=Math.hypot(f[0]-m.x,f[1]-m.y);if(d<bd){bd=d;best=[x,y]}}return best});
 if(r){await p.mouse.move(r[0],r[1]);await p.mouse.down();await p.mouse.up();const f=await p.evaluate(()=>exile.S.focus===window.__m);ok(f,'click on an enemy focuses it')}
 // the settings button cycles and remembers
 r=await p.evaluate(()=>{const b=document.getElementById('tgt'),o=[];for(let i=0;i<3;i++){b.click();o.push(b.textContent+'|'+localStorage.getItem('exile.target'))}return o});
 ok(r[0].includes('Nearest')&&r[1].includes('Manual')&&r[2].includes('Smart')&&r[2].endsWith('smart'),'settings button cycles and saves',r.join(' / '));
 // summoned enemies give nothing
 r=await p.evaluate(()=>{const E=exile,S=E.S,m=S.mobs.find(m=>m.life>0);m.raised=1;S.p.flask=0;S.p.mflask=0;const d=S.drops.length;E.kill(m,0,0,null,0);return{f:S.p.flask,mf:S.p.mflask,drops:S.drops.length-d}});
 ok(r.f===0&&r.mf===0&&r.drops===0,'a summoned enemy gives no flask charge and no loot',JSON.stringify(r));
 r=await p.evaluate(()=>{const E=exile;run0(3);const S=E.S,m=S.mobs.find(m=>m.life>0&&!m.rare&&!m.raised);m.life=0;S.p.flask=0;E.kill(m,0,0,null,0);return S.p.flask});
 ok(r>0,'a normal enemy still fills the flask',r);
 // taunt: a taunting minion pulls plain melee enemies
 r=await p.evaluate(()=>{const E=exile;run0(3);const S=E.S;E.T.player.grace=1e9;const k=toPack(k=>!k.rare&&k.mobs.filter(m=>m.type==='ghoul').length>=2,160);k.awake=true;k.delay=0;
   const g=k.mobs.find(m=>m.type==='ghoul'),pl=S.p,ax=(g.x+pl.x)/2,ay=(g.y+pl.y)/2;E.servant(ax,ay,{life:999,chain:0,dmg:0,radius:0,push:0},0,null,1);const a=S.pals[S.pals.length-1];a.taunt=1;a.life=999;a.up=0;
   const t0=E.taunter(g);const lp=pl.life;for(let i=0;i<240;i++)E.step(1/60);return{picks:t0===a,palHurt:a.life<999,dGhoulPal:Math.round(Math.hypot(g.x-a.x,g.y-a.y)),playerLife:pl.life===lp}});
 ok(r.picks,'a plain ghoul picks the taunting minion');ok(r.palHurt,'the ghoul hits the minion',JSON.stringify(r));
 r=await p.evaluate(()=>{const E=exile,S=E.S,m=S.mobs.find(m=>m.rare);return m?E.taunter(m)===null:true});ok(r,'rares ignore taunt');
 // boss camera
 r=await p.evaluate(()=>{const E=exile,S=E.S;S.pals.length=0;const m=S.mobs.find(m=>m.life>0);m.boss=1;m.life=m.max=1e7;m.pack.awake=true;S.p.x=m.x+120;S.p.y=m.y;S.p.grace=1e9;for(let i=0;i<180;i++){E.step(1/60);if(i%6==0)E.draw(TT+=100)}const z=E.bossZ;m.boss=0;for(let i=0;i<240;i++){E.step(1/60);if(i%6==0)E.draw(TT+=100)}return[z,E.bossZ]});
 ok(Math.abs(r[0]-1/1.15)<.02&&r[1]>.98,'boss camera zooms out 15% and back',r.map(v=>v.toFixed(3)).join(' -> '));
 // edge warning: a slam off-screen draws a red arrow on the edge
 r=await p.evaluate(()=>{const E=exile,S=E.S;S.slams.push({x:S.p.x+2400,y:S.p.y,R:108,t:.8,d:.85,dmg:0,who:'test'});E.draw(TT+=16);const c=document.getElementById('c'),g=c.getContext('2d'),w=c.width,h=c.height,d=g.getImageData(0,0,w,h).data;let red=0,mid=0;for(let y=0;y<h;y+=2)for(let x=0;x<w;x+=2){const i=(y*w+x)*4;if(d[i]>200&&d[i+1]<110&&d[i+2]<90&&d[i+3]>150){if(x<60||x>w-60||y<60||y>h-60)red++;else mid++}}S.slams.length=0;return{red,mid}});
 ok(r.red>20,'off-screen slam shows a red arrow on the screen edge',JSON.stringify(r));
 ok(p.errs.length===0,'no errors',p.errs.slice(0,2).join(' | '));await b.close()})();
