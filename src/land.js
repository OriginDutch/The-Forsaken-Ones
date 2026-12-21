/* ---------- outdoor and cave zones: one generator, many biomes, built on a fine grid (4x4 per cell) ---------- */
// fine cell types: 0 deep liquid (blocks), 1 shallow liquid (walk), 2 edge ground (wet sand, mud, road), 3 ground, 4 vegetation ground, 5 rock (blocks), 6 walkway over liquid, 7 cliff (blocks)
// look: ground colours a (base), b (edge, road), c (vegetation), d (rock); liquid sh/dp colours, alpha, glow; sky; fog
const BIOMES={
 isle:{rain:0.3,amb:{k:'fly',n:18,night:1},name:'Cursed isle',txt:'Day or night',layout:'island',sky:'rand',veg:.55,rocks:.8,cliffs:.04,seaCliffs:.6,fog:[.30,.36,.30,.08],
  look:{a:[.58,.53,.43],b:[.42,.37,.29],c:[.24,.28,.13],d:[.33,.32,.30],rip:1,tint:[1.12,.95,.78,1],patch:[{k:1,c:[.47,.41,.32],amt:.75,sc:1},{k:2,c:[.34,.32,.29],amt:.8,sc:1}],liq:{sh:[.12,.46,.40],dp:[.01,.08,.13],al:[.28,.96],glow:0,foam:[.82,.86,.86],calm:0}},
  thicket:{th:.45,set:[['palm',.12,10,.65,.3],['bush_a',.38,14,.85,.35],['bush_b',.3,17,.85,.35],['fern',.2,0,.8,.4]]},
  scatter:[{k:'fern',on:4,n:120},{k:'bush_a',on:4,n:20,r:13},{k:'palm',on:3,n:45,r:9,grove:.44},{k:'deadtree_b',on:3,n:16,r:10},{k:'bone_pile',on:3,n:14,r:12},{k:'obelisk',on:3,n:4,r:14},{k:'bone_spire',on:3,n:6,r:12}],shore:[['driftwood',.25,8],['seaweed',.4,0],['shells',.35,0]],feature:'cove'},
 cave:{amb:{k:'dust',n:45,c:[.6,.45,1]},name:'Crystal cave',txt:'Underground',layout:'tunnels',sky:'cave',veg:.62,rocks:.78,cliffs:.0,pools:.5,
  look:{a:[.42,.39,.38],b:[.30,.28,.30],c:[.34,.30,.40],d:[.20,.19,.24],tint:[1.18,.96,.82,.9],patch:[{k:3,c:[.10,.12,.15],amt:.7,sc:1},{k:2,c:[.40,.37,.35],amt:.85,sc:1}],rip:0,liq:{sh:[.03,.16,.24],dp:[.004,.02,.05],al:[.7,.99],glow:0,foam:[.35,.55,.75],calm:1}},
  thicket:{th:.55,set:[['stalagmite_a',.4,13,.8,.5],['stalagmite_b',.25,18,.8,.4],['crystal_b',.2,13,.8,.4],['mushroom_glow',.15,10,.8,.4]]},
  scatter:[{k:'crystal_a',on:3,n:55,r:14,s:1.9,light:[.55,.32,1]},{k:'crystal_c',on:3,n:18,r:26,s:1.5,light:[.6,.35,1]},{k:'mushroom_glow',on:4,n:30,r:9,light:[.3,1,.8]},{k:'bone_pile',on:3,n:12,r:12}],feature:'none'},
 farm:{amb2:{k:'leaf',n:25,c:[[.55,.4,.15],[.6,.3,.1],[.5,.45,.2]]},rain:0.25,amb:{k:'fly',n:24,night:1},name:'Farmlands',txt:'Day or night',layout:'open',sky:'rand',veg:.35,rocks:.9,cliffs:.0,lakes:.62,border:'trees',road:1,
  look:{a:[.29,.33,.13],b:[.36,.27,.17],c:[.38,.33,.15],d:[.36,.34,.31],rip:0,liq:{sh:[.12,.32,.30],dp:[.02,.08,.10],al:[.4,.95],glow:0,foam:[.7,.75,.7],calm:1}},
  thicket:{th:.66,step:3,set:[['pine_a',.18,14,.6,.3],['pine_b',.17,14,.6,.3],['deadtree_a',.3,10,.6,.3],['bush_a',.2,14,.8,.3],['bush_b',.15,14,.8,.3]]},
  scatter:[{k:'haystack',on:4,n:14,r:22},{k:'fern',on:3,n:40},{k:'stump',on:3,n:10,r:9},{k:'deadtree_b',on:3,n:6,r:10},{k:'scarecrow',on:4,n:4,r:6}],feature:'farm'},
 bog:{amb2:{k:'bat',n:12},rain:0.5,amb:{k:'fly',n:55},name:'Drowned bog',txt:'Always foggy',layout:'island',sky:'night',veg:.45,rocks:.85,cliffs:.0,wideShallow:1,fog:[.20,.24,.20,.3],
  look:{a:[.38,.36,.23],b:[.25,.22,.14],c:[.32,.38,.17],d:[.26,.25,.22],rip:0,liq:{sh:[.22,.27,.12],dp:[.05,.07,.04],al:[.6,.97],glow:0,foam:[.40,.45,.30],calm:1}},
  thicket:{th:.55,step:3,set:[['deadtree_a',.35,10,.55,.35],['deadtree_b',.35,10,.6,.35],['bush_b',.2,16,.8,.3],['mushroom_glow',.1,9,.7,.3]]},
  scatter:[{k:'deadtree_a',on:3,n:12,r:10},{k:'bone_pile',on:3,n:10,r:12},{k:'stump',on:2,n:14,r:9},{k:'mushroom_glow',on:3,n:16,r:9,light:[.3,1,.7]}],feature:'none'},
 caldera:{amb:{k:'ember',n:80},name:'Ash caldera',txt:'Always night',layout:'tunnels',sky:'ember',veg:.7,rocks:.78,cliffs:.03,pools:.55,poolDeep:1,
  look:{a:[.36,.34,.33],b:[.40,.22,.13],c:[.30,.28,.26],d:[.11,.10,.10],rip:0,liq:{sh:[1,.32,.05],dp:[1,.12,.02],al:[1,1],glow:1,foam:[1,.75,.3],calm:1}},
  thicket:{th:.55,set:[['obsidian_spike_a',.45,12,.8,.5],['obsidian_spike_b',.3,17,.8,.4],['lava_rock',.25,14,.8,.4]]},
  scatter:[{k:'lava_rock',on:3,n:30,r:13,light:[.45,.15,.04]},{k:'obsidian_spike_a',on:3,n:25,r:11},{k:'bone_pile',on:3,n:8,r:12}],feature:'lava'},
 fjord:{amb:{k:'snow',n:110},name:'Frozen fjord',txt:'Day or night',layout:'island',sky:'rand',veg:.5,rocks:.78,cliffs:.05,seaCliffs:.5,cold:1,
  look:{a:[.70,.73,.78],b:[.50,.56,.62],c:[.58,.62,.66],d:[.30,.31,.34],rip:0,snow:1,liq:{sh:[.30,.55,.62],dp:[.02,.08,.16],al:[.6,.97],glow:0,foam:[.92,.95,1],calm:0}},
  thicket:{th:.5,step:3,set:[['pine_snow',.6,13,.6,.3],['ice_shard_a',.2,12,.8,.4],['snow_rock',.2,13,.8,.4]]},
  scatter:[{k:'ice_shard_b',on:3,n:10,r:18},{k:'ice_shard_a',on:3,n:20,r:12},{k:'snow_rock',on:3,n:20,r:13},{k:'pine_snow',on:3,n:20,r:12}],shore:[['ice_shard_a',.4,12],['snow_rock',.6,13]],feature:'none'},
 desert:{amb:{k:'dust',n:70,c:[.9,.75,.5]},name:'Sunken ruins',txt:'Day or night',layout:'open',sky:'rand',veg:.75,rocks:.82,cliffs:.03,border:'cliff',fog:[.55,.45,.32,.18],
  look:{a:[.62,.50,.33],b:[.52,.42,.29],c:[.55,.44,.30],d:[.50,.40,.28],rip:1.4,liq:{sh:[.2,.5,.45],dp:[.03,.12,.15],al:[.4,.95],glow:0,foam:[.8,.8,.7],calm:1}},
  thicket:{th:.62,set:[['column_broken',.35,12,.9,.3],['wall_broken_a',.3,0,1,0],['obelisk',.15,13,.9,.3],['deadtree_b',.2,10,.8,.3]]},
  scatter:[{k:'column',on:3,n:16,r:12},{k:'column_broken',on:3,n:22,r:12},{k:'bone_pile',on:3,n:10,r:12},{k:'obelisk',on:3,n:4,r:14}],feature:'ruins'},
 forest:{amb2:{k:'leaf',n:40,c:[[.38,.30,.12],[.30,.26,.10],[.42,.24,.10]]},rain:0.3,amb:{k:'fly',n:45},name:'Hollow pines',txt:'Always night',layout:'open',sky:'night',veg:.3,rocks:.82,cliffs:.02,border:'trees',fog:[.10,.13,.14,.3],
  look:{a:[.33,.31,.21],b:[.34,.28,.19],c:[.25,.31,.15],d:[.30,.29,.27],rip:0,liq:{sh:[.08,.18,.18],dp:[.01,.04,.05],al:[.5,.97],glow:0,foam:[.5,.55,.55],calm:1}},
  thicket:{th:.5,step:4,set:[['pine_a',.38,13,.6,.35],['pine_b',.38,13,.6,.35],['deadtree_a',.12,10,.8,.4],['fern',.12,0,.8,.4]]},
  scatter:[{k:'fern',on:4,n:120},{k:'stump',on:3,n:16,r:9},{k:'deadtree_b',on:3,n:14,r:10},{k:'bush_a',on:4,n:20,r:13}],feature:'camp'},
 city:{amb:{k:'dust',n:30,c:[.7,.7,.75]},name:'Fallen city',txt:'Always night',layout:'open',sky:'night',veg:.7,rocks:.9,cliffs:.0,border:'houses',road:1,fog:[.12,.12,.15,.18],
  look:{a:[.30,.29,.27],b:[.40,.38,.35],c:[.18,.20,.12],d:[.30,.29,.28],rip:0,cobble:1,liq:{sh:[.1,.2,.22],dp:[.02,.05,.06],al:[.5,.97],glow:0,foam:[.6,.6,.6],calm:1}},
  thicket:{th:.6,set:[['house_ruin',.4,0,1,0],['column_broken',.3,12,.9,.3],['deadtree_a',.3,10,.8,.4]]},
  scatter:[{k:'house_ruin',on:3,n:12,r:44},{k:'wall_broken_a',on:3,n:18,r:22},{k:'wall_broken_b',on:3,n:14,r:22},{k:'statue',on:3,n:5,r:14},{k:'column_broken',on:3,n:16,r:12},{k:'barrel',on:3,n:14,r:10},{k:'crate',on:3,n:14,r:10},{k:'cart',on:3,n:4,r:0},{k:'brazier',on:3,n:8,r:10,light:[1,.5,.15]}],feature:'city'},
 mine:{amb:{k:'dust',n:55,c:[.8,.65,.45]},name:'Deep mine',txt:'Underground',layout:'tunnels',sky:'cave',veg:.7,rocks:.8,cliffs:.0,narrow:1,
  look:{a:[.42,.35,.27],b:[.44,.34,.23],c:[.34,.28,.21],d:[.20,.17,.15],rip:0,liq:{sh:[.08,.12,.10],dp:[.01,.02,.02],al:[.6,.98],glow:0,foam:[.4,.4,.35],calm:1}},
  thicket:{th:.6,set:[['ore_pile',.4,13,.8,.4],['stalagmite_a',.4,13,.8,.4],['minecart',.2,0,1,0]]},
  scatter:[{k:'ore_pile',on:3,n:20,r:13},{k:'crystal_a',on:3,n:10,r:10,light:[.55,.32,1]},{k:'bone_pile',on:3,n:6,r:12},{k:'barrel',on:3,n:10,r:10},{k:'crate',on:3,n:12,r:10}],feature:'mine'},
 pass:{amb:{k:'snow',n:80},name:'Ashen pass',txt:'Day or night',layout:'open',sky:'rand',veg:.7,rocks:.72,cliffs:.075,border:'cliff',cold:1,
  look:{a:[.58,.62,.71],b:[.48,.52,.60],c:[.53,.57,.66],d:[.22,.22,.26],rip:0,snow:1,liq:{sh:[.2,.4,.5],dp:[.02,.06,.12],al:[.5,.97],glow:0,foam:[.9,.92,.95],calm:0}},
  thicket:{th:.55,step:3,set:[['pine_snow',.4,13,.6,.3],['snow_rock',.3,13,.8,.4],['deadtree_a',.3,10,.8,.4]]},
  scatter:[{k:'snow_rock',on:3,n:24,r:13},{k:'pine_snow',on:3,n:14,r:12},{k:'bone_spire',on:3,n:5,r:9},{k:'bone_pile',on:3,n:8,r:12}],feature:'none'},
 flooded:{rain:0.5,amb:{k:'fly',n:40,c:[.5,1,.8]},name:'Flooded temple',txt:'Always night',layout:'island',sky:'night',veg:.55,rocks:.8,cliffs:.0,wideShallow:1,fog:[.12,.2,.22,.28],
  look:{a:[.44,.42,.37],b:[.26,.28,.25],c:[.22,.30,.20],d:[.30,.31,.30],rip:0,cobble:2,tint:[.82,1.08,.86,.9],patch:[{k:1,c:[.58,.52,.40],amt:.8,sc:1},{k:4,c:[.43,.42,.39],amt:.85,sc:1}],liq:{sh:[.08,.30,.28],dp:[.01,.06,.07],al:[.55,.97],glow:0,foam:[.6,.8,.75],calm:1}},
  thicket:{th:.6,step:3,set:[['column_broken',.35,12,.9,.3],['seaweed',.25,0,1,.3],['wall_broken_a',.2,0,1,0],['statue',.2,14,.9,.2]]},
  scatter:[{k:'column',on:3,n:18,r:12},{k:'column_broken',on:2,n:16,r:12},{k:'statue',on:3,n:5,r:14},{k:'mushroom_glow',on:3,n:14,r:9,light:[.3,1,.75]},{k:'bone_pile',on:2,n:8,r:12}],shore:[['seaweed',.5,0],['shells',.3,0],['column_broken',.2,12]],feature:'ruins'},
 grove:{rain:0.25,amb:{k:'fly',n:70,c:[.4,1,.9]},name:'Glowcap hollow',txt:'Always night',layout:'open',sky:'night',veg:.4,rocks:.86,cliffs:.03,border:'trees',lakes:.7,fog:[.08,.14,.16,.25],
  look:{a:[.33,.32,.26],b:[.27,.25,.21],c:[.21,.33,.28],d:[.26,.25,.27],rip:0,liq:{sh:[.05,.25,.25],dp:[.01,.05,.06],al:[.5,.97],glow:0,foam:[.4,.8,.75],calm:1}},
  thicket:{th:.55,step:3,set:[['deadtree_a',.3,10,.7,.3],['mushroom_glow',.35,9,1.1,.6],['pine_b',.2,14,.6,.3],['fern',.15,0,1,.3]]},
  scatter:[{k:'mushroom_glow',on:3,n:60,r:12,s:1.8,light:[.25,1,.8]},{k:'mushroom_glow',on:4,n:30,r:9},{k:'stump',on:3,n:12,r:9},{k:'fern',on:4,n:60},{k:'crystal_a',on:3,n:8,r:10,light:[.4,.8,1]}],feature:'none'},
 glacier:{amb:{k:'snow',n:50,c:[.7,.85,1]},name:'Frozen depths',txt:'Underground',layout:'tunnels',sky:'cave',veg:.65,rocks:.78,cliffs:.0,pools:.45,cold:1,
  look:{a:[.62,.68,.76],b:[.42,.50,.60],c:[.50,.58,.68],d:[.22,.26,.34],rip:0,snow:.6,liq:{sh:[.25,.55,.70],dp:[.02,.08,.18],al:[.65,.98],glow:0,foam:[.85,.95,1],calm:1}},
  thicket:{th:.55,set:[['ice_shard_a',.4,12,.9,.4],['ice_shard_b',.2,18,.8,.3],['stalagmite_a',.25,13,.8,.4],['snow_rock',.15,13,.8,.3]]},
  scatter:[{k:'ice_shard_a',on:3,n:30,r:12},{k:'crystal_b',on:3,n:20,r:12,light:[.45,.75,1]},{k:'snow_rock',on:3,n:16,r:13},{k:'bone_pile',on:3,n:10,r:12}],feature:'none'},
 ossuary:{amb2:{k:'bat',n:12},amb:{k:'dust',n:60,c:[.85,.8,.7]},name:'Bone wastes',txt:'Day or night',layout:'open',sky:'rand',veg:.78,rocks:.8,cliffs:.05,border:'cliff',fog:[.4,.38,.34,.2],
  look:{a:[.58,.53,.42],b:[.50,.45,.36],c:[.52,.47,.37],d:[.28,.26,.24],rip:.7,liq:{sh:[.3,.32,.25],dp:[.06,.07,.05],al:[.5,.95],glow:0,foam:[.8,.8,.7],calm:1}},
  thicket:{th:.6,set:[['bone_spire',.45,12,.9,.4],['bone_pile',.25,12,1,.4],['deadtree_b',.3,10,.8,.3]]},
  scatter:[{k:'bone_spire',on:3,n:55,r:12},{k:'bone_pile',on:3,n:90,r:12},{k:'skull',on:3,n:40},{k:'deadtree_b',on:3,n:10,r:10},{k:'obelisk',on:3,n:3,r:14},{k:'grave_c',on:3,n:10,r:10}],feature:'camp'},
 canyon:{amb2:{k:'bat',n:12},amb:{k:'dust',n:60,c:[.9,.6,.4]},name:'Red canyon',txt:'Day or night',layout:'open',sky:'rand',veg:.8,rocks:.78,cliffs:.11,border:'cliff',narrow:1,
  look:{a:[.62,.42,.30],b:[.52,.34,.24],c:[.50,.40,.28],d:[.40,.22,.15],rip:.6,liq:{sh:[.25,.45,.40],dp:[.04,.10,.10],al:[.5,.96],glow:0,foam:[.8,.75,.7],calm:1}},
  thicket:{th:.6,set:[['deadtree_b',.35,10,.8,.3],['lava_rock',.35,14,.9,.4],['bone_pile',.3,12,1,.3]]},
  scatter:[{k:'deadtree_a',on:3,n:14,r:10},{k:'bone_pile',on:3,n:16,r:12},{k:'obelisk',on:3,n:4,r:14},{k:'cart',on:3,n:3,r:22},{k:'skull',on:3,n:30}],feature:'camp'},
 jungle:{amb2:{k:'leaf',n:50},rain:.45,amb:{k:'fly',n:50,c:[.8,1,.4]},name:'Drowned jungle',txt:'Day or night',layout:'open',sky:'rand',veg:.32,rocks:.85,cliffs:.03,border:'trees',lakes:.68,fog:[.22,.30,.22,.22],
  look:{a:[.36,.32,.22],b:[.30,.25,.17],c:[.20,.30,.12],d:[.30,.30,.26],rip:0,liq:{sh:[.14,.32,.22],dp:[.02,.07,.05],al:[.5,.97],glow:0,foam:[.6,.7,.6],calm:1}},
  thicket:{th:.5,step:2,set:[['palm',.3,10,.7,.3],['bush_a',.3,14,.95,.35],['bush_b',.25,17,.95,.35],['fern',.15,0,1.1,.4]]},
  scatter:[{k:'fern',on:4,n:220},{k:'fern',on:3,n:60},{k:'palm',on:3,n:40,r:9,grove:.45},{k:'statue',on:3,n:4,r:14},{k:'column_broken',on:3,n:14,r:12},{k:'mushroom_glow',on:3,n:10,r:9,light:[.3,1,.7]}],feature:'ruins'},
 haven:{amb:{k:'fly',n:30,c:[1,.8,.4]},name:'Hideout',txt:'Home',layout:'haven',sky:'night',veg:.6,rocks:1,cliffs:0,fog:[.12,.11,.12,.15],
  look:{a:[.24,.23,.21],b:[.33,.31,.28],c:[.18,.21,.11],d:[.32,.30,.29],rip:0,cobble:1,liq:{sh:[.1,.2,.22],dp:[.02,.05,.06],al:[.5,.97],glow:0,foam:[.6,.6,.6],calm:1}},thicket:{th:2,set:[['fern',1,0,1,0]]},scatter:[{k:'fern',on:4,n:30}],feature:'none'},
 cemetery:{amb2:{k:'bat',n:18},rain:0.4,amb:{k:'fly',n:30,c:[.5,.9,1]},name:'Black cemetery',txt:'Always night',layout:'open',sky:'night',veg:.45,rocks:.92,cliffs:.0,border:'trees',road:1,fog:[.14,.15,.19,.32],
  look:{a:[.30,.30,.25],b:[.34,.30,.24],c:[.22,.26,.15],d:[.30,.29,.28],rip:0,liq:{sh:[.08,.12,.12],dp:[.01,.03,.04],al:[.5,.97],glow:0,foam:[.5,.5,.5],calm:1}},
  thicket:{th:.55,step:3,set:[['deadtree_a',.35,10,.6,.35],['deadtree_b',.35,10,.6,.35],['pine_b',.3,13,.6,.3]]},
  scatter:[{k:'grave_a',on:3,n:160,r:10,grove:.47},{k:'grave_b',on:3,n:140,r:10,grove:.47},{k:'grave_c',on:3,n:110,r:10,grove:.45},{k:'statue',on:3,n:6,r:14,grove:.55},{k:'deadtree_b',on:3,n:16,r:10},{k:'bone_pile',on:3,n:8,r:12},{k:'fern',on:4,n:40},{k:'candles',on:3,n:10,grove:.5,light:[1,.6,.3]}],feature:'graves'},
};
const LITTER={"isle": [["driftwood", 40], ["bones_a", 25], ["skull", 18], ["shells", 40]], "cave": [["rubble_a", 70], ["rubble_b", 60], ["bones_b", 20]], "farm": [["rubble_c", 30], ["stump", 20], ["bones_a", 10]], "bog": [["bones_a", 40], ["skull", 20], ["driftwood", 30], ["fern", 80]], "caldera": [["rubble_b", 90], ["rubble_a", 60], ["bones_b", 25], ["skull", 15]], "fjord": [["rubble_c", 40], ["bones_a", 15], ["driftwood", 30]], "desert": [["rubble_a", 60], ["bones_b", 35], ["skull", 25], ["rubble_c", 40]], "canyon": [["rubble_b", 80], ["rubble_a", 50], ["bones_b", 20]], "jungle": [["driftwood", 20], ["bones_a", 15], ["fern", 60]], "forest": [["fern", 160], ["stump", 30], ["rubble_c", 40], ["bones_a", 10]], "city": [["rubble_a", 140], ["rubble_b", 120], ["rubble_c", 100], ["bones_a", 15]], "mine": [["rubble_a", 100], ["rubble_b", 80], ["bones_b", 15]], "pass": [["rubble_c", 60], ["rubble_a", 40], ["bones_a", 15]], "cemetery": [["bones_a", 30], ["skull", 25], ["rubble_c", 40]], "flooded": [["rubble_a", 80], ["shells", 50], ["seaweed", 40]], "grove": [["fern", 140], ["stump", 25]], "glacier": [["rubble_c", 60], ["bones_b", 20]], "ossuary": [["bones_a", 220, 2.2], ["bones_b", 220, 2.2], ["skull", 160, 1.8], ["rubble_c", 40]]};
// what blocks: bushes and ferns are walk-through, trees and columns only block their trunk, everything else keeps its full shape
function hitR(k,r,s=1){if(!r)return 0;if(/^(bush|fern|seaweed|reed|shells|mushroom)/.test(k))return 0;if(/^(palm|pine|deadtree|stump)/.test(k))return Math.min(r,6.5*s);if(/^column/.test(k))return Math.min(r,10*s);return r}
function makeLand(LEN,SIDE,B){B={...B,scatter:[...B.scatter,...(LITTER[B.id]||[]).filter(([k])=>ART.m[k]).map(([k,n,sc])=>({k,on:3,n,s:sc||1}))]};
  const F=4,FN=N*F,FC=C/F,t=new Uint8Array(FN*FN),blk=new Uint8Array(FN*FN),L=5,G=12,LAY=B.layout;
  let path;for(;;){path=[[rnd(L)|0,rnd(L)|0]];while(path.length<LEN){const[x,y]=path.at(-1),q=[[x+1,y],[x-1,y],[x,y+1],[x,y-1]].filter(([a,b])=>a>=0&&b>=0&&a<L&&b<L&&!path.some(p=>p[0]===a&&p[1]===b));if(!q.length)break;path.push(q[rnd(q.length)|0])}if(path.length===LEN)break}
  const rooms=path.map(([x,y],i)=>({gx:x,gy:y,from:i-1,kind:i===0?'start':i===LEN-1?'exit':'main'}));
  for(let tries=0,side=0;tries<60&&side<SIDE;tries++){const i=1+(rnd(LEN-2)|0),[dx,dy]=[[1,0],[-1,0],[0,1],[0,-1]][rnd(4)|0],a=rooms[i].gx+dx,b=rooms[i].gy+dy;
    if(a<0||b<0||a>=L||b>=L||rooms.some(r=>r.gx===a&&r.gy===b))continue;rooms.push({gx:a,gy:b,from:i,kind:'side'});side++}
  for(const r of rooms){r.cx=r.gx*G+7+(rnd(3)|0)-1;r.cy=r.gy*G+7+(rnd(3)|0)-1;r.w=3+(rnd(3)|0);r.h=3+(rnd(3)|0);if(r.kind==='exit')r.w=r.h=5}
  const seed=rnd(1e4)|0,hash=(x,y,s)=>{let h=(x*374761393+y*668265263+(seed+s)*144665)|0;h=(h^(h>>>13))*1274126177|0;return((h^(h>>>16))>>>0)/4294967296};
  const vn=(x,y,s)=>{const x0=Math.floor(x),y0=Math.floor(y),fx=x-x0,fy=y-y0,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy);const a=hash(x0,y0,s),b=hash(x0+1,y0,s),c=hash(x0,y0+1,s),d=hash(x0+1,y0+1,s);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v};
  const fbm=(x,y,s,o=4)=>{let v=0,a=.5,f=1;for(let i=0;i<o;i++){v+=a*vn(x*f,y*f,s+i*17);a*=.5;f*=2.03}return v/(1-Math.pow(.5,o))};
  const segs=[];for(const r of rooms)if(r.from>=0){const q=rooms[r.from];segs.push([q.cx,q.cy,r.cx,r.cy])}
  const segD=(px,py,[ax,ay,bx,by])=>{const dx=bx-ax,dy=by-ay,l=dx*dx+dy*dy||1,u=Math.max(0,Math.min(1,((px-ax)*dx+(py-ay)*dy)/l));return Math.hypot(px-ax-dx*u,py-ay-dy*u)};
  const land=new Float32Array(FN*FN),pathD=new Float32Array(FN*FN),tun=LAY==='tunnels',nar=B.narrow?.7:1;
  for(let j=0;j<FN;j++)for(let i=0;i<FN;i++){const x=(i+.5)/F,y=(j+.5)/F;let v=-9,pd=99;
    for(const r of rooms){const rr=((r.w+r.h)/2+2.2+(r.kind==='exit'?1.5:0))*(tun?.82*nar+.1:1),d=Math.hypot((x-r.cx)/(rr*1.12),(y-r.cy)/rr)*rr;v=Math.max(v,rr-d);pd=Math.min(pd,Math.hypot(x-r.cx,y-r.cy)-1.5)}
    for(const s of segs){const d=segD(x,y,s);v=Math.max(v,(tun?1.7*nar+.3:2.6)+1.4*fbm(x*.18,y*.18,3)-d);pd=Math.min(pd,d)}
    v+=(fbm(x*.16,y*.16,1)-.5)*(tun?4:7)+(fbm(x*.5,y*.5,2)-.5)*2.2;
    if(LAY==='open')v=Math.max(v,6-(fbm(x*.1,y*.1,31)<.3?3:0));
    const e=Math.min(x,y,N-x,N-y);if(e<6)v-=(6-e)*(LAY==='open'?3.5:1.6);
    const k=j*FN+i;land[k]=v;pathD[k]=pd}
  for(let k=0;k<FN*FN;k++)if(pathD[k]<1.3)land[k]=Math.max(land[k],.6);
  const bfs=(seedFn)=>{const d=new Int16Array(FN*FN).fill(999),q=[];for(let k=0;k<FN*FN;k++)if(seedFn(k)){d[k]=0;q.push(k)}
    for(let h=0;h<q.length;h++){const k=q[h],x=k%FN;for(const s of[1,-1,FN,-FN]){if((s===1&&x===FN-1)||(s===-1&&x===0))continue;const n=k+s;if(n<0||n>=FN*FN||d[n]!==999)continue;d[n]=d[k]+1;q.push(n)}}return d};
  const dist=bfs(k=>land[k]>0);
  // outside the land: sea, cave rock or the map's border
  for(let j=0;j<FN;j++)for(let i=0;i<FN;i++){const k=j*FN+i,x=(i+.5)/F,y=(j+.5)/F,edge=i<F||j<F||i>=FN-F||j>=FN-F;
    if(land[k]>0)t[k]=fbm(x*.22,y*.22,9)>B.veg&&pathD[k]>2.2?4:3;
    else if(LAY==='island')t[k]=dist[k]<=(B.wideShallow?14:5)+(fbm(x*.3,y*.3,5)*4|0)?1:0;
    else if(tun)t[k]=7;
    else t[k]=B.border==='cliff'?7:B.border==='houses'?7:9; // 9: border forest, made of trees below
    if(edge)t[k]=LAY==='island'?0:7}
  // pools and lakes inside the land (lava in the caldera), never on the path
  if(B.pools||B.lakes){const th=B.pools||B.lakes;for(let j=0;j<FN;j++)for(let i=0;i<FN;i++){const k=j*FN+i,x=(i+.5)/F,y=(j+.5)/F;if(t[k]<3||t[k]===9)continue;const v=fbm(x*.11,y*.11,19);if(v>th&&pathD[k]>2.6)t[k]=v>th+.07||B.poolDeep?0:1}}
  // a river across open land with a ford where the path crosses
  if(B.lava){}
  // edge ground: a band along liquids (wet sand, mud, ash), and the road along the path
  {const dw=bfs(k=>t[k]<2);for(let k=0;k<FN*FN;k++)if((t[k]===3||t[k]===4)&&dw[k]<=2)t[k]=2;
   if(LAY==='island'&&B.seaCliffs)for(let j=0;j<FN;j++)for(let i=0;i<FN;i++){const k=j*FN+i;if(t[k]<2||t[k]>4||dw[k]>4||pathD[k]<3.4)continue;const x=(i+.5)/F,y=(j+.5)/F;if(fbm(x*.09,y*.09,15)>B.seaCliffs)t[k]=7}}
  if(B.road)for(let k=0;k<FN*FN;k++){const x=k%FN,y=k/FN|0;if((t[k]===3||t[k]===4)&&pathD[k]<.75+.25*fbm(x*.3,y*.3,23))t[k]=2}
  for(let j=0;j<FN;j++)for(let i=0;i<FN;i++){const k=j*FN+i,x=(i+.5)/F,y=(j+.5)/F;if(t[k]<3||t[k]>4)continue;
    const r=fbm(x*.2,y*.2,7)+.25*fbm(x*.6,y*.6,8);if(r>B.rocks+.02&&pathD[k]>2.4&&land[k]>.4)t[k]=5;
    if(B.cliffs){const ridge=Math.abs(fbm(x*.075,y*.075,13)-.5)+(fbm(x*.4,y*.4,14)-.5)*.02;if(ridge<B.cliffs*.5+B.cliffs*fbm(x*.05,y*.05,16)&&pathD[k]>3.2&&land[k]>.5)t[k]=7}}
  const rk=v=>v===5||v===7;
  for(let pass=0;pass<2;pass++)for(let j=1;j<FN-1;j++)for(let i=1;i<FN-1;i++){const k=j*FN+i;if(!rk(t[k])||i<F+1||j<F+1||i>FN-F-2||j>FN-F-2)continue;let n=0;for(const d of[1,-1,FN,-FN,FN+1,FN-1,-FN+1,-FN-1])if(rk(t[k+d]))n++;if(n<3)t[k]=3}
  const props=[],X=i=>(i+.5)*FC,Y=j=>(j+.5)*FC,free=(i,j,r=2,pd=1.6)=>{for(let b=-r;b<=r;b++)for(let a=-r;a<=r;a++){const k=(j+b)*FN+i+a;if(k<0||k>=FN*FN||t[k]<2||t[k]>=5||blk[k]||pathD[k]<pd)return false}return true};
  const stamp=(x,y,R)=>{if(!R)return;const ci=x/FC,cj=y/FC,r=Math.ceil(R/FC)+1;for(let b=-r;b<=r;b++)for(let a=-r;a<=r;a++){const i=Math.floor(ci)+a,j=Math.floor(cj)+b;if(i<0||j<0||i>=FN||j>=FN)continue;if(Math.hypot(X(i)-x,Y(j)-y)<R)blk[j*FN+i]=1}{const i=Math.floor(ci),j=Math.floor(cj);if(i>=0&&j>=0&&i<FN&&j<FN)blk[j*FN+i]=1}};
  const box=(x,y,w,h,a)=>{const c=Math.cos(a),s=Math.sin(a),r=Math.ceil(Math.hypot(w,h)/FC)+1,ci=Math.floor(x/FC),cj=Math.floor(y/FC);for(let b=-r;b<=r;b++)for(let e=-r;e<=r;e++){const i=ci+e,j=cj+b;if(i<0||j<0||i>=FN||j>=FN)continue;const dx=X(i)-x,dy=Y(j)-y,u=dx*c+dy*s,v=-dx*s+dy*c;if(Math.abs(u)<w&&Math.abs(v)<h)blk[j*FN+i]=1}};
  const pick=(set,q)=>{let a=0;for(const s of set){a+=s[1];if(q<a)return s}return set.at(-1)};
  const put=(k,x,y,o={})=>{const p={k,x,y,a:o.a??rnd(TAU),s:o.s??1,...o};props.push(p);const r=hitR(k,o.r||0,p.s);if(r)stamp(x,y,r);if(o.light)lights.push([x,y,o.light]);return p};
  const lights=[];
  // features first: buildings and set pieces claim their ground before the plants
  const fx=FEATURES[B.feature];const ctx={rooms,props,t,blk,FN,FC,F,X,Y,free,stamp,box,put,pathD,dist,fbm,hash,segs,lights,LEN};const feat=fx?fx(ctx,B):{};
  // the border forest of open maps: a wall of trees and bushes you can see
  const db=bfs(k=>t[k]!==9&&t[k]!==7&&t[k]!==0);
  for(let j=0;j<FN;j+=3)for(let i=0;i<FN;i+=3){const k=j*FN+i;if(t[k]!==9||db[k]>7)continue;const s=pick(B.thicket.set,hash(i,j,61));const x=X(i)+rnd(6,-6),y=Y(j)+rnd(6,-6);if(s[0]!=='fern'&&hash(i,j,63)<.55)put(s[0],x,y,{s:s[3]+rnd(s[4])})}
  for(let k=0;k<FN*FN;k++)if(t[k]===9){t[k]=4;blk[k]=1}
  // thickets: dense groups of whatever grows here, each blocking only its own footprint
  const thick=(i,j)=>{const k=j*FN+i,x=(i+.5)/F,y=(j+.5)/F;return t[k]===4&&!blk[k]&&pathD[k]>=2.4&&fbm(x*.15,y*.15,21)>=B.thicket.th};
  const ts=B.thicket.step||2;for(let j=2;j<FN-2;j+=ts)for(let i=2;i<FN-2;i+=ts){const ii=i+(hash(i,j,41)*2|0),jj=j+(hash(i,j,43)*2|0);if(!thick(ii,jj))continue;const x=X(ii)+rnd(5,-5),y=Y(jj)+rnd(5,-5),s=pick(B.thicket.set,hash(ii,jj,47));put(s[0],x,y,{s:s[3]+rnd(s[4]),r:s[2]})}
  for(const sc of B.scatter){let made=0;for(let n=0;n<sc.n*25&&made<sc.n;n++){const i=rnd(FN)|0,j=rnd(FN)|0,k=j*FN+i;if(t[k]!==sc.on&&!(sc.on===3&&t[k]===4))continue;if(blk[k])continue;
      if(sc.grove){const x=(i+.5)/F,y=(j+.5)/F;if(fbm(x*.15,y*.15,11)<sc.grove)continue}
      if(sc.r&&!free(i,j,Math.ceil(sc.r/FC),1.6))continue;put(sc.k,X(i),Y(j),{s:(sc.s||1)*(.8+rnd(.35)),r:sc.r||0,light:sc.light});made++}}
  if(B.shore)for(let n=0,made=0;n<800&&made<50;n++){const i=rnd(FN)|0,j=rnd(FN)|0,k=j*FN+i;if(t[k]!==2||blk[k])continue;const x=X(i),y=Y(j);if(props.some(p=>p.shore&&Math.hypot(p.x-x,p.y-y)<70))continue;const s=pick(B.shore,rnd());put(s[0],x,y,{shore:1,r:pathD[k]>1.6?s[2]:0});made++}
  // the rare guards the exit: keep a clear fighting ring there, so nobody gets wedged between bushes and stones
  {const e=rooms[LEN-1],ex=mid(e.cx),ey=mid(e.cy)-C*.8,R=C*2.7;for(let i=props.length-1;i>=0;i--){const q=props[i];if(Math.hypot(q.x-ex,(q.y-ey)*.8)<R+30&&!q.keep)props.splice(i,1)}
   for(let j=0;j<FN;j++)for(let i=0;i<FN;i++){if(Math.hypot(X(i)-ex,(Y(j)-ey)*.8)>=R)continue;const k=j*FN+i;blk[k]=0;if(t[k]===5||t[k]===9||t[k]===7)t[k]=3;else if(t[k]===0)t[k]=1}}
  const candles=feat.candles||[];
  const walk=k=>!blk[k]&&t[k]>=1&&t[k]!==5&&t[k]!==7,open=new Uint8Array(N*N);
  for(let cy=0;cy<N;cy++)for(let cx=0;cx<N;cx++){let n=0;for(let b=0;b<F;b++)for(let a=0;a<F;a++)if(walk((cy*F+b)*FN+cx*F+a))n++;open[cy*N+cx]=n>=16?1:0}
  for(const r of rooms)open[r.cy*N+r.cx]=1;
  for(let cy=0;cy<N;cy++)for(let cx=0;cx<N;cx++)if(pathD[(cy*F+2)*FN+cx*F+2]<1.1)open[cy*N+cx]=1;
  return{kind:'land',biome:B.id,open,rooms,candles,lights,seen:new Uint8Array(N*N),end:rooms[LEN-1],exit:{x:mid(rooms[LEN-1].cx),y:mid(rooms[LEN-1].cy)},fine:{F,FN,FC,t,blk},props,cove:feat.cove||rooms[0]}
}
for(const k in BIOMES)BIOMES[k].id=k;
// set pieces per biome
const FEATURES={
 cove(c,B){const{rooms,props,t,FN,FC,X,Y,free,stamp,box,put,dist,LEN}=c,R0=r=>[(r.cx+.5)*C,(r.cy+.5)*C];
  const cove=rooms.filter(r=>r.kind==='side').sort((a,b)=>b.w*b.h-a.w*a.h)[0]||rooms[Math.floor(LEN/2)];cove.cove=1;const[cx0,cy0]=R0(cove),candles=[];
  for(let n=0,made=0;n<40&&made<4;n++){const a=rnd(TAU),R=(Math.max(cove.w,cove.h)+1.5)*C,x=cx0+Math.cos(a)*R,y=cy0+Math.sin(a)*R*.85,i=Math.floor(x/FC),j=Math.floor(y/FC);
    if(!free(i,j,5)||props.some(p=>p.k==='shack'&&Math.hypot(p.x-x,p.y-y)<150))continue;const ang=Math.atan2(cy0-y,cx0-x)+rnd(.5,-.5);put('shack',x,y,{a:ang,face:1});box(x,y,46,36,ang);candles.push([x+Math.cos(ang)*52,y+Math.sin(ang)*52]);made++}
  {let best=null;for(let n=0;n<400;n++){const a=rnd(TAU),R=rnd(9,3)*C,x=cx0+Math.cos(a)*R,y=cy0+Math.sin(a)*R,i=Math.floor(x/FC),j=Math.floor(y/FC),k=j*FN+i;if(i<2||j<2||i>=FN-2||j>=FN-2)continue;if(t[k]===1&&dist[k]===1){const d=Math.hypot(x-cx0,y-cy0);if(!best||d<best.d)best={x,y,d,a:Math.atan2(y-cy0,x-cx0)}}}
    if(best){const len=4.5*C,px=best.x+Math.cos(best.a)*len*.45,py=best.y+Math.sin(best.a)*len*.45;put('pier',px,py,{a:best.a,long:1});candles.push([px+Math.cos(best.a)*len*.45,py+Math.sin(best.a)*len*.45]);
      const co=Math.cos(best.a),s=Math.sin(best.a);for(let u=-len*.55;u<len*.5;u+=FC*.5)for(let v=-26;v<=26;v+=FC*.5){const x=px+co*u-s*v,y=py+s*u+co*v,i=Math.floor(x/FC),j=Math.floor(y/FC);if(i>0&&j>0&&i<FN-1&&j<FN-1){const k=j*FN+i;if(t[k]<2)t[k]=6}}}}
  {let best=null;for(let n=0;n<600;n++){const i=rnd(FN)|0,j=rnd(FN)|0,k=j*FN+i;if(t[k]!==1||dist[k]<2||dist[k]>4)continue;const x=X(i),y=Y(j);if(props.some(p=>Math.hypot(p.x-x,p.y-y)<260))continue;if(rooms.some(r=>Math.hypot((r.cx+.5)*C-x,(r.cy+.5)*C-y)<C*3))continue;best={x,y};break}
    if(best){let gx=0,gy=0;for(let b=-6;b<=6;b++)for(let a=-6;a<=6;a++){const i=Math.floor(best.x/FC)+a,j=Math.floor(best.y/FC)+b;if(i<0||j<0||i>=FN||j>=FN)continue;const d=dist[j*FN+i];gx+=a*d;gy+=b*d}
      const ang=Math.atan2(gy,gx)+Math.PI/2+rnd(.5,-.5);put('wreck',best.x,best.y,{a:ang,long:1});box(best.x,best.y,150,52,ang)}}
  for(let n=0,made=0;n<160&&made<30;n++){const i=rnd(FN)|0,j=rnd(FN)|0,k=j*FN+i;if(t[k]<2||t[k]>4)continue;const x=X(i),y=Y(j);if(Math.hypot(x-cx0,y-cy0)>C*8&&rnd()<.6)continue;if(!free(i,j,2))continue;put(['barrel','crate','bones_a','bones_b'][rnd(4)|0],x,y,{r:10});made++}
  return{cove,candles}},
 farm(c,B){const{rooms,props,FC,free,box,put,stamp,segs}=c,candles=[];
  // farmsteads at the side rooms and a couple of main rooms: house, barn, haystacks, a fence line
  const spots=rooms.filter(r=>r.kind==='side').concat(rooms.filter(r=>r.kind==='main').slice(0,2));
  for(const r of spots){const cx=(r.cx+.5)*C,cy=(r.cy+.5)*C,a0=rnd(TAU);
    for(const[k,w,h,d]of[['farmhouse',100,80,r.w*C*.9+90],['barn',135,100,r.w*C*.9+120]]){for(let n=0;n<14;n++){const a=a0+(k==='barn'?2.4:0)+rnd(.8,-.4),x=cx+Math.cos(a)*d,y=cy+Math.sin(a)*d*.9,i=Math.floor(x/FC),j=Math.floor(y/FC);if(!free(i,j,7,1.4))continue;const ang=Math.atan2(cy-y,cx-x);put(k,x,y,{a:ang,face:1});box(x,y,w,h,ang+Math.PI/2);if(k==='farmhouse')candles.push([x+Math.cos(ang)*(h+14),y+Math.sin(ang)*(h+14)]);break}}}
  // fences beside the road
  for(const s of segs){const ax=(s[0]+.5)*C,ay=(s[1]+.5)*C,bx=(s[2]+.5)*C,by=(s[3]+.5)*C,l=Math.hypot(bx-ax,by-ay),a=Math.atan2(by-ay,bx-ax),nx=-Math.sin(a),ny=Math.cos(a);
    for(const side of[1,-1])for(let u=C*1.5;u<l-C*1.5;u+=118){if(rnd()<.25)continue;const x=ax+Math.cos(a)*u+nx*side*C*1.55,y=ay+Math.sin(a)*u+ny*side*C*1.55,i=Math.floor(x/FC),j=Math.floor(y/FC);if(!free(i,j,1,1.2))continue;put('fence',x,y,{a,long:1});box(x,y,58,6,a)}}
  // the windmill on a quiet spot
  for(let n=0;n<300;n++){const i=rnd(c.FN)|0,j=rnd(c.FN)|0;if(!free(i,j,8,2.6))continue;put('windmill',c.X(i),c.Y(j),{a:rnd(TAU)});stamp(c.X(i),c.Y(j),70);break}
  for(let n=0,m=0;n<200&&m<3;n++){const i=rnd(c.FN)|0,j=rnd(c.FN)|0;if(!free(i,j,3,2))continue;put(n%2?'well':'cart',c.X(i),c.Y(j),{a:rnd(TAU),long:1,r:n%2?30:0});if(!(n%2))box(c.X(i),c.Y(j),48,22,0);m++}
  return{candles}},
 graves(c,B){const{rooms,FC,free,put,box,segs}=c,candles=[];
  for(const r of rooms){if(r.kind==='start')continue;const cx=(r.cx+.5)*C,cy=(r.cy+.5)*C,a=rnd(2)<1?0:Math.PI/2,co=Math.cos(a),s=Math.sin(a);
    // rows of graves in the room, an aisle down the middle
    for(let u=-r.w+1;u<=r.w-1;u++)for(let v=-r.h+1;v<=r.h-1;v+=1.2){if(Math.abs(u)<1.2||rnd()<.25)continue;const x=cx+(u*co-v*s)*C*.62,y=cy+(u*s+v*co)*C*.62,i=Math.floor(x/FC),j=Math.floor(y/FC);if(!free(i,j,1,.9))continue;put(['grave_a','grave_b','grave_c'][rnd(3)|0],x,y,{a:a+Math.PI/2+rnd(.25,-.25),face:1,r:11})}
    if(r.kind==='side'||r.kind==='exit'){for(let n=0;n<20;n++){const q=rnd(TAU),d=(Math.max(r.w,r.h)+1.2)*C,x=cx+Math.cos(q)*d,y=cy+Math.sin(q)*d,i=Math.floor(x/FC),j=Math.floor(y/FC);if(!free(i,j,7,1.4))continue;const ang=Math.atan2(cy-y,cx-x);put('mausoleum',x,y,{a:ang,face:1});box(x,y,85,70,ang+Math.PI/2);candles.push([x+Math.cos(ang)*95,y+Math.sin(ang)*95]);break}}}
  for(const s of segs){const ax=(s[0]+.5)*C,ay=(s[1]+.5)*C,bx=(s[2]+.5)*C,by=(s[3]+.5)*C,l=Math.hypot(bx-ax,by-ay),a=Math.atan2(by-ay,bx-ax),nx=-Math.sin(a),ny=Math.cos(a);
    for(const side of[1,-1])for(let u=C*1.6;u<l-C*1.6;u+=118){if(rnd()<.3)continue;const x=ax+Math.cos(a)*u+nx*side*C*1.5,y=ay+Math.sin(a)*u+ny*side*C*1.5,i=Math.floor(x/FC),j=Math.floor(y/FC);if(!free(i,j,1,1.2))continue;put('iron_fence',x,y,{a,long:1});box(x,y,58,5,a)}}
  for(let n=0,m=0;n<300&&m<3;n++){const i=rnd(c.FN)|0,j=rnd(c.FN)|0;if(!free(i,j,3,2))continue;put('statue',c.X(i),c.Y(j),{r:18});m++}
  return{candles}},
 city(c,B){const{rooms,FC,free,put,box,segs}=c,candles=[];
  // houses line the streets, front doors to the road
  for(const s of segs){const ax=(s[0]+.5)*C,ay=(s[1]+.5)*C,bx=(s[2]+.5)*C,by=(s[3]+.5)*C,l=Math.hypot(bx-ax,by-ay),a=Math.atan2(by-ay,bx-ax),nx=-Math.sin(a),ny=Math.cos(a);
    for(const side of[1,-1])for(let u=C*1.8;u<l-C*1.8;u+=rnd(260,200)){const x=ax+Math.cos(a)*u+nx*side*C*2.6,y=ay+Math.sin(a)*u+ny*side*C*2.6,i=Math.floor(x/FC),j=Math.floor(y/FC);if(!free(i,j,6,1.4))continue;const ang=Math.atan2(-ny*side,-nx*side);
      put(rnd()<.35?'house_ruin':rnd()<.5?'house_a':'house_b',x,y,{a:ang,face:1});box(x,y,95,75,ang+Math.PI/2);if(rnd()<.4)candles.push([x+Math.cos(ang)*92,y+Math.sin(ang)*92])}}
  for(const r of rooms){const cx=(r.cx+.5)*C,cy=(r.cy+.5)*C;if(r.kind==='start')continue;
    if(rnd()<.5){const i=Math.floor(cx/FC),j=Math.floor(cy/FC);if(free(i,j,5,.5)){put('fountain',cx,cy,{r:48});continue}}
    for(let q=0;q<4;q++){const a=q/4*TAU+.78,x=cx+Math.cos(a)*r.w*C*.7,y=cy+Math.sin(a)*r.h*C*.7,i=Math.floor(x/FC),j=Math.floor(y/FC);if(free(i,j,1,.8))put(rnd()<.5?'column':'column_broken',x,y,{r:12})}}
  return{candles}},
 ruins(c,B){const{rooms,FC,free,put,box}=c,candles=[];
  for(const r of rooms){if(r.kind==='start')continue;const cx=(r.cx+.5)*C,cy=(r.cy+.5)*C;
    // a ring of columns, some fallen, and an arch
    const n=6+(rnd(4)|0);for(let q=0;q<n;q++){const a=q/n*TAU,x=cx+Math.cos(a)*(r.w+.6)*C,y=cy+Math.sin(a)*(r.h+.6)*C,i=Math.floor(x/FC),j=Math.floor(y/FC);if(free(i,j,1,.8))put(rnd()<.55?'column':'column_broken',x,y,{r:12})}
    if(rnd()<.6){for(let k=0;k<10;k++){const a=rnd(TAU),x=cx+Math.cos(a)*(r.w+1.8)*C,y=cy+Math.sin(a)*(r.h+1.8)*C,i=Math.floor(x/FC),j=Math.floor(y/FC);if(!free(i,j,4,1.2))continue;put('arch',x,y,{a:a+Math.PI/2,long:1});box(x+Math.cos(a+Math.PI/2)*48,y+Math.sin(a+Math.PI/2)*48,10,12,a);box(x-Math.cos(a+Math.PI/2)*48,y-Math.sin(a+Math.PI/2)*48,10,12,a);break}}
    candles.push([cx+r.w*C*.5,cy])}
  return{candles}},
 camp(c,B){const{rooms,FC,free,put}=c,candles=[];
  for(const r of rooms.filter(r=>r.kind==='side')){const cx=(r.cx+.5)*C,cy=(r.cy+.5)*C;candles.push([cx,cy]);for(let q=0;q<5;q++){const a=q/5*TAU,x=cx+Math.cos(a)*90,y=cy+Math.sin(a)*90,i=Math.floor(x/FC),j=Math.floor(y/FC);if(free(i,j,1,.5))put(q%2?'stump':'bone_pile',x,y,{r:9})}}
  return{candles}},
 mine(c,B){const{rooms,FC,free,put,box,segs,t,FN}=c,candles=[];
  // rails along the tunnels, support beams across them, lanterns on the beams
  for(const s of segs){const ax=(s[0]+.5)*C,ay=(s[1]+.5)*C,bx=(s[2]+.5)*C,by=(s[3]+.5)*C,l=Math.hypot(bx-ax,by-ay),a=Math.atan2(by-ay,bx-ax),off=0,nx=-Math.sin(a),ny=Math.cos(a);
    for(let u=59;u<l-40;u+=118)put('rail',ax+Math.cos(a)*u+nx*off,ay+Math.sin(a)*u+ny*off,{a,long:1});
    for(let u=C*1.5;u<l-C;u+=C*3.2){const x=ax+Math.cos(a)*u,y=ay+Math.sin(a)*u;put('mine_beam',x,y,{a:a+Math.PI/2,long:1});box(x+nx*52,y+ny*52,7,7,a);box(x-nx*52,y-ny*52,7,7,a);if(rnd()<.5)candles.push([x+nx*40,y+ny*40])}}
  for(const r of rooms){const cx=(r.cx+.5)*C,cy=(r.cy+.5)*C;if(rnd()<.6){const i=Math.floor((cx+60)/FC),j=Math.floor(cy/FC);if(free(i,j,2,.6)){put('minecart',cx+60,cy,{a:rnd(TAU),long:1});box(cx+60,cy,28,18,0)}}}
  return{candles}},
 lava(c,B){const{t,FN,FC,X,Y,lights}=c;
  // lava lights the cave from below: a light on a few spots along every lava edge
  for(let n=0,m=0;n<3000&&m<14;n++){const i=rnd(FN)|0,j=rnd(FN)|0,k=j*FN+i;if(t[k]!==0)continue;if(lights.some(l=>Math.hypot(l[0]-X(i),l[1]-Y(j))<420))continue;lights.push([X(i),Y(j),[1,.32,.06],1]);m++}
  return{candles:[]}},
 none(){return{candles:[]}},
};
const makeBeach=(LEN,SIDE)=>makeLand(LEN,SIDE,BIOMES.isle);
// monsters that spawned somewhere you can't reach move to the nearest spot you can
function pruneMobs(){const f=S.z.fine,FN=f.FN,ok=k=>!f.blk[k]&&f.t[k]!==0&&f.t[k]!==5&&f.t[k]!==7,id=(x,y)=>Math.floor((y+FOOT)/f.FC)*FN+Math.floor(x/f.FC),seen=new Uint8Array(FN*FN),q=[id(S.p.x,S.p.y)];seen[q[0]]=1;
  for(let h=0;h<q.length;h++){const k=q[h];for(const d of[1,-1,FN,-FN]){const n=k+d;if(n<0||n>=FN*FN||seen[n]||!ok(n))continue;seen[n]=1;q.push(n)}}
  for(const m of S.mobs){const k=id(m.x,m.y);if(seen[k])continue;const i0=k%FN,j0=k/FN|0;let done=0;for(let r=1;r<30&&!done;r++)for(let b=-r;b<=r&&!done;b++)for(let a=-r;a<=r;a++){if(Math.max(Math.abs(a),Math.abs(b))!==r)continue;const i=i0+a,j=j0+b;if(i<0||j<0||i>=FN||j>=FN)continue;const n=j*FN+i;if(seen[n]){m.x=(i+.5)*f.FC;m.y=(j+.5)*f.FC-FOOT;m.hx=m.x;m.hy=m.y;done=1;break}}}}

