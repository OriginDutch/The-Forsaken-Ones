# Step 3: items and inventory (decided 21 Dec 2026, design doc "Loot and items" and "Menus and windows").
# - Character panel tabs: Inventory, Gems, Passives. Inventory = paper doll + a 12 by 5 backpack with real item footprints.
# - The stash is the chest in the hideout, with tabs for items, gems and currency, and a sort button.
# - Odo the trader sells gear only (and buys what you sell); Sister Vey sells gems, levels them and sells sockets and skill slots.
# - Orbs are used from the inventory: pick the orb, then the item.
# - The loot filter moves to the settings (pause screen).
# - On PC the trader and the stash open with your inventory on the right; on phone one sheet at a time with a switch.
EARLY = r"""
// ---- the backpack: 12 by 5, items take their real size ----
var BW=12,BH=5,FP={weapon:[1,3],off:[2,2],head:[2,2],chest:[2,3],gloves:[2,2],boots:[2,2],belt:[2,1],amulet:[1,1],ring:[1,1]};
function fp(it){return FP[it.k]||[1,1]}
function fits(it,x,y,g){const[w,h]=fp(it);if(x<0||y<0||x+w>BW||y+h>BH)return false;for(let j=0;j<h;j++)for(let i=0;i<w;i++)if(g[(y+j)*BW+x+i])return false;return true}
function mark(it,g){const[w,h]=fp(it);for(let j=0;j<h;j++)for(let i=0;i<w;i++)g[(it.by+j)*BW+it.bx+i]=it.u}
function bagGrid(list,wornSet,skip){const g=new Array(BW*BH).fill(0);for(const it of list)if(it.bag&&!wornSet.has(it.u)&&it!==skip)mark(it,g);return g}
// keeps a loaded save honest: anything that overlaps or sticks out goes to the stash
function fixBagOf(o){const ws=new Set(Object.values(o.eq).filter(Boolean)),g=new Array(BW*BH).fill(0);for(const it of o.items){if(!it.bag)continue;if(ws.has(it.u)||!fits(it,it.bx,it.by,g)){it.bag=0;delete it.bx;delete it.by;continue}mark(it,g)}}
const cleanItem=q=>{const o=cleanItem0(q);if(o&&q.bag&&Number.isFinite(q.bx)&&Number.isFinite(q.by)){o.bag=1;o.bx=q.bx|0;o.by=q.by|0}return o};
"""

