// E23: compares zone size in the real build and the experiment build. Numbers only; prints a JSON table.
const L=require('./lib3.js');(async()=>{const out={};
for(const file of ['index.html','exp.html']){const{b,p}=await L({w:1280,h:720,file});await p.evaluate(()=>document.getElementById('go').click());await p.waitForTimeout(500);
 out[file]=await p.evaluate(()=>{const E=exile,res=[];
  for(const place of ['isle','cave','crypt'])for(const size of [1,2]){
   E.V.run=null;E.V.top=12;E.V.map={tier:3,size,mods:[],place};const t0=performance.now();E.openRun();const t1=performance.now();const S=E.S;E.T.player.grace=1e9;
   const z=S.z,open=z.fine?z.fine.t.reduce((a,v,i)=>a+(v!==0&&v!==5&&v!==7&&!z.fine.blk[i]?1:0),0)/16:z.open.reduce((a,v)=>a+v,0);
   const r0=z.rooms[0],ex=z.end||z.rooms.find(r=>r.kind==='exit');const walk=Math.hypot(ex.cx-r0.cx,ex.cy-r0.cy);
   let t2=performance.now();for(let i=0;i<4;i++){E.step(1/60);E.draw(TT+=16.7)}const t3=performance.now();
   res.push({place,size,genMs:Math.round(t1-t0),rooms:z.rooms.length,openCells:Math.round(open),mobs:S.mobs.length,startToExit:Math.round(walk),frameMs:Math.round((t3-t2)/4)})}
  return res});
 console.log(file,p.errs.length,'errors',JSON.stringify(out[file]));await b.close()}
require('fs').writeFileSync('/tmp/e23.json',JSON.stringify(out));
for(const f in out){console.log(f);for(const r of out[f])console.log(JSON.stringify(r))}})()