// the hideout: a ruined chapel courtyard turned into a camp, with the people you trade with
let RUN_S=null;
// shots and sight fly over deep water; only walls, rocks, cliffs and props stop them
const sight=(x,y)=>{const f=S.z.fine;if(f){const i=Math.floor(x/f.FC),j=Math.floor(y/f.FC);if(i<0||j<0||i>=f.FN||j>=f.FN)return true;const k=j*f.FN+i,t=f.t[k];return f.blk[k]===1||t===5||t===7}return solid(x,y)};
const SKINS={isle:'drowned',bog:'drowned',flooded:'drowned',fjord:'frost',pass:'frost',glacier:'frost',caldera:'ash'};
const NPCS=[{k:'npc_trader',tab:'vendor',name:'Odo the Trader',at:[4.2,-2.6]},{k:'npc_mystic',tab:'gems',name:'Sister Vey, gem cutter',at:[-4.4,-2.6]},{k:'npc_smith',tab:'gear',name:'Brann the Smith',at:[5,2.4]},{k:'npc_cartographer',tab:'map',name:'Old Ilse, maps',at:[-5,2.2]},{k:'statue',tab:'passives',name:'The Mourner, passives',at:[0,6.2]},{k:'map_device',tab:'map',name:'Map device',at:[0,-5.2]}];
function makeHaven(){const F=4,FN=N*F,FC=C/F,t=new Uint8Array(FN*FN).fill(7),blk=new Uint8Array(FN*FN),c0=31,props=[],lights=[],X=i=>(i+.5)*FC,Y=j=>(j+.5)*FC;
  const h=(x,y)=>{const s=Math.sin(x*127.1+y*311.7)*43758.5;return s-Math.floor(s)};
  for(let j=0;j<FN;j++)for(let i=0;i<FN;i++){const x=(i+.5)/F-c0-.5,y=(j+.5)/F-c0-.5,d=Math.hypot(x/7.8,y/6.8)+(h(Math.floor(x*.7),Math.floor(y*.7))-.5)*.06;if(d<1)t[j*FN+i]=d<.45?2:d>.86&&h(i>>2,j>>2)<.35?4:3}
  const cx=(c0+.5)*C,cy=(c0+.5)*C,stamp=(x,y,R)=>{const r=Math.ceil(R/FC)+1,ci=Math.floor(x/FC),cj=Math.floor(y/FC);for(let b=-r;b<=r;b++)for(let a=-r;a<=r;a++){const i=ci+a,j=cj+b;if(i<0||j<0||i>=FN||j>=FN)continue;if(Math.hypot(X(i)-x,Y(j)-y)<R)blk[j*FN+i]=1}};
  const put=(k,dx,dy,o={})=>{dx*=.74;dy*=.74;const x=cx+dx*C,y=cy+dy*C,a=o.face?Math.atan2(cy-y,cx-x):o.a??0;props.push({k,x,y,a,s:o.s||1,face:o.face?1:0,long:o.long?1:0});if(o.r)stamp(x,y,o.r);if(o.light)lights.push([x,y,o.light,o.big])};
  const npcs=NPCS.map(n=>({...n,x:cx+n.at[0]*.74*C,y:cy+n.at[1]*.74*C}));
  for(const n of NPCS)put(n.k,n.at[0],n.at[1],{face:1,r:n.k==='map_device'?55:n.k==='statue'?20:16,light:n.k==='map_device'?[.3,1,.8]:n.k==='statue'?null:[.9,.75,.5]});
  put('campfire',0,.6,{r:30,light:[1,.5,.15],big:1});put('tent',-6.6,-4.4,{face:1,r:60});put('tent',6.6,-4.4,{face:1,r:60});put('stash',2.2,4.6,{face:1,r:30});
  put('anvil',6.3,3.6,{face:1,r:30,light:[1,.35,.08]});put('gem_table',-5.8,-3.9,{face:1,r:30,light:[1,.6,.3]});put('map_table',-6.3,3.4,{face:1,r:30,light:[1,.6,.3]});
  put('banner',-2.6,-7,{r:8});put('banner',2.6,-7,{r:8});put('training_dummy',-3,5.3,{face:1,r:12});put('weapon_rack',4.6,6,{face:1,long:1,r:20});
  for(let q=0;q<18;q++){const a=q/18*TAU,dx=Math.cos(a)*9.3,dy=Math.sin(a)*8.1;if(Math.abs(Math.sin(a)-1)<.05)continue;put(q%2?(q%3?'column':'column_broken'):(q%4?'wall_broken_a':'wall_a'),dx,dy,{face:q%2===0,r:q%2?14:26})}
  // decorations: a different handful of trophies and clutter each time you come home
  const DECO=[['barrel',12],['crate',12],['bone_pile',12],['sarcophagus',22],['brazier',12,[1,.5,.15]],['cart',26],['well',22],['scarecrow',8],['crystal_c',16,[.6,.35,1]],['mushroom_glow',9,[.3,1,.8]],['obelisk',14],['grave_b',10],['haystack',20],['fountain',30],['statue',16],['lantern',8,[1,.6,.3]],['ore_pile',14],['minecart',18],['bone_spire',12],['pine_snow',12],['ice_shard_a',12],['lava_rock',13,[.8,.25,.05]],['palm_b',12],['stump',9]].filter(d=>ART.m[d[0]]);
  const SLOT=[[-7.6,-1],[7.6,-1],[-7,1.2],[7.2,1.4],[-4.6,6.6],[1.6,7],[-8,-3.2],[8,-3.4],[-1.2,-8.2],[1.6,-8.2],[-5,-6.8],[5.2,-6.6]];
  for(const[dx,dy]of SLOT){if(rnd()<.2)continue;const d=DECO[rnd(DECO.length)|0];put(d[0],dx,dy,{a:rnd(TAU),r:d[1],light:d[2]})}
  for(const[a,b]of[[-2,8.4],[2,8.4]])put('arch',a*0,b,{a:0,long:1});
  const rooms=[{cx:c0,cy:c0,w:6,h:6,kind:'start',from:-1}],open=new Uint8Array(N*N);
  for(let cy=0;cy<N;cy++)for(let cx2=0;cx2<N;cx2++){let n=0;for(let b=0;b<F;b++)for(let a=0;a<F;a++){const k=(cy*F+b)*FN+cx2*F+a;if(!blk[k]&&t[k]!==7)n++}open[cy*N+cx2]=n>=16?1:0}
  open[c0*N+c0]=1;
  return{kind:'land',biome:'haven',haven:1,open,rooms,candles:[[cx-2.4*C,cy-1.2*C],[cx+2.4*C,cy-1.2*C]],lights,seen:new Uint8Array(N*N),end:rooms[0],exit:{x:-1e5,y:-1e5},fine:{F,FN,FC,t,blk},props,npcs,cove:rooms[0]}}
