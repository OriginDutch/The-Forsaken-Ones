
// what stands on the land: the model is the prop's name, buildings face the middle of their spot
function beachProps(z){const has=n=>ART.m[n];for(const p of z.props){const X=p.x/U,Y=-p.y/U;let k=p.k;
    if(k==='palm')k='palm_'+'abc'[hash(p.x,p.y)*3|0];if(k==='bush')k=p.v?'bush_b':'bush_a';if(k==='junk')k=['barrel','crate','bones_a','bones_b'][p.v];if(k==='shore')k=['driftwood','seaweed','shells'][p.v];
    if(!has(k))continue;const yaw=p.face?Math.PI/2-p.a:p.long?-p.a:p.a;L3.props.push({k,X,Y,yaw,s:p.s||1})}
  const mine=z.biome==='mine',lk=mine&&has('lantern_mine')?'lantern_mine':'lantern';
  z.candles.forEach(([x,y],i)=>{const X=x/U,Y=-y/U,yaw=hash(i,3)*TAU;L3.props.push({k:lk,X,Y,yaw});L3.lights.push({X:X+Math.cos(yaw)*(mine?0:.42),Y:Y+Math.sin(yaw)*(mine?0:.42),Z:1.25,r:7,c:[1,.55,.22],i:4.6,s:i*7,fire:.6})});
  for(const[x,y,c,big]of z.lights||[])L3.lights.push({X:x/U,Y:-y/U,Z:big?.4:.9,r:big?7:5,c,i:big?3.6:2.2,s:x%7,fire:big?.4:0});
  if(!z.haven)L3.props.push({k:'gate',X:z.exit.x/U,Y:wy(z.exit.y),yaw:0})}
