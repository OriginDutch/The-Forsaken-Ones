# F25 experiment: a world you can touch. Only in the experiment build (EXP=1), never in the real game or the test copy.
# Barrels and crates break when you hit them or walk into them, one chest per zone opens when you reach it,
# and one shrine per zone gives you 12 seconds of haste, ward or fury.
JS = r"""
/* ---------- F25 experiment: things in the world you can break, open and touch ---------- */
const WO_BRK=/^(barrel|crate)$/,SHRINE={haste:{name:'Shrine of haste',txt:'You move 30% faster',c:[.55,.85,1]},ward:{name:'Shrine of warding',txt:'You take half damage',c:[.75,.7,1]},fury:{name:'Shrine of fury',txt:'You deal 40% more damage',c:[1,.45,.3]}};
function wobj(){const z=S.z;S.wo={brk:[],chest:[],shrine:[],add:[],lights:[]};S.woL3=L3;if(z.haven||!L3)return;
  for(const p of L3.props)if(WO_BRK.test(p.k))S.wo.brk.push({p,x:p.X*U,y:-p.Y*U,r:16});
  const rooms=z.rooms.filter(q=>q.kind==='main'||q.kind==='side'),free=(x,y)=>!blocked(x,y,16),
    add=(k,x,y,s)=>{const p={k,X:x/U,Y:-y/U,yaw:rnd(TAU),s:s||1};L3.props.push(p);S.wo.add.push(p);return p};
  for(const q of rooms)if(rnd()<.6){const n=2+(rnd(3)|0),cx=mid(q.cx)+rnd(1,-1)*q.w*C*.55,cy=mid(q.cy)+rnd(1,-1)*q.h*C*.55;
    for(let i=0;i<n;i++){const x=cx+rnd(44,-44),y=cy+rnd(44,-44);if(free(x,y)&&!S.wo.brk.some(b=>Math.hypot(b.x-x,b.y-y)<30))S.wo.brk.push({p:add(rnd()<.5?'barrel':'crate',x,y,.9),x,y,r:16,added:1})}}
  const side=rooms.filter(q=>q.kind==='side'),cq=side.length?side[rnd(side.length)|0]:rooms.at(-1);
  if(cq)for(let i=0;i<12;i++){const x=mid(cq.cx)+rnd(1,-1)*C,y=mid(cq.cy)+rnd(1,-1)*C;if(free(x,y)){const l={X:x/U,Y:-y/U,Z:.9,r:4,c:[1,.75,.3],i:2.4,s:5,fire:.3};L3.lights.push(l);S.wo.lights.push(l);S.wo.chest.push({p:add('stash',x,y,1.15),x,y,l,open:0});break}}
  const mq=rooms.filter(q=>q.kind==='main');
  if(mq.length>1){const q=mq[1+(rnd(mq.length-1)|0)];for(let i=0;i<12;i++){const x=mid(q.cx)+rnd(1,-1)*q.w*C*.5,y=mid(q.cy)+rnd(1,-1)*q.h*C*.5;if(free(x,y)){const k=Object.keys(SHRINE)[rnd(3)|0],l={X:x/U,Y:-y/U,Z:1.6,r:6,c:SHRINE[k].c,i:3.2,s:3,fire:0};L3.lights.push(l);S.wo.lights.push(l);S.wo.shrine.push({p:add('obelisk',x,y,.8),x,y,k,l,used:0});break}}}}
function woGone(p){const i=L3.props.indexOf(p);if(i>=0)L3.props.splice(i,1);const j=S.wo.add.indexOf(p);if(j>=0)S.wo.add.splice(j,1)}
function woRebind(){const W=S.wo;S.woL3=L3;const same=(a,b)=>a.k===b.k&&Math.abs(a.X-b.X)<1e-4&&Math.abs(a.Y-b.Y)<1e-4; // L3 was built again (back from the hideout)
  for(const b of W.brk)if(!b.added){const q=L3.props.find(p=>same(p,b.p));if(q){if(b.dead)L3.props.splice(L3.props.indexOf(q),1);else b.p=q}}
  L3.props.push(...W.add);L3.lights.push(...W.lights)}
function smash(b){b.dead=1;woGone(b.p);bits(12,b.x,b.y-6,'#7a5a3a',170,3.6);bits(5,b.x,b.y-6,'#b39066',120,2.4);S.shake=Math.min(11,S.shake+1.5);
  if(SFX.ok())SFX.play('candle_fall',{x:b.x,y:b.y,max:3,gap:.05,rate:rnd(1.15,.9)});
  const f=S.z.fine;if(f&&!b.added){const FC=C/4,FN=f.FN||N*4,Rr=hitR(b.p.k,10,b.p.s||1)||10,ci=Math.floor(b.x/FC),cj=Math.floor(b.y/FC),r=Math.ceil(Rr/FC)+1;for(let j=cj-r;j<=cj+r;j++)for(let i=ci-r;i<=ci+r;i++)if(i>=0&&j>=0&&i<FN&&j<FN&&Math.hypot((i+.5)*FC-b.x,(j+.5)*FC-b.y)<Rr)f.blk[j*FN+i]=0;if(ci>=0&&cj>=0&&ci<FN&&cj<FN)f.blk[cj*FN+ci]=0}
  const r=rnd(),at={x:b.x,y:b.y};if(r<.32)fall(at,{gold:Math.max(1,Math.round(3*HARD.gold*rnd(1.4,.6)*P.gold))});else if(r<.355)drop_(at,{orb:rnd()<.7?'wax':'hex'},1)}
function openChest(c){c.open=1;if(c.l)c.l.i=0;const at={x:c.x,y:c.y,rare:1},l=V.run?.tier||1,n=2+(rnd(3)|0);bits(16,c.x,c.y-14,'#f2d45c',150,2.6);S.say={t:2.4,c:'#f2d45c',s:'A chest springs open'};
  if(SFX.ok())SFX.play('gold_coins',{x:c.x,y:c.y});
  for(let i=0;i<n;i++){const x=rnd(),it=makeItem(l,x<.12*P.find?2:x<.6?1:0);if(shown(it))drop_(at,{item:it},grade(it))}
  for(let i=0;i<3;i++)fall(at,{gold:Math.max(1,Math.round(6*HARD.gold*rnd(1.3,.7)*P.gold))});if(rnd()<.35)drop_(at,{orb:rnd()<.6?'wax':'hex'},1)}
function useShrine(q){q.used=1;q.l.i=.35;const d=SHRINE[q.k];S.shr={k:q.k,t:12};S.say={t:3,c:'#'+d.c.map(v=>Math.round(v*255).toString(16).padStart(2,'0')).join(''),s:d.name+': '+d.txt.toLowerCase()+' for 12 seconds'};bits(18,q.x,q.y-20,'#bcd4ff',140,2.8);
  if(SFX.ok())SFX.play('skill_gem_level_up',{x:q.x,y:q.y})}
function woTick(dt){if(S.haven){if(shrEl)shrEl.hidden=true;return}if(!L3||L3.z!==S.z)return;if(S.woZ!==S.z){S.woZ=S.z;wobj()}else if(S.woL3!==L3)woRebind();const W=S.wo,p=S.p;if(!W||S.dead)return;
  for(const b of W.brk){if(b.dead)continue;let hit=Math.hypot(p.x-b.x,p.y-b.y)<b.r+T.player.r+2;if(hit)smash(b)}
  for(const c of W.chest)if(!c.open&&Math.hypot(p.x-c.x,p.y-c.y)<48)openChest(c);
  for(const q of W.shrine)if(!q.used&&Math.hypot(p.x-q.x,p.y-q.y)<46)useShrine(q);
  if(S.shr&&(S.shr.t-=dt)<=0){S.shr=null;if(!(S.say&&S.say.t>0))S.say={t:2,c:'#a89d8b',s:"The shrine's power fades"}}
  const h=SHRT();if(S.shr){const t=Math.ceil(S.shr.t)+' s',n=SHRINE[S.shr.k].name.replace('Shrine of ','');h.hidden=false;h.textContent=n[0].toUpperCase()+n.slice(1)+' · '+t}else h.hidden=true}
let shrEl=null;function SHRT(){if(!shrEl){shrEl=document.createElement('div');shrEl.id='shrt';shrEl.hidden=true;shrEl.style.cssText='position:fixed;left:50%;top:52px;transform:translateX(-50%);padding:4px 12px;border-radius:12px;background:#0b0a0fcc;border:1px solid #8fb4ff66;color:#bcd4ff;font:600 14px/1.3 system-ui,sans-serif;pointer-events:none;z-index:5';document.body.appendChild(shrEl)}return shrEl}
setInterval(()=>{if(shrEl&&(!S||S.haven||!S.shr))shrEl.hidden=true},300);
function woBolt(o){const W=S.wo;if(!W)return false;for(const b of W.brk)if(!b.dead&&Math.abs(o.x-b.x)<b.r+6&&Math.abs(o.y-b.y)<b.r+6){smash(b);return true}return false}
function woBlast(x,y,R){const W=S.wo;if(!W)return;for(const b of W.brk)if(!b.dead&&Math.hypot(b.x-x,b.y-y)<R+b.r)smash(b)}
"""
def game(r):
    r("function fresh(run){ let z,r;", JS + "function fresh(run){ let z,r;")
    r("function step(dt){if(!S.haven){newSkills(dt);", "function step(dt){if(!S.haven){woTick(dt);newSkills(dt);")
    r("function blast(x,y,sp,m,o={}){const R=o.R||sp.radius,big=sp.big&&!o.R;let k=0;", "function blast(x,y,sp,m,o={}){const R=o.R||sp.radius,big=sp.big&&!o.R;let k=0;woBlast(x,y,R);")
    r("function hitMob(m,n,a,push,sp,depth,direct){ if(m.life<=0)return false;", "function hitMob(m,n,a,push,sp,depth,direct){ if(m.life<=0)return false;if(S.shr?.k==='fury')n*=1.4;")
    r("p.life-=n*P.armor;", "p.life-=n*P.armor*(S.shr?.k==='ward'?.5:1);")
    r("pl.speed*sprint", "pl.speed*sprint*(S.shr?.k==='haste'?1.3:1)", 2)
    r("if(hit){if(impact(b,hit))S.bolts.push(b)}else if(b.left<=0||sight(b.x,b.y+FOOT))", "if(hit){if(impact(b,hit))S.bolts.push(b)}else if(woBolt(b))bits(4,b.x,b.y,FX.of(b.sp).hot,80);else if(b.left<=0||sight(b.x,b.y+FOOT))")
    r("window.exile={", "window.exile={hurt,")