function toHaven(msg=''){if(S&&!S.haven&&mode!=='start')RUN_S=S;audio();build();fresh({place:'haven',zone:0,tier:1,size:0,mods:[]});S.mobs.length=0;S.packs.length=0;S.total=0;S.haven=1;S.rare={life:0,x:0,y:0,pack:{awake:false},mods:[],name:''};
  S.p.y+=2*C;S.cam.y=S.p.y;mode='play';show();if(msg)S.say={t:3,c:'#e6dcc8',s:msg}}
const TALK=(()=>{const b=document.createElement('button');b.id='talk';b.hidden=true;b.style.cssText='position:fixed;left:50%;bottom:22%;transform:translateX(-50%);z-index:30;padding:10px 18px;font:600 15px Georgia,serif;color:#e6dcc8;background:rgba(20,16,14,.82);border:1px solid #7a6440;border-radius:6px';b.onclick=e=>{e.stopPropagation();if(S?.haven&&S.near)openNpc(S.near)};document.body.appendChild(b);return b})();
function openNpc(n){TALK.hidden=true;tab=n.tab;hideout(n.name)}
function havenTick(){const p=S.p;let b=null,bd=95;for(const n of S.z.npcs){const d=Math.hypot(n.x-p.x,n.y-p.y-12);if(d<bd){bd=d;b=n}}S.near=b;TALK.hidden=!b||mode!=='play';if(b)TALK.textContent='Talk to '+b.name;p.life=P.life;p.mana=P.mana}
addEventListener('keydown',e=>{if((e.key==='e'||e.key==='E')&&mode==='play'&&S?.haven&&S.near)openNpc(S.near)});

