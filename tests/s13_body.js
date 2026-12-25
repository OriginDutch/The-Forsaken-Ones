// Weighted hero body (tools/skinned.py): opt-in, falls back to the classic hero, plays every clip, keeps weapon/lantern on the wrists.
const L=require('./lib3.js');
const ok=(c,m,v='')=>console.log((c?'ok  ':'FAIL')+' '+m+' '+v);
(async()=>{const{b,p}=await L({w:960,h:540});const ev=(f,a)=>p.evaluate(f,a);
 await ev(()=>document.getElementById('go').click());await p.waitForTimeout(600);
 const look=()=>ev(()=>exile.heroLook());
 ok((await look())[0]==='hero_core','classic hero by default',JSON.stringify(await look()));
 const bad=await ev(()=>['nope','__proto__','constructor','toString',''].map(n=>window.heroBody(n)));
 ok(bad.every(x=>x===null)&&(await look())[0]==='hero_core','unknown names keep the classic hero',JSON.stringify(bad));
 const on=await ev(()=>window.heroBody('torven_body'));
 ok(on==='torven_body'&&(await look())[0]==='torven_body','the body can be switched on',JSON.stringify(await look()));
 // a run in the crypt with weapon and lantern; drive every clip through the normal pose code
 const r=await ev(()=>{const E=exile,V=E.V;V.eq=V.eq||{};let q=9100;for(const s of['weapon','off']){const it={...E.makeItem(3,1),k:s,m:[],u:q++};V.items.push(it);V.eq[s]=it.u}
  V.run=null;V.top=12;V.map={tier:2,size:1,mods:[],place:'crypt'};E.openRun();E.T.player.grace=1e9;const S=E.S;for(const m of S.mobs){m.x=-9999;m.y=-9999}
  const hands=[],fin=a=>a&&a.every(Number.isFinite),step=(n,f)=>{for(let i=0;i<n;i++){f(i);E.draw(TT+=17);hands.push(S.hand)}};
  step(30,()=>{S.p.vx=S.p.vy=0});step(30,()=>{S.p.vx=230;S.p.vy=80});
  step(12,i=>{S.p.vx=S.p.vy=0;if(!i){S.p.act='cast';S.p.actN=(S.p.actN||0)+1;S.p.aimT=1;S.p.aimX=S.p.x+200;S.p.aimY=S.p.y+60}});
  step(12,i=>{if(!i){S.p.act='throw';S.p.actN=(S.p.actN||0)+1;S.p.aimT=1}});
  step(12,i=>{S.p.vx=500;S.p.dash=E.T.dash.time*(1-i/12)});step(10,i=>{S.p.dash=0;S.p.vx=0;S.p.hurt=i*.02});
  step(30,i=>{S.p.hurt=9;S.dead=.02+i*.04});S.dead=0;
  const X=E.wx?E.wx(S.p.x):null;return{look:E.heroLook(),allFinite:hands.every(fin),hands:hands.length,last:S.hand}});
 ok(r.look.join()==='torven_body,gear_weapon,gear_off','weapon and lantern are drawn with the body',r.look.join());
 ok(r.allFinite&&r.hands>100,'all seven clips play and the hand point stays valid',r.hands+' frames');
 const off=await ev(()=>window.heroBody(null));
 await ev(()=>{for(let i=0;i<10;i++)exile.draw(TT+=17)});
 ok(off===null&&(await look())[0]==='hero_core','switching off goes back to the classic hero');
 const again=await ev(()=>{const a=window.heroBody('torven_body');for(let i=0;i<5;i++)exile.draw(TT+=17);return a});
 ok(again==='torven_body','switching on again works');
 // the safety nets: broken bodies are refused and the classic hero stays
 const nets=await ev(()=>{const D=window.heroBodyGet('torven_body'),c={...D.clips};delete c.throw;
  const res={missingClip:[window.heroBodyData('t_noclip',{...D,clips:c}),window.heroBody('t_noclip')],
   wrongSkeleton:[window.heroBodyData('t_bones',{...D,bones:[...D.bones].reverse()}),window.heroBody('t_bones')],
   shortAnim:[window.heroBodyData('t_rows',{...D,anim:D.anim.slice(0,400)}),window.heroBody('t_rows')],
   noTextures:[window.heroBodyData('t_tex',{...D,tex:null}),window.heroBody('t_tex')]};res.look=exile.heroLook()[0];return res});
 ok(Object.entries(nets).filter(([k])=>k!=='look').every(([,v])=>v[0]===true&&v[1]===null)&&nets.look==='hero_core','broken bodies (missing clip, wrong skeleton, short animation, no textures) fall back to classic',JSON.stringify(nets));
 // the picture: pixels in the hero area that are skin-coloured with the body on and not with the classic hero (gear off, same frame)
 await ev(()=>{exile.V.eq.weapon=null;exile.V.eq.off=null});
 const grab=on=>ev(on=>{window.heroBody(on?'torven_body':null);const E=exile,S=E.S;S.p.vx=S.p.vy=0;let gl=null;for(const c of document.querySelectorAll('canvas')){const g=c.getContext('webgl2');if(g){gl=g;break}}
  return new Promise(res=>setTimeout(()=>{const t0=TT;for(let i=0;i<20;i++)E.draw(TT+=17);const w=gl.drawingBufferWidth,h=gl.drawingBufferHeight,R=Math.round(h*.22),x0=Math.round(w/2-R),y0=Math.round(h/2-R*.8),px=new Uint8Array(4*R*2*R*2);
   gl.readPixels(x0,y0,R*2,R*2,gl.RGBA,gl.UNSIGNED_BYTE,px);res(Array.from(px))},1500))},on);
 const A=await grab(true),Bc=await grab(false),warm=(a,i)=>a[i]>a[i+2]+6&&a[i]>25;   // the crypt floor is blue-grey; skin, hair and shorts are warm
 let wA=0,diff=0;for(let i=0;i<A.length;i+=4){if(warm(A,i))wA++;if(Math.abs(A[i]-Bc[i])+Math.abs(A[i+1]-Bc[i+1])+Math.abs(A[i+2]-Bc[i+2])>40)diff++}
 ok(wA>150&&diff>150,'the body is drawn (warm pixels in the hero area, and the picture differs from the classic hero)',wA+' warm, '+diff+' changed');
 ok(p.errs.length===0,'no errors',p.errs.slice(0,3).join(' | '));await b.close()})();