LATE = r"""
/* ---------- inventory, stash, trader, gem cutter ---------- */
const wornSet=()=>new Set(Object.values(V.eq).filter(Boolean));
function toBag(it){const g=bagGrid(V.items,wornSet(),it);for(let x=0;x<BW;x++)for(let y=0;y<BH;y++)if(fits(it,x,y,g)){it.bag=1;it.bx=x;it.by=y;return true}return false}
function toStash(it){it.bag=0;delete it.bx;delete it.by}
const bagRoom=it=>{const g=bagGrid(V.items,wornSet(),it);for(let x=0;x<BW;x++)for(let y=0;y<BH;y++)if(fits(it,x,y,g))return true;return false};
const atVey=()=>ovl&&ovNpc&&ovNpc.k==='npc_mystic';
let orbSel=null,stab='items',pinv=false;
function itPic(it){return'<img class="ipic" alt="" src="'+UI_SLOT[it.k]+'">'}
const curRow=()=>`<div class="cur">${Object.keys(ORB).map(k=>`<button class="orbb${orbSel===k?' on':''}" data-do="orbsel" data-k="${k}" ${V.orbs[k]?'':'disabled'} aria-label="${ORB[k].name}: ${ORB[k].txt}" title="${ORB[k].name}: ${ORB[k].txt}"><span class="gem" style="--c:${ORB[k].col}">${gico(k,ORB[k].col)}</span><b>${V.orbs[k]}</b><small>${ORB[k].name}</small></button>`).join('')}</div>`;
function bagHtml(){const ws=wornSet();let h='<div class="bag" role="grid" aria-label="Backpack, 12 by 5">';for(let i=0;i<BW*BH;i++)h+='<i></i>';
  for(const it of V.items){if(!it.bag||ws.has(it.u))continue;const[w,hh]=fp(it);h+=`<button class="bit r${it.q?3:it.r}${pickI===it.u?' on':''}${better(it)?' up':''}" data-do="ipick" data-u="${it.u}" style="left:${it.bx/BW*100}%;top:${it.by/BH*100}%;width:${w/BW*100}%;height:${hh/BH*100}%;--c:${itCol(it)}" aria-label="${itName(it)}">${itPic(it)}</button>`}return h+'</div>'}
TAB.gear=()=>{const G=gearSum(),sum=Object.keys(MODS_).filter(i=>G[i]>0).map(i=>MODS_[i].t(G[i])),r=V.run;
  return`<div><div class="doll">${EQ.map(k=>{const it=V.eq[k]&&itemBy(V.eq[k]);return`<div>${it?itBtn(it):`<span class="gem it hole"><img alt="" src="${UI_SLOT[kindOf(k)]}"></span>`}<small>${KIND_[kindOf(k)].name}</small></div>`}).join('')}</div>
    <p class="hint">${sum.length?sum.map((t,i)=>i?low(t):t).join(', ')+'.':'You wear nothing. Very brave.'}</p>
    <h3>Backpack</h3>${bagHtml()}${orbSel?`<p class="hint pickorb">Now pick the item for ${ORB[orbSel].name}. Pick the orb again to stop.</p>`:''}
    <h3>Currency</h3>${curRow()}
    ${r&&(r.items.length||r.gold||r.gems.length)?`<p class="hint">On you, not banked yet: ${[r.gold&&r.gold+' gold',r.gems.length&&plural(r.gems.length,'gem'),r.items.length&&plural(r.items.length,'item')].filter(Boolean).join(', ')}. Portal home to keep it.</p>`:''}</div>`};
// the stash: the chest in the hideout
const stashItems=()=>{const l=loose().filter(i=>!i.bag);return V.ssort?l.sort((a,b)=>EQ.indexOf(a.k==='ring'?'ring1':a.k)-EQ.indexOf(b.k==='ring'?'ring1':b.k)||grade(b)-grade(a)||score(b)-score(a)):l};
TAB.stash=()=>{const tabs=`<div class="seg">${[['items','Items'],['gems','Gems'],['cur','Currency']].map(([k,n])=>`<button data-do="stab" data-k="${k}" aria-pressed="${stab===k}">${n}</button>`).join('')}</div>`;
  if(stab==='gems'){const free=V.gems.filter(q=>!inUse(q.u)).sort((a,b)=>isSkill(b.id)-isSkill(a.id)||a.id.localeCompare(b.id)||b.l-a.l);return tabs+`<p class="hint">Three of the same gem and level merge into one a level higher. A gold dot means you have three.</p><div class="stash">${free.map(q=>gemBtn(q)).join('')||'<p>No loose gems.</p>'}</div>`}
  if(stab==='cur')return tabs+`<p class="hint">Pick an orb, then an item in your backpack or stash.</p>${curRow()}<p>${V.gold} gold.</p>`;
  const l=stashItems(),junk=cheap();
  return tabs+`<div class="row sortrow"><span class="hint">${plural(l.length,'item')}, up to 150. ${l.length?'An arrow means it beats what you wear.':''}</span><button class="q" data-do="ssort">Sort by ${V.ssort?'value':'slot'}</button></div><div class="stash">${l.map(i=>itBtn(i)).join('')||'<p>Empty. Items you pick up land in your backpack; move them here from there.</p>'}</div>
    ${junk.length?`<button class="q wide" data-do="sellall">${sure?'Tap again to sell them':`Sell ${junk.length} normal and magic for ${junk.reduce((a,i)=>a+itSell(i),0)} gold`}</button>`:''}`};
// Odo sells gear only
const gemShop=TAB.vendor;
const gPrice=it=>Math.max(15,Math.round(itSell(it)*6/5)*5);
function gstock(){V.gshop=Array.from({length:6},(_,i)=>{const it=makeItem(V.top+(rnd()<.4?1:0),i<2?2:rnd()<.3?2:1);return{it,c:gPrice(it),sold:false}})}
const groll=()=>Math.round(20*1.6**(V.grolls||0)/5)*5;
TAB.vendor=()=>{if(!V.gshop||!V.gshop.length)gstock();const c=groll();return V.gshop.map((q,i)=>{const it=q.it;return`<div class="line"><span class="gem it" style="--c:${itCol(it)}">${itPic(it)}</span><span><b style="color:${itCol(it)}">${itName(it)}</b>${it.m.map(m=>MODS_[m.i].t(modV(it,m))).join(', ')||RAR[it.r].name+' '+baseName(it).toLowerCase()}</span><button data-do="gbuy" data-i="${i}" ${q.sold||V.gold<q.c?'disabled':''}>${q.sold?'Sold':q.c+' gold'}</button></div>`}).join('')+
  `<div><button class="q wide" data-do="groll" ${V.gold<c?'disabled':''}>New stock for ${c} gold</button><p>Killing the boss refreshes the stock for free. To sell, pick an item in your backpack.</p></div>`};
// Sister Vey: the gem shop sits on top of the gems window when you talk to her
{const g0=TAB.gems;TAB.gems=()=>atVey()?`<div><h3>Gems for sale</h3>${gemShop()}</div>`+g0():g0()}
for(const k of['lvl','slot','skslot']){const f=ACT[k];ACT[k]=d=>atVey()?f(d):'Sister Vey does that, in the hideout'}
// phone: one sheet at a time, with a switch between the trader or stash and your inventory
for(const k of['vendor','stash']){const f=TAB[k];TAB[k]=()=>{if(!coarse||!ovNpc)return f();const sw=`<div class="seg two"><button data-do="pinv" data-v="0" aria-pressed="${!pinv}">${k==='vendor'?'Odo':'Stash'}</button><button data-do="pinv" data-v="1" aria-pressed="${pinv}">Your inventory</button></div>`;return sw+(pinv?TAB.gear():f())}}
Object.assign(ACT,{
  orbsel:d=>{orbSel=orbSel===d.k?null:d.k;return''},
  stab:d=>{stab=d.k;pick=pickI=null},
  ssort:()=>{V.ssort=V.ssort?0:1},
  pinv:d=>{pinv=d.v==='1';pickI=null},
  tobag:()=>{const it=itemBy(pickI);if(!it||worn(it.u))return;return toBag(it)?'Moved to your backpack':'Your backpack is full'},
  tostash:()=>{const it=itemBy(pickI);if(!it||worn(it.u))return;toStash(it);return'Moved to the stash'},
  gbuy:d=>{const q=V.gshop[+d.i];if(!q||q.sold||V.gold<q.c)return;V.gold-=q.c;q.sold=true;const it={...q.it,u:V.next++};V.items.push(it);snd.coin();return toBag(it)?itName(it)+' is in your backpack':(toStash(it),itName(it)+' went to the stash, your backpack is full')},
  groll:()=>{const c=groll();if(V.gold<c)return;V.gold-=c;V.grolls=(V.grolls||0)+1;gstock();snd.coin()}});
{const ip=ACT.ipick;ACT.ipick=d=>{if(orbSel){const k=orbSel;orbSel=null;pickI=+d.u;return ACT.orb({k})||ORB[k].name+' does nothing to that item'}return ip(d)}}
{const st=stock;stock=function(){st();gstock();V.grolls=0}}
// the inventory next to the trader and the stash, on PC
const CP=(()=>{const c=document.createElement('div');c.id='cpan';c.hidden=true;c.innerHTML='<header><h2>Inventory</h2><span class="g"></span></header><div class="body"></div>';$('hide').after(c);
  c.addEventListener('click',e=>{const b=e.target.closest('[data-do]');if(!b||b.disabled)return;audio();const k=b.dataset.do,t=ACT[k](b.dataset)||'';if(!['drop','isell','sellall'].includes(k))sure=false;if(k!=='pick'&&k!=='ipick')store();hideout(t)});return c})();
function cpanSync(){const on=ovl&&!coarse&&ovNpc&&['npc_trader','stash_chest'].includes(ovNpc.k);CP.hidden=!on;if(!on)return;const b=CP.querySelector('.body'),y=b.scrollTop;CP.querySelector('.g').textContent=V.gold+' gold';b.innerHTML=TAB.gear();b.scrollTop=y}
{const c0=ovClose;ovClose=function(){c0();orbSel=null;pinv=false;cpanSync()}}
// the loot filter lives in the settings now
const FILT=[[-1,'Auto'],[0,'All'],[1,'Magic and up'],[2,'Rare and up']];
function lfLabel(){const b=$('lf');if(b)b.textContent='Loot filter: '+FILT.find(f=>f[0]===V.filter)[1]}
$('lf').onclick=()=>{const i=FILT.findIndex(f=>f[0]===V.filter);V.filter=FILT[(i+1)%FILT.length][0];store();lfLabel()};lfLabel();
"""