// leaps, pulls and shoves can leave a body inside a rock or a bush. Every few frames, step it out to the nearest free spot
function unstick(){const F=S.z.fine,free=(x,y)=>!solid(x,y+FOOT);for(const e of[S.p,...S.mobs]){if(e.air>0||e.life<=0||free(e.x,e.y))continue;
  out:for(let R=1;R<7;R++)for(let a=0;a<8+R*4;a++){const t=a/(8+R*4)*TAU,x=e.x+Math.cos(t)*R*F.FC,y=e.y+Math.sin(t)*R*F.FC;if(free(x,y)){e.x=x;e.y=y;break out}}}}

// lurkers: some archers in watery zones are drowned horrors rooted in the shallows near their pack
const LURK=new Set(['isle','bog','flooded','jungle','fjord','grove','farm']);
function lurkers(){const F=S.z.fine;if(!F||!K3x('lurker')||!LURK.has(S.z.biome))return;let n=0;for(const k of S.packs){if(k.rare||n>=7)continue;const ar=k.mobs.filter(m=>m.type==='archer');if(!ar.length)continue;
  const c=k.mobs[0];let spots=[];const ci=Math.floor(c.x/F.FC),cj=Math.floor((c.y+FOOT)/F.FC);
  for(let b=-14;b<=14;b+=2)for(let a=-14;a<=14;a+=2){const i=ci+a,j=cj+b,q=j*F.FN+i;if(i<2||j<2||i>=F.FN-2||j>=F.FN-2)continue;if(F.t[q]===1&&!F.blk[q]&&Math.hypot(a,b)>4)spots.push([i,j])}
  if(spots.length<2)continue;for(const m of ar){const[i,j]=spots.splice(rnd(spots.length)|0,1)[0];m.x=(i+.5)*F.FC;m.y=(j+.5)*F.FC-FOOT;m.hx=m.x;m.hy=m.y;m.lurk=1;m.speed=0;m.s*=.9;m.life*=1.3;m.max=m.life;n++;if(!spots.length)break}}}
