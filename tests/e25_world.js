// F25: breakables, chest and shrine in the experiment build.
const L=require('./lib3.js');(async()=>{const{b,p}=await L({w:1280,h:720,file:'exp.html'});let ok=0,bad=0;const t=(c,m)=>{c?ok++:bad++;console.log(c?'ok  ':'FAIL',m)};
await p.evaluate(()=>document.getElementById('go').click());await p.waitForTimeout(500);
for(const place of ['crypt','isle']){
 const r=await p.evaluate(place=>{const E=exile;E.V.run=null;E.V.top=12;E.V.map={tier:2,size:1,mods:[],place};E.openRun();const S=E.S;E.T.player.grace=1e9;
  for(const m of S.mobs){m.x=-9999;m.y=-9999}
  E.draw(TT+=17);E.step(1/60);const W=S.wo,o={brk:W.brk.length,chest:W.chest.length,shrine:W.shrine.length};
  const b0=W.brk.find(b=>!b.dead);const props0=E.L3.props.length;if(b0){S.p.x=b0.x;S.p.y=b0.y;E.step(1/60)}o.walked=b0&&b0.dead;o.propGone=E.L3.props.length===props0-1;
  const b1=W.brk.find(b=>!b.dead);if(b1){S.p.x=b1.x+400;S.p.y=b1.y;S.bolts.push({x:b1.x,y:b1.y,vx:0,vy:0,left:50,a:0,sp:E.BS?.main||{},m:1});E.step(1/60);o.shot=b1.dead;S.bolts.length=0}
  const c=W.chest[0];if(c){const d0=S.drops.length;S.p.x=c.x;S.p.y=c.y+30;E.step(1/60);o.chestOpen=c.open;o.lightOff=c.l&&c.l.i===0;o.chestDrops=S.drops.length-d0}
  const q=W.shrine[0];if(q){S.p.x=q.x;S.p.y=q.y+30;E.step(1/60);o.shr=S.shr&&S.shr.k;o.timer=!document.getElementById('shrt').hidden&&document.getElementById('shrt').textContent;for(let i=0;i<60*13;i++)E.step(1/60);o.faded=!S.shr}
  // a trip to the hideout and back builds the scene again: added things come back, broken ones stay gone
  const nAdd=W.add.length,deadOrig=W.brk.filter(b=>b.dead&&!b.added).length;E.toHaven();E.draw(TT+=17);E.back();E.draw(TT+=17);E.step(1/60);
  o.back=E.S===S&&W.add.every(p=>E.L3.props.includes(p))&&W.brk.filter(b=>b.dead&&!b.added).every(b=>!E.L3.props.some(p=>p.k===b.p.k&&Math.abs(p.X-b.p.X)<1e-4&&Math.abs(p.Y-b.p.Y)<1e-4));o.nAdd=nAdd;o.deadOrig=deadOrig;
  const live=W.brk.find(b=>!b.dead&&!b.added);if(live){S.p.x=live.x;S.p.y=live.y;E.step(1/60);o.liveAfter=live.dead&&!E.L3.props.includes(live.p)}
  return o},place);
 console.log(place,JSON.stringify(r));
 t(r.back,place+': after the hideout trip, added things are back and broken ones stay gone ('+r.nAdd+' added, '+r.deadOrig+' broken)');t(r.liveAfter!==false,place+': an original barrel still breaks after the trip');t(r.brk>=3,place+': at least 3 breakables ('+r.brk+')');t(r.walked&&r.propGone,place+': walking into one breaks it and the model goes');t(r.shot,place+': a bolt breaks one');
 t(r.lightOff,place+': the chest light goes out when opened');t(r.shrine!==1||/s$/.test(r.timer||''),place+': shrine timer shows ('+r.timer+')');t(r.chest===1&&r.chestOpen&&r.chestDrops>=4,place+': the chest opens and drops '+r.chestDrops);t(r.shrine===1?r.shr&&r.faded:true,place+': shrine '+(r.shrine?r.shr+', fades after 12 s':'none (room count)'))}
// the buffs do what they say
const f=await p.evaluate(()=>{const E=exile,S=E.S,m=S.mobs.find(m=>m.life>0&&!m.rare);m.life=m.max=1e6;S.shr=null;E.hitMob(m,100,0,0,null);const a=1e6-m.life;m.life=1e6;S.shr={k:'fury',t:5};E.hitMob(m,100,0,0,null);const bb=1e6-m.life;
 E.T.player.grace=0;S.p.hurt=9;S.p.life=100;S.shr=null;E.hurt(10,'x');const h1=100-S.p.life;S.p.hurt=9;S.p.life=100;S.shr={k:'ward',t:5};E.hurt(10,'x');const h2=100-S.p.life;return{a,bb,h1,h2}}).catch(e=>({err:e.message}));
console.log(JSON.stringify(f));t(f.bb>f.a*1.35,'fury: more damage');t(f.h2<f.h1*.6,'ward: half damage');
t(!p.errs.length,'no errors ('+p.errs.length+')');console.log(ok,'ok',bad,'failed');await b.close()})()
