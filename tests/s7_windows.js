// Menus as windows over the world: position is kept, docking, close, hotkeys, portal from the map device, phone pause in a run.
const L=require('./lib3.js');
const ok=(c,m,v='')=>console.log((c?'ok  ':'FAIL')+' '+m+' '+v);
(async()=>{
for(const dev of [{w:1280,h:720,n:'pc'},{w:390,h:844,touch:1,dpr:2,n:'phone'},{w:844,h:390,touch:1,dpr:2,n:'phoneland'}]){
  const{b,p}=await L(dev);
  await p.evaluate(()=>document.getElementById('go').click());await p.waitForTimeout(600);await p.evaluate(()=>{for(let i=0;i<8;i++)beat(TT+=17)});
  // starts in the hideout, playing
  let st=await p.evaluate(()=>{const E=exile;return{mode:E.mode,haven:!!E.S.haven}});ok(st.mode==='play'&&st.haven,dev.n+' starts in the hideout',JSON.stringify(st));
  // walk somewhere, open a character window: same world, same spot
  st=await p.evaluate(()=>{const E=exile,S=E.S;S.p.x+=60;S.p.y+=40;const x=S.p.x,y=S.p.y,w=S;E.ovToggle('gems');vid(30);return{same:E.S===w,dx:E.S.p.x-x,dy:E.S.p.y-y,mode:E.mode,ovl:E.ovl,cls:document.getElementById('hide').className,shown:!document.getElementById('hide').hidden}});
  ok(st.same&&Math.abs(st.dx)<1&&Math.abs(st.dy)<1,dev.n+' window opens over the same world, spot kept',JSON.stringify(st));
  ok(st.mode==='play'&&st.ovl&&st.shown&&/side-r/.test(st.cls),dev.n+' gems docks right and the game keeps going',st.cls);
  await p.screenshot({path:`w_${dev.n}_gems.png`});
  // Escape closes
  await p.keyboard.press('Escape');st=await p.evaluate(()=>({ovl:exile.ovl,mode:exile.mode,h:document.getElementById('hide').hidden}));ok(!st.ovl&&st.h&&st.mode==='play',dev.n+' Escape closes the window, no pause',JSON.stringify(st));
  // hotkeys
  if(!dev.touch){for(const[k,t]of[['KeyI','gear'],['KeyG','gems'],['KeyP','passives']]){await p.keyboard.press(k);st=await p.evaluate(()=>({ovl:exile.ovl,tab:exile.tab_}));ok(st.ovl&&st.tab===t,'key '+k+' opens '+t,JSON.stringify(st))}await p.keyboard.press('KeyP');st=await p.evaluate(()=>exile.ovl);ok(!st,'same key again closes')}
  // NPC: open the map device, docks left, walking away closes
  st=await p.evaluate(()=>{const E=exile,S=E.S,d=S.z.npcs.find(n=>n.k==='map_device');S.p.x=d.x;S.p.y=d.y+50;vid(5);E.openNpc_(d);vid(5);return{ovl:E.ovl,cls:document.getElementById('hide').className,enter:document.getElementById('enter').offsetWidth>0,txt:document.getElementById('enter').textContent}});
  ok(st.ovl&&/side-l/.test(st.cls)&&st.enter,dev.n+' map device docks left with the portal button',JSON.stringify(st));
  await p.screenshot({path:`w_${dev.n}_map.png`});
  // the button opens a portal in the world and closes the window
  st=await p.evaluate(()=>{const E=exile,S=E.S;document.getElementById('enter').click();vid(20);return{ovl:E.ovl,ex:S.z.exit,haven:!!E.S.haven}});ok(!st.ovl&&st.ex.x>-1e4&&st.haven,dev.n+' portal opens in the hideout',JSON.stringify(st.ex));
  await p.evaluate(()=>{const S=exile.S;S.cam.x=S.p.x;S.cam.y=S.p.y;vid(12)});await p.shot(`w_${dev.n}_portal`);
  // walking into it starts the run
  st=await p.evaluate(()=>{const E=exile,S=E.S;S.p.x=S.z.exit.x;S.p.y=S.z.exit.y;vid(40);return{haven:!!E.S.haven,run:!!E.V.run,mode:E.mode}});ok(!st.haven&&st.run&&st.mode==='play',dev.n+' walking in starts the run',JSON.stringify(st));
  st=await p.evaluate(()=>({w:document.getElementById('hide').offsetWidth,talk:document.getElementById('talk')?document.getElementById('talk').offsetWidth:0}));ok(st.w===0,dev.n+' no window visible in the run',JSON.stringify(st));
  // a window during a run: phone pauses, PC keeps running
  st=await p.evaluate(()=>{const E=exile;E.T.player.grace=1e9;const t=E.S.tick;E.ovToggle('gear');for(let i=0;i<30;i++)beat(TT+=17);const d=E.S.tick-t;E.ovClose();return{d,ovl:E.ovl}});
  ok(dev.touch?st.d===0:st.d>0,dev.n+(dev.touch?' run pauses under the sheet':' run keeps going behind the window'),'ticks '+st.d);
  // tap or click an NPC walks there and opens it
  st=await p.evaluate(()=>{const E=exile;E.goHome&&0;return 1});
  ok(p.errs.length===0,dev.n+' no errors',p.errs.join(' | ').slice(0,300));
  await b.close();
}
})();
