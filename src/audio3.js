/* ---------- recorded sounds (ElevenLabs takes, every take used at random) ---------- */
const SFX=(()=>{
  const buf={},busy={},lastT={},lastI={},loops={};let bus=null,ready=false,loading=false;
  // loudness of each sound against the others, and its group
  const VOL={bolt_cast:.55,bolt_hit:.5,spear_cast:.55,spear_hit:.5,arc_cast:.5,arc_hit:.45,bomb_throw:.5,bomb_hit:.85,
    raise_dead:.7,bone_spikes:.7,soul_storm:.55,corpse_burst:.7,dash:.45,life_flask:.6,mana_flask:.6,player_hurt:.6,player_death:.9,no_mana:.75,
    bow_draw:.35,bow_shot:.45,ghoul_slash:.4,leaper_jump:.45,leaper_land:.6,acid_spit:.45,skeleton_death:.45,
    abbot_wake_sfx:.9,abbot_awake_voice:1,abbot_staff_slam:1,abbot_staff_charge:1,abbot_death_voice:1,abbot_death_sfx:.9,abbot_slam:.85,abbot_charge:.75,candle_fall:.55,
    gold_coins:.4,item_drop:.45,gem_drop:.55,currency_drop:.55,currency_drop_high:.9,rare_item_tink:.75,unique_item_tink:1,loot_pickup:.45,
    portal_open:.7,portal_open_loop:.4,zone_clear:.8,torch_loop:.5,dungeon_ambience:.3,ui_click:.45,ui_equip:.5,skill_gem_level_up:.7};
  const VOICE=/voice|staff_|no_mana/;
  const ok=()=>ready&&ac&&!mute&&ac.state==='running';
  function load(){if(loading||!ac||typeof SBANK==='undefined')return;loading=true;
    bus=ac.createGain();bus.gain.value=.9;const lim=ac.createDynamicsCompressor();lim.threshold.value=-6;lim.knee.value=6;lim.ratio.value=8;lim.attack.value=.003;lim.release.value=.15;bus.connect(lim);lim.connect(ac.destination);
    const jobs=[];for(const k in SBANK){buf[k]=[];for(const b64 of SBANK[k]){const a=Uint8Array.from(atob(b64),c=>c.charCodeAt(0)).buffer;
      jobs.push(ac.decodeAudioData(a).then(d=>buf[k].push(d)).catch(()=>{}))}}
    Promise.all(jobs).then(()=>{ready=true})}
  // how loud and where, from a spot in the game
  function place(x,y){if(!Number.isFinite(x)||!Number.isFinite(y)||!S?.p)return[1,0];const dx=x-S.p.x,dy=y-S.p.y,d=Math.hypot(dx,dy);
    const v=d<220?1:Math.max(.12,1-(d-220)/650);let sx=dx;try{const c=Math.cos(cam.yaw),s=Math.sin(cam.yaw);sx=dx*c+dy*s}catch{}
    return[v,clamp(sx/520,-.55,.55)]}
  function play(k,o={}){if(!ok())return null;const L=buf[k];if(!L||!L.length)return null;const t=ac.currentTime;
    if(t-(lastT[k]||0)<(o.gap??.05))return null;lastT[k]=t;
    const max=o.max??4;busy[k]=(busy[k]||[]).filter(n=>n.end>t);if(busy[k].length>=max){const n=busy[k].shift();try{n.g.gain.setTargetAtTime(0,t,.02);n.s.stop(t+.1)}catch{}}
    let i=Math.random()*L.length|0;if(L.length>1&&i===lastI[k])i=(i+1)%L.length;lastI[k]=i;
    const[pv,pan]=place(o.x,o.y),s=ac.createBufferSource(),g=ac.createGain();s.buffer=L[i];s.playbackRate.value=(o.rate??1)*(o.vary===0?1:1+(Math.random()-.5)*(o.vary??.06));
    g.gain.value=(VOL[k]??.6)*(o.vol??1)*pv;let out=g;if(pan&&ac.createStereoPanner){const p=ac.createStereoPanner();p.pan.value=pan;g.connect(p);out=p}
    out.connect(bus);s.connect(g);const st=t+(o.delay||0);s.start(st);
    let end=st+L[i].duration/s.playbackRate.value;if(o.cut&&o.cut<L[i].duration){g.gain.setValueAtTime(g.gain.value,st+o.cut-.35);g.gain.linearRampToValueAtTime(0,st+o.cut);s.stop(st+o.cut+.02);end=st+o.cut}
    const n={s,g,end};busy[k].push(n);return n}
  // a looping sound that fades to a wanted loudness
  function loop(k,want){if(!ready||!ac)return;let l=loops[k];const t=ac.currentTime;if(mute||ac.state!=='running')want=0;
    if(!l){if(want<=.001)return;const L=buf[k];if(!L||!L.length)return;const s=ac.createBufferSource(),g=ac.createGain();s.buffer=L[0];s.loop=true;g.gain.value=0;s.connect(g);g.connect(bus);s.start(t,Math.random()*L[0].duration);l=loops[k]={s,g,v:0}}
    const v=want*(VOL[k]??.5);if(Math.abs(v-l.v)>.003){l.g.gain.setTargetAtTime(v,t,.25);l.v=v}
    if(want<=.001&&l.v<=.003&&l.g.gain.value<.002){try{l.s.stop()}catch{}delete loops[k]}}
  let say=0;
  const voice=(k,o={})=>{if(!ok())return;const t=ac.currentTime;if(t<say&&!o.force)return;const n=play(k,{...o,vary:0,max:1,gap:.3});if(n)say=n.end+(o.rest??1.5)};
  return{load,play,loop,voice,ok,get ready(){return ready},buf};
})();

