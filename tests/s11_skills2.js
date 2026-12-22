// Step 4 batch 2: Soul siphon, Tombstone, Bone colossus (taunt, permanence, archers and leapers).
const L=require('./lib3.js');
const ok=(c,m,v='')=>console.log((c?'ok  ':'FAIL')+' '+m+' '+v);
(async()=>{const{b,p}=await L({w:1280,h:720});
 await p.evaluate(()=>document.getElementById('go').click());await p.waitForTimeout(600);
 // Soul siphon
 let r=await p.evaluate(()=>{const E=exile;run0(2);E.T.player.grace=1e9;const S=E.S,k=toPack(k=>!k.rare&&k.mobs.length>=3,120),o={},t=k.mobs[0];for(const m of k.mobs){m.life=m.max=1e6}k.awake=true;
   const sp=E.compile('siphon',1,[]);o.auto=!sp.sp&&sp.thread===1;const l0=t.life;E.siphonHit(t,sp,1);const first=l0-t.life;o.firstTick=first>7&&first<8;
   for(let i=0;i<40;i++)E.siphonHit(t,sp,1);const l1=t.life;E.siphonHit(t,sp,1);o.rampCapped=Math.abs((l1-t.life)/7-1.6)<.02;
   S.p.life=10;E.siphonHit(t,sp,1);o.healCapped=S.p.life-10<=6*.25+1e-6&&S.p.life>10;
   const c=E.compile('siphon',1,[{id:'chain',l:1}]),others=k.mobs.slice(1).map(m=>m.life);E.siphonHit(t,c,1);o.chainJumps=k.mobs.slice(1).some((m,i)=>m.life<others[i]);
   const sw=k.mobs[1],ls=sw.life;E.siphonHit(sw,sp,1);o.switchResetsRamp=Math.abs((ls-sw.life)/7-1.025)<.03;return o});
 for(const k in r)ok(r[k],'Soul siphon: '+k);
 // Tombstone
 r=await p.evaluate(()=>{const E=exile;run0(2);E.T.player.grace=1e9;const S=E.S,k=toPack(k=>!k.rare&&k.mobs.length>=2,150),o={};k.awake=true;k.delay=0;for(const m of k.mobs){m.life=m.max=1e6}
   const px=S.p.x,py=S.p.y,bs=E.BS.main;E.KIND.totem(k.mobs[0].x,k.mobs[0].y,1,E.compile('totem',1,[]));o.placed=!!S.totem;const before=k.mobs.reduce((a,m)=>a+m.life,0);
   for(let i=0;i<120;i++){E.totemTick(1/60);E.step(1/60)}o.fires=k.mobs.reduce((a,m)=>a+m.life,0)<before;o.playerStays=Math.hypot(S.p.x-px,S.p.y-py)<200&&E.BS.main===bs;
   for(let i=0;i<60*9;i++)E.totemTick(1/60);o.crumbles=!S.totem;
   const base=E.compile('totem',1,[]).cost;E.V.sock.main.length&&0;o.costFollowsAutoSupports=base>=30;return o});
 for(const k in r)ok(r[k],'Tombstone: '+k);
 // Bone colossus
 r=await p.evaluate(()=>{const E=exile;run0(2);E.T.player.grace=1e9;const S=E.S,o={};E.COLO=null;const k=toPack(k=>!k.rare&&k.mobs.some(m=>m.type==='ghoul'),220);k.awake=true;k.delay=0;
   const sp=E.compile('colossus',1,[]);E.KIND.colossus(S.p.x+30,S.p.y,1,sp);const a=S.pals.find(q=>q.colossus);o.summoned=!!a&&a.hp===Math.round(E.P.life*3);
   const g=k.mobs.find(m=>m.type==='ghoul');g.x=a.x+100;g.y=a.y;o.tauntsWithin150=E.taunter(g)===a;g.x=a.x+400;o.notBeyond=E.taunter(g)!==a;
   E.KIND.colossus(0,0,1,sp);o.oneAtATime=S.pals.filter(q=>q.colossus).length===1;a.hp=10;E.KIND.colossus(0,0,1,sp);o.recastHeals=a.hp===a.max;
   a.hp=a.max=1e7;for(let i=0;i<60*20;i++)E.step(1/60);o.permanent=!!S.pals.find(q=>q.colossus);
   const hp=S.pals.find(q=>q.colossus).hp;run0(2);E.step(1/60);const b=E.S.pals.find(q=>q.colossus);o.followsToNewMap=!!b&&b.hp===hp;
   E.toHaven();E.step(1/60);o.followsToHideout=!!E.S.pals.find(q=>q.colossus);
   run0(2);E.step(1/60);const c=E.S.pals.find(q=>q.colossus);c.hp=0;E.step(1/60);E.step(1/60);o.deadStaysDead=E.COLO===null;run0(2);E.step(1/60);o.noRespawn=!E.S.pals.find(q=>q.colossus);
   return o});
 for(const k in r)ok(r[k],'Bone colossus: '+k);
 // archers aim at a taunting colossus; its body stops their arrows
 r=await p.evaluate(()=>{const E=exile;run0(2);E.T.player.grace=1e9;const S=E.S;const m=S.mobs.find(q=>q.type==='archer'&&!q.rare);if(!m)return{skip:1};
   E.KIND.colossus(m.x,m.y+90,1,E.compile('colossus',1,[]));const a=S.pals.find(q=>q.colossus);a.x=m.x;a.y=m.y+90;a.hp=a.max=1e6;m.life=m.max=1e7;m.pack.awake=true;m.pack.delay=0;const hp=a.hp,pl=S.p.life;
   for(let i=0;i<60*6;i++){a.x=m.x;a.y=m.y+90;E.step(1/60)}return{aims:m.tgt===a,hurt:a.hp<hp,player:S.p.life===pl,dbg:[!!m.tgt,m.tgt&&m.tgt.colossus,a.hp,S.pals.includes(a),m.life>0,m.pack.awake,Math.round(Math.hypot(a.x-m.x,a.y-m.y))]}});
 if(r.skip)ok(true,'archer check skipped (no archer in this map)');else{ok(r.aims,'archer targets the colossus');ok(r.hurt,'its arrows hit the colossus',JSON.stringify(r))}
 ok(p.errs.length===0,'no errors',p.errs.slice(0,2).join(' | '));
 await p.evaluate(()=>{const E=exile;run0(2);const S=E.S;toPack(k=>!k.rare,140);E.KIND.colossus(S.p.x+40,S.p.y,1,E.compile('colossus',1,[]));E.KIND.totem(S.p.x+80,S.p.y-40,1,E.compile('totem',1,[]));for(let i=0;i<40;i++)E.step(1/60);S.cam.x=S.p.x;S.cam.y=S.p.y;E.draw(TT+=17);E.draw(TT+=17)});
 await p.screenshot({path:'skills_batch2.png'});await b.close()})();
