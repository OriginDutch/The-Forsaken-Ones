// A8: lists text under 13 px and buttons under 44 px in every window, on a phone held sideways and upright.
const L=require('./lib3.js');
(async()=>{for(const dev of[{w:390,h:844,touch:1,dpr:2,n:'phone (turned sideways)'},{w:844,h:390,touch:1,dpr:2,n:'phone landscape'}]){const{b,p}=await L(dev);
 await p.evaluate(()=>document.getElementById('go').click());await p.waitForTimeout(600);
 const views={gems:E=>E.ovToggle('gems'),inventory:E=>E.ovToggle('gear'),passives:E=>E.ovToggle('passives'),
   trader:E=>E.openNpc_(E.S.z.npcs.find(n=>n.k==='npc_trader')),vey:E=>E.openNpc_(E.S.z.npcs.find(n=>n.k==='npc_mystic')),stash:E=>E.openNpc_(E.S.z.npcs.find(n=>n.k==='stash_chest')),
   map:E=>E.openNpc_(E.S.z.npcs.find(n=>n.k==='map_device')),hud:E=>{}};
 const out={};
 for(const v in views){out[v]=await p.evaluate(v=>{const E=exile;E.ovClose();({gems:E=>E.ovToggle('gems'),inventory:E=>E.ovToggle('gear'),passives:E=>E.ovToggle('passives'),trader:E=>E.openNpc_(E.S.z.npcs.find(n=>n.k==='npc_trader')),vey:E=>E.openNpc_(E.S.z.npcs.find(n=>n.k==='npc_mystic')),stash:E=>E.openNpc_(E.S.z.npcs.find(n=>n.k==='stash_chest')),map:E=>E.openNpc_(E.S.z.npcs.find(n=>n.k==='map_device')),hud:E=>{}})[v](E);
   const rootSel=v==='hud'?'body':'#hide',root=document.querySelector(rootSel),small={},tiny={};
   const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'};
   const name=e=>(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/).slice(0,2).join('.'):'')+'<'+e.tagName.toLowerCase()+'>';
   for(const e of root.querySelectorAll('*')){if(!vis(e))continue;if(v==='hud'&&e.closest('#hide,#cpan,#start,#paused,#over'))continue;const t=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());if(t){const f=parseFloat(getComputedStyle(e).fontSize);if(f<13){const k=name(e)+' '+f+'px';small[k]=(small[k]||0)+1}}
     if(e.matches('button,[role=tab]')){const r=e.getBoundingClientRect(),m=Math.min(r.width,r.height);if(m<44){const k=name(e)+' '+Math.round(r.width)+'x'+Math.round(r.height);tiny[k]=(tiny[k]||0)+1}}}
   return{small,tiny}},v)}
 console.log('=== '+dev.n);for(const v in out){const s=Object.entries(out[v].small),t=Object.entries(out[v].tiny);if(s.length||t.length)console.log(v,'\n  small text:',s.map(([k,n])=>k+' ×'+n).join(' | ')||'-','\n  small buttons:',t.map(([k,n])=>k+' ×'+n).join(' | ')||'-')}
 await b.close()}})();
