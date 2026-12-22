// Step 3: backpack with footprints, stash chest, trader sells gear, Sister Vey does gems, orbs from the inventory, loot filter in settings.
const L=require('./lib3.js');
const ok=(c,m,v='')=>console.log((c?'ok  ':'FAIL')+' '+m+' '+v);
(async()=>{
for(const dev of[{w:1280,h:720,n:'pc'},{w:844,h:390,touch:1,dpr:2,n:'phone'}]){const{b,p}=await L(dev);
 await p.evaluate(()=>document.getElementById('go').click());await p.waitForTimeout(600);
 let r=await p.evaluate(()=>{const E=exile,V=E.V,o={};
   // banking: loot goes into the backpack, overflow to the stash
   E.openRun();const R=E.V.run;for(let i=0;i<7;i++)R.items.push({...E.makeItem(3,1),k:'chest',m:[]});R.items.push({...E.makeItem(3,1),k:'ring',m:[]});
   E.goHome();const bag=E.V.items.filter(i=>i.bag),st=E.V.items.filter(i=>!i.bag&&!Object.values(E.V.eq).includes(i.u));
   o.sixChestsInBag=bag.filter(i=>i.k==='chest').length===6;o.seventhToStash=st.filter(i=>i.k==='chest').length===1;o.ringFits=bag.some(i=>i.k==='ring');
   o.noOverlap=(()=>{const g=new Set();for(const it of bag){const[w,h]={chest:[2,3],ring:[1,1]}[it.k];for(let y=0;y<h;y++)for(let x=0;x<w;x++){const k=(it.by+y)+','+(it.bx+x);if(g.has(k))return false;g.add(k)}}return true})();
   // wear from the backpack, the old one comes back
   const a=bag.find(i=>i.k==='chest');E.pickI=a.u;E.ACT.wear({k:'chest'});o.wornLeavesBag=!a.bag&&E.V.eq.chest===a.u;
   const c=bag.find(i=>i.k==='chest'&&i!==a);E.pickI=c.u;E.ACT.wear({k:'chest'});o.oldBackToBag=!!a.bag&&E.V.eq.chest===c.u;
   // a broken save gets fixed: overlapping items go to the stash; an old save puts everything in the stash
   const v=JSON.parse(JSON.stringify(E.V));for(const it of v.items)if(it.bag){it.bx=0;it.by=0}const f=E.clean(v);o.overlapFixed=f.items.filter(i=>i.bag).length===1;
   const old=JSON.parse(JSON.stringify(E.V));for(const it of old.items){delete it.bag;delete it.bx;delete it.by}const f2=E.clean(old);o.oldSaveToStash=f2.items.every(i=>!i.bag);
   // orbs from the inventory: pick the orb, then the item
   E.V.orbs.wax=2;const n=E.V.items.find(i=>i.r===1&&i.bag&&!Object.values(E.V.eq).includes(i.u));E.tab='gear';E.hideout();E.ACT.orbsel({k:'wax'});o.orbSelected=E.orbSel==='wax';E.ACT.ipick({u:String(n.u)});o.orbMadeRare=n.r===2&&E.V.orbs.wax===1&&E.orbSel===null;
   return o});
 for(const k in r)ok(r[k],dev.n+' '+k);
 // the trader sells gear; on PC your inventory opens next to him
 r=await p.evaluate(()=>{const E=exile,S=E.S,o={};E.V.gold=5000;const d=S.z.npcs.find(n=>n.k==='npc_trader');S.p.x=d.x;S.p.y=d.y+50;exile.vid?0:0;E.openNpc_(d);
   o.sixGear=E.V.gshop.length===6&&E.V.gshop.every(q=>q.it&&q.it.k);o.noGemsAtTrader=!document.querySelector('#tab [data-do="buy"]');
   const g0=E.V.gold,n0=E.V.items.length;document.querySelector('#tab [data-do="gbuy"]').click();o.bought=E.V.items.length===n0+1&&E.V.gold<g0;
   o.cpan=!document.getElementById('cpan').hidden&&document.getElementById('cpan').offsetWidth>0;o.sideLeft=document.getElementById('hide').classList.contains('side-l');return o});
 for(const k in r){if(k==='cpan')ok(dev.n==='pc'?r[k]:!r[k],dev.n+' inventory panel next to the trader '+(dev.n==='pc'?'shown':'hidden on phone'));else ok(r[k],dev.n+' trader '+k)}
 if(dev.n==='phone'){r=await p.evaluate(()=>{const b=document.querySelector('#tab [data-do="pinv"][data-v="1"]');if(!b)return false;b.click();return !!document.querySelector('#tab .bag')});ok(r,'phone trader window switches to your inventory')}
 // Sister Vey: gem shop, levelling only at her
 r=await p.evaluate(()=>{const E=exile,S=E.S,o={};E.ovClose();E.V.gold=5000;const q=E.V.gems[0],l=q.l;E.pick=q.u;o.noLevelAway=typeof E.ACT.lvl({})==='string'&&q.l===l;
   const d=S.z.npcs.find(n=>n.k==='npc_mystic');S.p.x=d.x;S.p.y=d.y+50;E.openNpc_(d);o.shopHere=!!document.querySelector('#tab [data-do="buy"]');o.left=document.getElementById('hide').classList.contains('side-l');E.pick=q.u;E.ACT.lvl({});o.levelHere=q.l===l+1;return o});
 for(const k in r)ok(r[k],dev.n+' Vey '+k);
 // the stash chest
 r=await p.evaluate(()=>{const E=exile,S=E.S,o={};E.ovClose();const d=S.z.npcs.find(n=>n.k==='stash_chest');o.chest=!!d;if(!d)return o;S.p.x=d.x;S.p.y=d.y+50;E.openNpc_(d);o.tabs=document.querySelectorAll('#tab [data-do="stab"]').length===3;
   const it=E.V.items.find(i=>i.bag&&!Object.values(E.V.eq).includes(i.u));E.pickI=it.u;E.ACT.tostash();o.toStash=!it.bag;E.pickI=it.u;E.ACT.tobag();o.toBag=!!it.bag;
   E.ACT.stab({k:'gems'});E.hideout();o.gemsTab=!!document.querySelector('#tab .stash');E.ACT.stab({k:'items'});return o});
 for(const k in r)ok(r[k],dev.n+' stash '+k);
 await p.screenshot({path:`inv_${dev.n}_stash.png`});
 r=await p.evaluate(()=>{const E=exile,S=E.S;E.ovClose();const d=S.z.npcs.find(n=>n.k==='npc_trader');E.openNpc_(d);return 1});await p.screenshot({path:`inv_${dev.n}_trader.png`});
 r=await p.evaluate(()=>{const E=exile;E.ovClose();E.ovToggle('gear');return document.querySelector('#tabs [data-t="gear"]').textContent});ok(r==='Inventory',dev.n+' tab is called Inventory',r);
 await p.screenshot({path:`inv_${dev.n}_inventory.png`});
 // loot filter in the settings
 r=await p.evaluate(()=>{const b=document.getElementById('lf'),o=[];for(let i=0;i<4;i++){b.click();o.push(exile.V.filter)}return o.join(',')});ok(r==='0,1,2,-1','loot filter button cycles',r);
 ok(p.errs.length===0,dev.n+' no errors',p.errs.slice(0,2).join(' | '));await b.close()}})();