const K3x=k=>typeof K3!=='undefined'&&!!K3[k];

// the hero finds a way: if the way you push is blocked a little ahead, look for a short route around (rocks, trunks, walls, posts)
// and walk its first stretch. Works the same for stick, keys, mouse-drag and controller, since they all just give a direction.
const HS={t:0,d:null,want:null};
function steer(v){const m=Math.hypot(v[0],v[1]);if(m<.05||!S||S.dead){HS.d=null;return v}const p=S.p,r=T.player.r,ux=v[0]/m,uy=v[1]/m;
  const clear=(ax,ay,dx,dy,L)=>{for(let u=8;u<=L;u+=8)if(blocked(ax+dx*u,ay+dy*u,r))return false;return true};
  if(clear(p.x,p.y,ux,uy,46)){HS.d=null;return v}
  // keep a route for a moment so it doesn't flip sides every frame
  if(HS.d&&HS.t>0&&HS.want&&HS.want[0]*ux+HS.want[1]*uy>.9){HS.t-=1/60;if(clear(p.x,p.y,HS.d[0],HS.d[1],14))return[HS.d[0]*m,HS.d[1]*m]}
  const G=15,R=12,W=2*R+1,gx=p.x+ux*190,gy=p.y+uy*190,dist=new Float32Array(W*W).fill(1e9),from=new Int16Array(W*W).fill(-1),free=new Int8Array(W*W).fill(-1);
  const ok=k=>{if(free[k]<0){const i=k%W-R,j=(k/W|0)-R;free[k]=blocked(p.x+i*G,p.y+j*G,r)?0:1}return free[k]===1};
  const s0=R*W+R;dist[s0]=0;free[s0]=1;const q=[s0];let best=s0,bs=Math.hypot(gx-p.x,gy-p.y);
  // small Dijkstra on a 25x25 patch around the hero
  for(let h=0;h<q.length&&h<900;h++){const k=q[h],i=k%W,j=k/W|0;
    for(const[a,b,c]of[[1,0,1],[-1,0,1],[0,1,1],[0,-1,1],[1,1,1.41],[1,-1,1.41],[-1,1,1.41],[-1,-1,1.41]]){const ni=i+a,nj=j+b;if(ni<0||nj<0||ni>=W||nj>=W)continue;const n=nj*W+ni;
      if(!ok(n)||(a&&b&&(!ok(j*W+ni)||!ok(nj*W+i))))continue;const nd=dist[k]+c;if(nd<dist[n]){if(dist[n]===1e9)q.push(n);dist[n]=nd;from[n]=k;
        const x=p.x+(ni-R)*G,y=p.y+(nj-R)*G,sc=Math.hypot(gx-x,gy-y)+nd*G*.35;if(sc<bs){bs=sc;best=n}}}}
  if(best===s0)return v;let k=best,path=[];while(k!==s0&&k>=0){path.push(k);k=from[k]}path.reverse();
  const w=path[Math.min(2,path.length-1)],tx=(w%W-R)*G,ty=((w/W|0)-R)*G,tl=Math.hypot(tx,ty)||1,dx=tx/tl,dy=ty/tl;
  if(dx*ux+dy*uy<-.2)return v;HS.d=[dx,dy];HS.want=[ux,uy];HS.t=.25;return[dx*m,dy*m]}

// bodies don't stack on the hero: a soft push, like monsters give each other
function bodyRoom(){const p=S.p;for(const m of S.mobs){if(m.air>0||m.life<=0)continue;const dx=m.x-p.x,dy=m.y-p.y,d=Math.hypot(dx,dy),min=(Math.min(m.r,20)+11)*.85;
  if(d<min&&d>.01){const u=(min-d)/d*.25;move(m,dx*u,dy*u,Math.min(m.r,20)*.85)}}}