// the game's sound calls, now recorded; the old synth stays as the fallback until everything is decoded
const snd={
  cast:()=>{if(!SFX.ok())return snd0.cast();const id=BS.main?.id;SFX.play(id==='spear'?'spear_cast':'bolt_cast',{max:3})},
  zap:()=>{if(!SFX.ok())return snd0.zap();SFX.play('arc_cast',{max:2});SFX.play('arc_hit',{delay:.04,max:3})},
  tick:(sp,x,y)=>{if(!SFX.ok())return snd0.tick();SFX.play(sp?.id==='spear'?'spear_hit':'bolt_hit',{x,y,max:5,gap:.04})},
  blast:(x,y,big)=>{if(!SFX.ok())return big?snd0.nova():snd0.boom();SFX.play('bomb_hit',{x,y,vol:big?1:.75,rate:big?.92:1,max:4,gap:.06})},
  boom:()=>SFX.ok()?SFX.play('bomb_hit',{vol:.75}):snd0.boom(),
  nova:()=>SFX.ok()?SFX.play('bomb_hit'):snd0.nova(),
  die:m=>{if(!SFX.ok())return snd0.die();SFX.play('skeleton_death',{x:m?.x,y:m?.y,max:3,gap:.07})},
  burst:m=>{if(!SFX.ok())return snd0.nova();SFX.play('corpse_burst',{x:m?.x,y:m?.y})},
  rareDie:m=>{if(!SFX.ok())return snd0.nova();if(m?.boss){SFX.play('abbot_death_sfx');SFX.voice('abbot_death_voice',{delay:.25,force:1})}else SFX.play('corpse_burst',{x:m?.x,y:m?.y,vol:1.2,rate:.85})},
  win:()=>SFX.ok()?SFX.play('zone_clear'):snd0.nova(),
  hurt:()=>SFX.ok()?SFX.play('player_hurt',{gap:.3,max:1}):snd0.hurt(),
  end:()=>{if(!SFX.ok())return snd0.end();SFX.play('player_death',{vary:0})},
  dash:()=>SFX.ok()?SFX.play('dash'):snd0.dash(),
  charge:m=>{if(!SFX.ok())return snd0.dash();SFX.play('abbot_charge',{x:m.x,y:m.y});if(m.boss&&Math.random()<.5)SFX.voice('abbot_staff_charge',{rest:5})},
  rage:()=>{if(!SFX.ok())return snd0.slam();SFX.play('abbot_slam');SFX.voice('abbot_staff_slam',{force:1,rest:3})},
  taunt:m=>{if(SFX.ok()&&Math.random()<.3)SFX.voice('abbot_staff_slam',{rest:6})},
  land:s=>{if(!SFX.ok())return snd0.slam();s.who==='falling candles'?SFX.play('candle_fall',{x:s.x,y:s.y,max:4,gap:.09}):SFX.play('abbot_slam',{x:s.x,y:s.y,max:2,gap:.12})},
  slam:()=>SFX.ok()?SFX.play('abbot_slam'):snd0.slam(),
  wakePack:k=>{if(!SFX.ok())return snd0.wake();if(k.mobs?.some(m=>m.boss)){SFX.play('abbot_wake_sfx');SFX.voice('abbot_awake_voice',{delay:.5,force:1})}},
  wake:()=>SFX.ok()?SFX.play('raise_dead',{vol:.6}):snd0.wake(),
  portal:()=>SFX.ok()?SFX.play('portal_open'):snd0.wake(),
  flask:()=>SFX.ok()?SFX.play('life_flask'):snd0.sip(),
  mflask:()=>SFX.ok()?SFX.play('mana_flask'):snd0.sip(),
  sip:()=>SFX.ok()?SFX.play('life_flask'):snd0.sip(),
  draw:m=>{if(SFX.ok())SFX.play('bow_draw',{x:m.x,y:m.y,max:3})},
  bow:m=>SFX.ok()?SFX.play('bow_shot',{x:m?.x,y:m?.y,max:3}):snd0.bow(),
  leap:m=>SFX.ok()?SFX.play('leaper_jump',{x:m?.x,y:m?.y}):snd0.leap(),
  thud:m=>{if(SFX.ok())SFX.play('leaper_land',{x:m.x,y:m.y})},
  claw:m=>{if(SFX.ok())SFX.play('ghoul_slash',{x:m.x,y:m.y,max:3,gap:.08})},
  no:()=>SFX.ok()?SFX.voice('no_mana',{rest:3.5}):snd0.no(),
  spike:()=>SFX.ok()?SFX.play('bone_spikes'):snd0.spike(),
  storm:()=>SFX.ok()?SFX.play('soul_storm',{cut:4.3,max:3,vary:0}):snd0.storm(),
  raise:()=>SFX.ok()?SFX.play('raise_dead'):snd0.raise(),
  throw:()=>SFX.ok()?SFX.play('bomb_throw'):snd0.throw(),
  spit:()=>SFX.ok()?SFX.play('acid_spit',{max:2}):snd0.spit(),
  coin:()=>SFX.ok()?SFX.play('gold_coins',{max:3,gap:.06}):snd0.coin(),
  gem:()=>SFX.ok()?SFX.play('ui_equip'):snd0.gem(),
  take:()=>SFX.ok()?SFX.play('loot_pickup'):snd0.gem(),
  lvl:()=>SFX.ok()?SFX.play('skill_gem_level_up'):snd0.gem(),
  drop:()=>SFX.ok()?SFX.play('gem_drop'):snd0.drop(),
  click:()=>{if(SFX.ok())SFX.play('ui_click',{max:2,gap:.04})},
  // loot: g 1 plain, 2 magic, 3 good rare, 4 unique or tear, 5 jackpot unique
  tink:(g,o)=>{if(!SFX.ok())return false;
    if(g===5)SFX.play('unique_item_tink');
    else if(g===4)SFX.play(o?.orb?'currency_drop_high':'unique_item_tink',{vol:o?.orb?1:.8});
    else if(g===3)SFX.play('rare_item_tink',{max:2});
    else if(o?.orb)SFX.play('currency_drop',{vol:g>1?1:.7,max:3});
    else SFX.play('item_drop',{vol:g>1?.9:.6,max:3});
    return true},
};
// ambience: the crypt while in a run, torches close by, the portal while it opens
function sfxTick(){if(!SFX.ready)return;const run=mode==='play'&&!S?.dead&&V?.run;SFX.loop('dungeon_ambience',run?1:0);
  let tv=0;if(run&&typeof L3!=='undefined'&&L3.props){for(const q of L3.props){if(q.k!=='torch')continue;const d=Math.hypot(q.x-S.p.x,q.y-S.p.y);if(d<420)tv=Math.max(tv,1-d/420)}}SFX.loop('torch_loop',tv*tv);
  SFX.loop('portal_open_loop',mode==='play'&&S?.p?.port>0?1:0)}
