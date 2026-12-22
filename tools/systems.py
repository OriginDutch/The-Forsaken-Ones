# Step 2: systems (design doc "Build order", decided 21 Dec 2026).
# - Targeting: Smart (Doom-marked, then priority enemies, then nearest; a shielded enemy facing you is skipped while anything else is in range),
#   Nearest, or Manual focus. Tap or click an enemy to focus it; a ring marks the target. L3 cycles targets on a controller.
# - Summoned enemies (raised by rares, later crawlers and wisps) give no loot, no flask charge and no kill effects.
# - Boss camera: zooms out 15% while a boss is awake and close; boss and rare attacks from off-screen show an arrow on that screen edge.
# - Taunt: a minion with taunt (the Bone colossus, later) pulls normal and magic melee enemies to itself; rares and bosses ignore it.
# Projectiles already hit whatever is in the way (bolts stop at the first enemy they touch); lobbed skills fly over. No change needed.
JS = r"""
/* ---------- targeting ---------- */
let TMODE='smart';try{TMODE=localStorage.getItem('exile.target')||'smart'}catch{}
const TMODES={smart:'Smart',nearest:'Nearest',manual:'Manual focus'};
function tLabel(){const b=$('tgt');if(b)b.textContent='Targeting: '+TMODES[TMODE]}
function canHit(p,m,range){if(!m||m.life<=0||!m.pack.awake)return false;const d=Math.hypot(m.x-p.x,m.y-p.y)-(m.rare?20:0);return d<range&&onScreen(m.x,m.y)&&los(p.x,p.y,m.x,m.y)}
// a shield that faces you (the coffin guard's lid, later) makes an enemy a bad pick while anything else is in range
const shielded=(m,p)=>m.lid!=null&&Math.abs(wrapA(Math.atan2(p.y-m.y,p.x-m.x)-m.lid))<.61;
function autoTarget(p,range){const f=S.focus;if(f&&(f.life<=0||!S.mobs.includes(f)))S.focus=null;
  if(S.focus&&canHit(p,S.focus,range*1.15))return S.focus;   // your pick wins while it can be hit
  if(TMODE==='manual')return null;                           // manual: only what you picked
  let best=null,bs=-1e9;for(const m of S.mobs){if(!canHit(p,m,range))continue;const d=Math.hypot(m.x-p.x,m.y-p.y)-(m.rare?20:0);let s=-d;
    if(TMODE==='smart'){if(m.doomT>0)s+=1e5;else if(m.prio)s+=5e4;if(shielded(m,p))s-=2e5}
    if(s>bs){bs=s;best=m}}return best}
function focusAt(x,y){let b=null,bd=46;for(const m of S.mobs){if(m.life<=0)continue;const d=Math.hypot(m.x-x,m.y-6-y);if(d<bd+m.r*.5){bd=d;b=m}}return pickMob(b)}
function focusScreen(sx,sy){let b=null,bd=1e9;for(const m of S.mobs){if(m.life<=0||!onScreen(m.x,m.y))continue;const q=project(wx(m.x),wy(m.y),.45),r=(m.boss?70:m.rare?52:34),d=Math.hypot(q[0]-sx,q[1]-sy);if(d<r&&d<bd){bd=d;b=m}}return pickMob(b)}
function pickMob(b){if(!b)return false;S.focus=b;if(los(S.p.x,S.p.y,b.x,b.y))wake(b.pack);return true}
function cycleFocus(){const p=S.p,c=S.mobs.filter(m=>canHit(p,m,BS.main.range*1.15)).sort((a,b)=>Math.hypot(a.x-p.x,a.y-p.y)-Math.hypot(b.x-p.x,b.y-p.y));if(!c.length){S.focus=null;return}const i=c.indexOf(S.focus);S.focus=c[(i+1)%c.length]}
// a short tap or click on an enemy focuses it (in a run); in the hideout the same tap walks to an NPC
addEventListener('pointerup',e=>{if(!S||S.haven||mode!=='play'||e.target!==cv||!tapD||e.pointerId!==tapD.id)return;if(performance.now()-tapD.t>350||Math.hypot(e.clientX-tapD.x,e.clientY-tapD.y)>12)return;focusScreen(...loc(e))},true);
/* ---------- boss camera and edge warnings ---------- */
let bossZ=1;function bossNear(){const p=S.p;for(const m of S.mobs)if(m.boss&&m.life>0&&m.pack.awake&&Math.hypot(m.x-p.x,m.y-p.y)<700)return true;return false}
function edgeWarn(now){if(mode!=='play'||!S||S.haven)return;const p=S.p,B=new Map(),add=(x,y)=>{if(onScreen(x,y))return;const k=Math.round(Math.atan2(y-p.y,x-p.x)/(TAU/16));if(!B.has(k))B.set(k,[x,y])};
  for(const s of S.slams)if(Math.hypot(s.x-p.x,s.y-p.y)<s.R+150)add(s.x,s.y);
  for(const{m}of S.charges)if(m.ch&&m.ch.up>0&&Math.hypot(m.x-p.x,m.y-p.y)<T.rare.chargeLen+200)add(m.x,m.y);
  for(const s of S.spit)if(/Abbot|rare|champion/i.test(s.who||'')&&Math.hypot(s.x-p.x,s.y-p.y)<520&&(s.vx*(p.x-s.x)+s.vy*(p.y-s.y))>0)add(s.x,s.y);
  if(!B.size)return;const L=70,R=W-96,T_=72,Bm=H-112,cx=W/2,cy=H/2;g.save();g.globalAlpha=.7+.3*Math.sin(now/90);g.fillStyle='#ff3b2a';g.strokeStyle='#2a0805';g.lineWidth=3;
  for(const[x,y]of B.values()){const q=project(wx(x),wy(y),.3);let sx=q[0],sy=q[1];if(q[2]<0){sx=W-sx;sy=H-sy}const dx=sx-cx,dy=sy-cy,k=Math.min((dx>0?R-cx:cx-L)/Math.abs(dx||1e-6),(dy>0?Bm-cy:cy-T_)/Math.abs(dy||1e-6)),ex=cx+dx*k,ey=cy+dy*k,a=Math.atan2(dy,dx);
    g.setTransform(DPR,0,0,DPR,0,0);g.translate(ex,ey);g.rotate(a);g.beginPath();g.moveTo(18,0);g.lineTo(-11,-14);g.lineTo(-5,0);g.lineTo(-11,14);g.closePath();g.stroke();g.fill()}g.restore()}
{const ov_=overlay;overlay=function(now){ov_(now);edgeWarn(now)}}
/* ---------- taunt ---------- */
function taunter(m){if(m.rare||m.boss)return null;let b=null,bd=260;for(const a of S.pals){if(!a.taunt||a.life<=0)continue;const d=Math.hypot(a.x-m.x,a.y-m.y);if(d<bd&&los(m.x,m.y,a.x,a.y)){bd=d;b=a}}return b}
function hitPal(a,n){if(a.hp!=null){a.hp-=n;if(a.hp<=0)a.life=0}else a.life-=n;a.hit=1;bits(4,a.x,a.y,'#cfc6b0',90)}
"""