CSS = r"""<style>
.bag{position:relative;display:grid;grid-template-columns:repeat(12,1fr);grid-template-rows:repeat(5,1fr);aspect-ratio:12/5;width:100%;gap:2px;margin:6px 0 10px;background:#0a0708;padding:2px;border:1px solid #3a2c22}
.bag>i{background:var(--u-cell) center/cover;box-shadow:inset 0 0 0 1px #000,inset 0 0 8px #000;opacity:.8}
.bag .bit{position:absolute;padding:2px;min-height:0!important;border:1px solid color-mix(in srgb,var(--c) 70%,#000)!important;background:radial-gradient(circle at 50% 45%,color-mix(in srgb,var(--c) 22%,#120d0e),#0d0a0bee)!important;border-radius:2px!important;display:grid;place-items:center;box-sizing:border-box}
.bag .bit img,.gem.it img.ipic{max-width:86%;max-height:86%;object-fit:contain;filter:drop-shadow(0 2px 2px #000)}
.gem.it img.ipic{width:72%;height:72%}
.bag .bit.on,.cur .orbb.on{outline:2px solid #86f2d6;outline-offset:1px;z-index:2}
.bag .bit.up::before{content:"";position:absolute;top:-4px;right:-4px;border:6px solid #0000;border-bottom:8px solid #86f2d6;border-top:0}
.bag .bit.r3{box-shadow:0 0 10px color-mix(in srgb,var(--c) 60%,#0000)}
.cur{display:flex;flex-wrap:wrap;gap:8px;margin:4px 0 10px}
.cur .orbb{display:flex;align-items:center;gap:6px;min-height:46px!important;padding:2px 10px 2px 2px!important;background:#140f10!important;border:1px solid #3a2c22!important;border-image:none!important;color:var(--bone)!important}
.cur .orbb .gem{width:38px!important;height:38px!important;min-height:38px!important}.cur .orbb b{font-size:16px}.cur .orbb small{color:var(--dim);font-size:14px}
.cur .orbb:disabled{opacity:.45}
.pickorb{color:#86f2d6!important}
.sortrow{justify-content:space-between!important;align-items:center;margin:0 0 6px!important}.sortrow .hint{flex:1}
.seg.two{grid-template-columns:1fr 1fr}
#cpan[hidden]{display:none!important}
#cpan{position:fixed;z-index:20;top:16px;bottom:16px;right:16px;width:min(520px,40%);display:flex;flex-direction:column;background:linear-gradient(#0c090add,#0c090add),var(--u-bg) 0 0/256px;background-clip:padding-box;border:28px solid #0000;border-image:var(--u-frame) 32/28px/4px stretch;filter:drop-shadow(0 12px 30px #000c)}
#cpan header{display:flex;align-items:center;gap:12px;margin:0 6px;padding:8px 12px;border-image:var(--u-plate) 0 20 fill/0 14px stretch;min-height:56px}
#cpan h2{font:700 25px/1.05 "Grenze Gotisch",Georgia,serif;color:#e9dcc2;text-shadow:0 2px 3px #000;flex:1;margin:0}
#cpan .g{font-weight:600;color:#f0c04a}
#cpan .body{flex:1;overflow-y:auto;padding:10px 14px}
#cpan h3{font:600 20px/1.2 Grenze,Georgia,serif;margin:8px 0 4px}#cpan .hint,#cpan p{color:var(--dim);margin:0 0 8px}
#cpan .doll{display:grid;grid-template-columns:repeat(5,1fr);gap:12px 4px;padding:6px 0 10px}#cpan .doll>div{display:grid;justify-items:center;gap:5px;text-align:center}#cpan .doll small{font-size:14px;color:var(--dim)}
#cpan .gem{position:relative;width:52px;height:52px;min-height:52px;padding:0;display:grid;place-items:center}
#cpan .gem.it{border:1px solid #4a3a2a;background:var(--u-cell) center/cover;box-shadow:inset 0 0 0 1px #000,inset 0 0 10px #000;border-radius:6px}
#cpan .gem.it.hole img{width:70%;height:70%;object-fit:contain;opacity:.32}
</style></head>"""

