// Step 4 batch 1: Doom mark, Bone cage, Plague nova, Banshee wail.
const L=require('./lib3.js');
const ok=(c,m,v='')=>console.log((c?'ok  ':'FAIL')+' '+m+' '+v);
(async()=>{const{b,p}=await L({w:1280,h:720});
 await p.evaluate(()=>document.getElementById('go').click());await p.waitForTimeout(600);
 let r=await p.evaluate(()=>{const E=exile,o={},c=(id,s=[])=>E.compile(id,1,s.map(k=>({id:k,l:1})));
   o.costs=['mark','cage','nova','wail'].map(k=>c(k).cost).join(',');
   o.forkFreeOnMark=c('mark',['fork']).cost===c('mark').cost&&!c('mark',['fork']).fork;
   o.forkFreeOnCage=c('cage',['fork']).cost===c('cage').cost;
   o.wideOnCage=c('cage',['wide']).radius>c('cage').radius&&c('cage',['wide']).cost>c('cage').cost;
   o.hasteCheaperMark=c('mark',['haste']).cost<c('mark').cost;
   return o});
 ok(r.costs==='18,30,30,28','base mana costs 18, 30, 30, 28',r.costs);delete r.costs;for(const k in r)ok(r[k],k);
 // Doom mark
 r=await p.evaluate(()=>{const E=exile;run0(3);E.T.player.grace=1e9;const k=toPack(k=>!k.rare&&k.mobs.length>=3,150),S=E.S;for(const q of S.packs)if(q!==k){q.awake=false;for(const m of q.mobs)m.x+=5000}k.awake=true;k.delay=0;
   const pl=S.p,ms=k.mobs.filter(m=>E.los(pl.x,pl.y,m.x,m.y)).sort((a,b)=>Math.hypot(a.x-pl.x,a.y-pl.y)-Math.hypot(b.x-pl.x,b.y-pl.y)),far=ms[ms.length-1],o={};
   const sp=E.compile('mark',1,[]);E.KIND.mark(far.x,far.y,1,sp);E.newSkills(1/60);o.marked=far.doomT>0;
   const l0=far.life;far.life=1e6;E.hitMob(far,100,0,0,null,0,false);o.takes20more=Math.round(1e6-far.life)===120;far.life=l0;
   E.TMODE='smart';o.autoShootsMarked=E.autoTarget(pl,600)===far||!E.canHit_;
   for(let i=0;i<60*8;i++)E.newSkills(1/60);o.wearsOff=!(far.doomT>0)&&!S.marks.length;return o});
 for(const k in r)ok(r[k],'Doom mark: '+k);
 // Bone cage
 r=await p.evaluate(()=>{const E=exile;run0(3);E.T.player.grace=1e9;const S=E.S,k=toPack(k=>!k.rare&&k.mobs.length>=2,220),m=k.mobs[0],o={};k.awake=true;
   const sp=E.compile('cage',1,[]);E.KIND.cage(m.x,m.y,1,sp);const c=S.cages[0];m.x=c.x+200;m.y=c.y;E.newSkills(1/60);o.cantLeave=Math.hypot(m.x-c.x,m.y-c.y)<c.R;
   m.life=1e5;m.max=1e5;for(let i=0;i<40;i++){m.x=c.x+200;E.newSkills(1/60)}o.hurtWhilePushing=m.life<1e5;
   const rare=S.mobs.find(q=>q.rare);if(rare){E.KIND.cage(rare.x,rare.y,1,sp);const c2=S.cages[1];rare.x=c2.x+200;E.newSkills(1/60);o.rareNotTrapped=Math.hypot(rare.x-c2.x,rare.y-c2.y)>c2.R}
   for(let i=0;i<60*4;i++)E.newSkills(1/60);o.gone=!S.cages.length;return o});
 for(const k in r)ok(r[k],'Bone cage: '+k);
 // Plague nova
 r=await p.evaluate(()=>{const E=exile;run0(3);E.T.player.grace=1e9;const S=E.S,k=toPack(k=>!k.rare&&k.mobs.length>=2,60),m=k.mobs[0],o={};m.x=S.p.x+40;m.y=S.p.y;m.life=m.max=1e5;
   const sp=E.compile('nova',1,[]);for(let i=0;i<7;i++)E.KIND.nova(0,0,1,sp);o.maxFiveStacks=m.pois.length===5;o.noFirstHit=m.life===1e5;
   for(let i=0;i<60*2;i++)E.newSkills(1/60);const dealt=1e5-m.life;o.ticks=dealt>70&&dealt<90;o.dealt=Math.round(dealt);
   for(let i=0;i<60*3;i++)E.newSkills(1/60);o.expires=!m.pois.length;return o});
 ok(r.maxFiveStacks,'Plague nova: stacks cap at 5');ok(r.noFirstHit,'Plague nova: no first hit');ok(r.ticks,'Plague nova: 5 stacks do 40 a second (2 s)',r.dealt);ok(r.expires,'Plague nova: stacks run out after 4 s');
 // Banshee wail
 r=await p.evaluate(()=>{const E=exile;run0(3);E.T.player.grace=1e9;const S=E.S,k=toPack(k=>!k.rare&&k.mobs.length>=2,60),o={},a=k.mobs[0],bh=k.mobs[1];
   let ang=0;for(let i=0;i<16;i++){const t=i/16*6.283,x=S.p.x+Math.cos(t)*100,y=S.p.y+Math.sin(t)*100,x2=S.p.x-Math.cos(t)*100,y2=S.p.y-Math.sin(t)*100;if(E.los(S.p.x,S.p.y,x,y)&&!E.solid(x,y+12)&&!E.solid(x,y+40)&&E.los(S.p.x,S.p.y,x2,y2)){ang=t;break}}window.__ang=ang;
   a.x=S.p.x+Math.cos(ang)*100;a.y=S.p.y+Math.sin(ang)*100;bh.x=S.p.x-Math.cos(ang)*100;bh.y=S.p.y-Math.sin(ang)*100;a.life=a.max=bh.life=bh.max=1e5;const sp=E.compile('wail',1,[]);E.KIND.wail(S.p.x+Math.cos(ang)*150,S.p.y+Math.sin(ang)*150,1,sp);
   o.frontHit=a.life<1e5&&a.fear>0&&(a.kx*Math.cos(ang)+a.ky*Math.sin(ang))>100;o.behindSafe=bh.life===1e5&&!(bh.fear>0);
   const d0=Math.hypot(a.x-S.p.x,a.y-S.p.y);for(let i=0;i<30;i++)E.step(1/60);o.runsAway=Math.hypot(a.x-S.p.x,a.y-S.p.y)>d0+15;return o});
 for(const k in r)ok(r[k],'Banshee wail: '+k);
 // everything at once, for a while
 r=await p.evaluate(()=>{const E=exile;run0(3);E.T.player.grace=1e9;const S=E.S;toPack(k=>!k.rare,120);for(const id of['mark','cage','nova','wail']){const sp=E.compile(id,1,[{id:'echo',l:1}]);const m=S.mobs.find(q=>q.life>0);E.KIND[id](m.x,m.y,1,sp)}for(let i=0;i<300;i++){E.step(1/60);if(i%10==0)E.draw(TT+=170)}return true});
 ok(r&&p.errs.length===0,'all four together for 5 s, no errors',p.errs.slice(0,2).join(' | '));
 await p.evaluate(()=>{const E=exile,S=E.S;const m=S.mobs.find(q=>q.life>0);for(const id of['mark','cage'])E.KIND[id](m.x,m.y,1,E.compile(id,1,[]));E.KIND.nova(0,0,1,E.compile('nova',1,[]));for(let i=0;i<8;i++){E.step(1/60)}S.cam.x=S.p.x;S.cam.y=S.p.y;E.draw(TT+=17);E.draw(TT+=17)});
 await p.screenshot({path:'skills_batch1.png'});await b.close()})();
