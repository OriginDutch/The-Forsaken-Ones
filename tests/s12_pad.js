// A7: every window works with a controller: inventory panel next to the stash and trader, B puts things down, LB/RB switch stash tabs, settings in the pause screen.
const L=require('./lib3.js');
const ok=(c,m,v='')=>console.log((c?'ok  ':'FAIL')+' '+m+' '+v);
(async()=>{const{b,p}=await L({w:1280,h:720});const ev=(f,a)=>p.evaluate(f,a);
 await ev(()=>document.getElementById('go').click());await p.waitForTimeout(600);
 await ev(()=>{window.PADB=[];window.PADX=[0,0,0,0];navigator.getGamepads=()=>[{index:0,id:'X',mapping:'standard',axes:PADX,buttons:Array.from({length:17},(_,i)=>({pressed:PADB.includes(i),value:+PADB.includes(i)}))}]});
 const pb=async(d,n=3)=>{await ev(([d,n])=>{PADB=d;for(let i=0;i<n;i++)beat(TT+=16.7)},[d,n]);await ev(()=>{PADB=[];for(let i=0;i<3;i++)beat(TT+=16.7)})};
 const lit=()=>ev(()=>{const e=document.querySelector('.lit');return e?{k:exile.lit,inC:!!e.closest('#cpan'),inSheet:!!e.closest('#sheet')}:null});
 // give the bag an item, open the stash with the controller in use
 await ev(()=>{const E=exile;const it={...E.makeItem(3,2),u:E.V.next++};E.V.items.push(it);E.toBag(it);const d=E.S.z.npcs.find(n=>n.k==='stash_chest');E.S.p.x=d.x;E.S.p.y=d.y+50;E.openNpc_(d)});
 await pb([],4);
 let reached=null;for(let i=0;i<30&&!reached;i++){await pb([15],2);await ev(()=>{for(let i=0;i<25;i++)beat(TT+=16.7)});const l=await lit();if(l&&l.inC&&String(l.k).startsWith('ipick'))reached=l}
 ok(!!reached,'the controller reaches a backpack item in the inventory panel',JSON.stringify(reached));
 await pb([0]);let l=await lit();const picked=await ev(()=>!document.getElementById('sheet').hidden);ok(picked&&l&&l.inSheet,'A on it opens its details and jumps there',JSON.stringify(l));
 await pb([1]);const down=await ev(()=>document.getElementById('sheet').hidden);ok(down,'B puts it down');
 const s0=await ev(()=>exile.stab);await pb([5]);const s1=await ev(()=>exile.stab);await pb([5]);const s2=await ev(()=>exile.stab);await pb([4]);const s3=await ev(()=>exile.stab);
 ok(s0==='items'&&s1==='gems'&&s2==='cur'&&s3==='gems','RB and LB switch the stash tabs',[s0,s1,s2,s3].join(' '));
 await pb([1]);const closed=await ev(()=>!exile.ovl);ok(closed,'B closes the window when nothing is picked');
 // settings in the pause screen are reachable
 await pb([9]);const paused=await ev(()=>exile.mode==='paused');ok(paused,'Start pauses');
 let seen=new Set();for(let i=0;i<8;i++){await pb([15],2);await ev(()=>{for(let i=0;i<25;i++)beat(TT+=16.7)});const k=await ev(()=>document.querySelector('.lit')?.id||'');seen.add(k)}
 ok(seen.has('tgt')&&seen.has('lf'),'targeting and loot filter can be reached',[...seen].join(','));
 await pb([9]);ok(await ev(()=>exile.mode==='play'),'Start resumes');
 // B in the world opens the character window, B again closes it
 await pb([1]);const o1=await ev(()=>exile.ovl);await pb([1]);const o2=await ev(()=>exile.ovl);ok(o1&&!o2,'B opens and closes the character window in the world');
 ok((await ev(()=>exile.mode))==='play'&&p.errs.length===0,'no errors',p.errs.slice(0,2).join(' | '));await b.close()})();