def game(r):
    r("const cleanItem=q=>{if(!q||", "const cleanItem0=q=>{if(!q||")
    a="const cleanOrbs=o=>Object.fromEntries(Object.keys(ORB).map(k=>[k,Number.isFinite(o?.[k])?clamp(Math.floor(o[k]),0,99999):0]));"
    r(a, a+EARLY)
    r("filter:-1,dry:0,", "filter:-1,dry:0,gshop:[],grolls:0,ssort:0,")
    r("for(const k in o.n)o.n[k]=num(v.n?.[k],0);return o}",
      "fixBagOf(o);o.gshop=(v.gshop||[]).map(q=>{const it=q&&cleanItem(q.it);return it?{it:{...it,bag:0},c:num(q.c,50),sold:!!q.sold}:null}).filter(Boolean);o.grolls=num(v.grolls,0);o.ssort=v.ssort?1:0;\n  for(const k in o.n)o.n[k]=num(v.n?.[k],0);return o}")
    # loot comes home into the backpack; what doesn't fit goes to the stash
    r("for(const x of it)V.items.push({...x,u:V.next++});", "let toSt=0;for(const x of it){const n={...x,u:V.next++};V.items.push(n);if(!toBag(n)){toStash(n);toSt++}}")
    r("r.gold=0;r.gems=[];r.items=[];r.orbs={wax:0,hex:0,tear:0};return l.length?'Banked '+(l.length>1?l.slice(0,-1).join(', ')+' and '+l.at(-1):l[0]):''}",
      "r.gold=0;r.gems=[];r.items=[];r.orbs={wax:0,hex:0,tear:0};return l.length?'Banked '+(l.length>1?l.slice(0,-1).join(', ')+' and '+l.at(-1):l[0])+(toSt?'. Backpack full, '+plural(toSt,'item')+' went to the stash':''):''}")
    r("const l=V.items.filter(i=>!worn(i.u)&&grade(i)<3)", "const l=V.items.filter(i=>!worn(i.u)&&grade(i)<3&&!i.bag)")
    r("const cheap=()=>loose().filter(i=>i.r<2);", "const cheap=()=>loose().filter(i=>i.r<2&&!i.bag);")
    r("for(const k of EQ)if(V.eq[k]===it.u)V.eq[k]=null;V.eq[d.k]=it.u;snd.gem()}",
      "const old=V.eq[d.k]&&itemBy(V.eq[d.k]);for(const k of EQ)if(V.eq[k]===it.u)V.eq[k]=null;V.eq[d.k]=it.u;toStash(it);if(old&&old!==it&&!toBag(old))toStash(old);snd.gem()}")
    r("off:()=>{for(const k of EQ)if(V.eq[k]===pickI)V.eq[k]=null}", "off:()=>{for(const k of EQ)if(V.eq[k]===pickI)V.eq[k]=null;const it=itemBy(pickI);if(it&&!toBag(it)){toStash(it);return'Your backpack is full, it went to the stash'}}")
    # item details: move between backpack and stash (in the hideout)
    r("<div class=\"row\">${on?'<button data-do=\"off\">Take off</button>'",
      "<div class=\"row\">${!on&&S&&S.haven?(it.bag?'<button class=\"q\" data-do=\"tostash\">To the stash</button>':`<button class=\"q\" data-do=\"tobag\" ${bagRoom(it)?'':'disabled'}>${bagRoom(it)?'To your backpack':'Backpack full'}</button>`):''}${on?'<button data-do=\"off\">Take off</button>'")
    r("function sheet(){if(tab==='gear')return itemSheet();", "function sheet(){if(tab==='gear'||tab==='vendor'||(tab==='stash'&&stab!=='gems'))return itemSheet();")
    r("open=!!q&&tab==='gems'", "open=!!q&&(tab==='gems'||tab==='stash')")
    r("aria-label=\"${itName(it)}\">${gico(it.k,itCol(it))}</button>", "aria-label=\"${itName(it)}\">${itPic(it)}</button>")
    r('<button role="tab" data-t="gear">Gear</button>', '<button role="tab" data-t="gear">Inventory</button>')
    # Sister Vey levels gems and sells sockets and skill slots
    r("<button data-do=\"lvl\" ${max||V.gold<c?'disabled':''}>${max?'Max level':'Level up, '+c+' gold'}</button>",
      "<button data-do=\"lvl\" ${max||V.gold<c||!atVey()?'disabled':''}>${max?'Max level':atVey()?'Level up, '+c+' gold':'Sister Vey levels gems'}</button>")
    r("data-do=\"skslot\" ${V.gold<c?'disabled':''}", "data-do=\"skslot\" ${V.gold<c||!atVey()?'disabled':''}")
    r("<p>${c} gold, comes with a new skill.</p>", "<p>${c} gold, comes with a new skill.${atVey()?'':' Sister Vey sells these.'}</p>")
    r("data-do=\"slot\" data-k=\"${k}\" ${V.gold<SLOT[n]?'disabled':''}", "data-do=\"slot\" data-k=\"${k}\" ${V.gold<SLOT[n]||!atVey()?'disabled':''}")
    # the stash chest in the hideout is a door too
    r("const npcs=NPCS.map(n=>({...n,x:cx+n.at[0]*.74*C,y:cy+n.at[1]*.74*C}));", "const npcs=NPCS.map(n=>({...n,x:cx+n.at[0]*.74*C,y:cy+n.at[1]*.74*C}));npcs.push({k:'stash_chest',tab:'stash',name:'Stash',x:cx+2.2*.74*C,y:cy+4.6*.74*C});")
    r("$('saved').textContent=cloudOk?'Saved to your account':'Saved on this device'}", "$('saved').textContent=cloudOk?'Saved to your account':'Saved on this device';cpanSync()}")
    # the loot filter moves into the settings
    r('<div class="row"><button id="resume">Keep going</button>', '<div class="row"><button id="resume">Keep going</button><button id="lf" class="q">Loot filter: Auto</button>')
    r('</head>', CSS)
    r("window.exile={", LATE + "\nwindow.exile={toBag,toStash,bagRoom,fixBagOf,gstock,get orbSel(){return orbSel},get stab(){return stab},cpanSync,")