def game(r):
    # targeting
    r("    for(const m of S.mobs){if(!m.pack.awake)continue;const d=Math.hypot(m.x-p.x,m.y-p.y)-(m.rare?20:0);if(d<bd&&onScreen(m.x,m.y)&&los(p.x,p.y,m.x,m.y)){bd=d;t=m}}",
      "    t=autoTarget(p,bd);S.cur=t;")
    r('<button id="snd" class="q">Sound: on</button>','<button id="snd" class="q">Sound: on</button><button id="tgt" class="q">Targeting: Smart</button>')
    # the focus ring, on the ground under the target
    r("  for(const s of S.slams)flat(2,", "  if(!S.haven){const ring=(f,on)=>{const sz=f.boss?2.05:f.rare?1.6:1;flat(5,wx(f.x),wy(f.y),GT*(on?1.4:.6),(on?.95:.82)*sz,(on?.95:.82)*sz,0,on?[1.7,1.25,.45]:[1.15,1.05,.85],on?.95:.5)};if(S.focus&&S.focus.life>0)ring(S.focus,1);if(S.cur&&S.cur.life>0&&S.cur!==S.focus)ring(S.cur,0)}\n  for(const s of S.slams)flat(2,")
    r("else{const t=nearest(S.p.x,S.p.y,BS.main.range,[]);if(t&&t.pack.awake)castMain(t,e.m)}","else{const t=autoTarget(S.p,BS.main.range);if(t)castMain(t,e.m)}")
    # summoned enemies give nothing: no flask charge, no life on kill, no Shroud stacks, no burst chains
    r("function kill(m,a,push,sp,depth){\n  S.kills++;S.p.life=Math.min(P.life,S.p.life+(S.dead?0:P.lkill));if(P.U.shroud){S.rush=Math.min(20,S.rush+1);S.rushT=4}{const f=",
      "function kill(m,a,push,sp,depth){if(S.focus===m)S.focus=null;const fake=!!m.raised;\n  S.kills++;if(!fake){S.p.life=Math.min(P.life,S.p.life+(S.dead?0:P.lkill));if(P.U.shroud){S.rush=Math.min(20,S.rush+1);S.rushT=4}}{const f=fake?0:")
    r("  if(m.burnT>0&&sp?.burn)for(const q of S.mobs)","  if(!fake&&m.burnT>0&&sp?.burn)for(const q of S.mobs)")
    r("decal({i:look(m).n[m.id%4],x:m.x,y:m.y,f:m.f,s:m.s*.95,body:1,","decal({i:look(m).n[m.id%4],x:m.x,y:m.y,f:m.f,s:m.s*.95,body:fake?0:1,")
    r("  if(sp?.burst&&depth<(P.U.mitts?24:T.caps.depth))S.booms.push(", "  if(!fake&&sp?.burst&&depth<(P.U.mitts?24:T.caps.depth))S.booms.push(")
    # boss camera: 15% further out while a boss is awake and close
    r("cam.zoom+=(cam.wz-cam.zoom)*(1-Math.exp(-12*dt));", "bossZ+=((S&&!S.haven&&bossNear()?1/1.15:1)-bossZ)*(1-Math.exp(-2.5*dt));cam.zoom+=(cam.wz*bossZ-cam.zoom)*(1-Math.exp(-12*dt));")
    # taunt: plain melee enemies go for a taunting minion and hit it instead of you
    r("function mobStep(m,dt){ const p=S.p,G=T.ghoul,", "function mobStep(m,dt){ const tn=m.pack.awake&&!m.type.startsWith('archer')&&m.type!=='leaper'?taunter(m):null,p=tn||S.p,G=T.ghoul,")
    r("if(d<G.reach+14)hurt(m.dmg,m.set==='blue'?'a '+m.pack.magic.name+' ghoul':'a ghoul')", "if(d<G.reach+14){if(tn)hitPal(tn,m.dmg);else hurt(m.dmg,m.set==='blue'?'a '+m.pack.magic.name+' ghoul':'a ghoul')}")
    # L3 cycles targets (the one free controller button)
    r("if(hit(8))portal();if(hit(9))pause();", "if(hit(8))portal();if(hit(9))pause();if(hit(10))cycleFocus();")
    r("window.exile={", JS + "\n$('tgt').onclick=()=>{const k=Object.keys(TMODES);TMODE=k[(k.indexOf(TMODE)+1)%k.length];try{localStorage.setItem('exile.target',TMODE)}catch{}tLabel()};tLabel();\nwindow.exile={autoTarget,focusAt,focusScreen,mobScreen:m=>project(wx(m.x),wy(m.y),.45),cycleFocus,kill,hitMob,ghoulAt,servant,spawnBoss,get TMODE(){return TMODE},set TMODE(v){TMODE=v},get bossZ(){return bossZ},taunter,")
