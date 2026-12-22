# Step 4: new skills (rules from the New content proposals page, decided 21 Dec 2026).
# Batch 1, no new models: Doom mark, Bone cage, Plague nova, Banshee wail.
SKILLS = r"""
  mark:{name:'Doom mark',col:'#d0465a',txt:'Curses an area for 6 seconds. Enemies in it take 20% more damage, bosses too, and your auto skill shoots them first.',sp:1,kind:'mark',cost:18,dmg:0,splash:0,radius:90,every:1,range:300,push:0,life:6},
  cage:{name:'Bone cage',col:'#e8dcc0',txt:'Bone bars burst up around a spot. Enemies inside can\u2019t get out for 3 seconds and take damage while they push against the bars. Rares are only slowed, bosses only take the damage.',sp:1,kind:'cage',cost:30,dmg:8,splash:0,radius:80,every:1,range:300,push:0,life:3},
  nova:{name:'Plague nova',col:'#9ccf4a',txt:'A ring of rot rolls out from you. It poisons, it doesn\u2019t hit: 4 seconds a stack, up to 5 stacks, so it pays off when you hold your ground in a crowd.',sp:1,kind:'nova',cost:30,dmg:8,splash:0,radius:90,every:1,range:90,push:0,life:4},
  wail:{name:'Banshee wail',col:'#c9d8ff',txt:'A scream in a wide cone. Everything is shoved back, then normal enemies flee for a moment. Rares and bosses only flinch.',sp:1,kind:'wail',cost:28,dmg:30,splash:0,radius:0,every:1,range:200,push:0,cone:1.5708},
"""
JS = r"""
/* ---------- new skills: Doom mark, Bone cage, Plague nova, Banshee wail ---------- */
// supports that mean nothing on a skill do nothing there and add nothing to its price
const live_=a=>(a||[]).filter(Boolean);
Object.assign(KIND,{
  mark:(x,y,m,sp)=>{if(m<1)return;(S.marks||(S.marks=[])).push({x,y,R:sp.radius,life:sp.life*(sp.echo?1.5:1),max:sp.life*(sp.echo?1.5:1),sp});snd.storm()},
  cage:(x,y,m,sp)=>{const R=sp.radius*(m<1?.7:1),c={x,y,R,life:sp.life,max:sp.life,sp,m,inside:[],t:0};
    if(sp.pull)for(const q of S.mobs)if(q.life>0&&!q.boss&&!(q.air>0)){const dx=x-q.x,dy=y-q.y,d=Math.hypot(dx,dy);if(d<R*1.7&&d>R*.4&&los(x,y,q.x,q.y)){const k=sp.pull*(d-R*.4)/d;q.x+=dx*k*(q.rare?.3:1);q.y+=dy*k*(q.rare?.3:1)}}
    for(const q of S.mobs)if(q.life>0&&Math.hypot(q.x-x,q.y-y)<R)c.inside.push(q);(S.cages||(S.cages=[])).push(c);S.shake=Math.min(8,S.shake+4);snd.spike()},
  nova:(x,y,m,sp)=>{const p=S.p,R=sp.radius;(S.novas||(S.novas=[])).push({x:p.x,y:p.y,R,t:0,sp});
    for(const q of S.mobs)if(q.life>0&&Math.hypot(q.x-p.x,q.y-p.y)<R+q.r*.5&&los(p.x,p.y,q.x,q.y)){const l=q.pois||(q.pois=[]);l.push({dps:sp.dmg*m,t:sp.life,sp});if(l.length>5)l.splice(0,l.length-5);wake(q.pack)}snd.storm()},
  wail:(x,y,m,sp)=>{const p=S.p,a0=Math.atan2(y-p.y,x-p.x),half=sp.cone/2*Math.min(1.6,sp.area),R=sp.range*(.85+.15*sp.area),fear=sp.more>1.3?.5:.8;(S.wails||(S.wails=[])).push({x:p.x,y:p.y,a:a0,half,R,t:0,sp});
    for(const q of S.mobs){if(q.life<=0)continue;const dx=q.x-p.x,dy=q.y-p.y,d=Math.hypot(dx,dy);if(d>R+q.r*.5||Math.abs(wrapA(Math.atan2(dy,dx)-a0))>half||!los(p.x,p.y,q.x,q.y))continue;const a=Math.atan2(dy,dx),s=sp.pull?-1:1;
      hitMob(q,sp.dmg*m,a,0,sp,0,true);if(q.life<=0)continue;q.kx+=Math.cos(a)*320*s;q.ky+=Math.sin(a)*320*s;if(q.rare||q.boss){q.flinch=.3;q.wind=0}else if(!sp.pull){q.fear=fear*m}}
    S.shake=Math.min(8,S.shake+3);snd.nova()}
});
function newSkills(dt){
  if(S.marks){for(const z of S.marks){z.life-=dt;for(const q of S.mobs)if(q.life>0&&Math.hypot(q.x-z.x,(q.y-z.y)*1.1)<z.R+q.r*.4)q.doomT=Math.max(q.doomT||0,1)}S.marks=S.marks.filter(z=>z.life>0)}
  if(S.cages){for(const c of S.cages){c.life-=dt;c.t-=dt;const tick=c.t<=0;if(tick)c.t+=.5;
      for(const q of S.mobs){if(q.life<=0)continue;const dx=q.x-c.x,dy=q.y-c.y,d=Math.hypot(dx,dy)||1;
        if(q.boss){if(tick&&d<c.R)hitMob(q,c.sp.dmg*c.m*.5,0,0,c.sp,0,false);continue}
        if(!c.inside.includes(q))continue;
        if(q.rare){if(d<c.R*1.2){q.slow=Math.max(q.slow||0,.5);q.chillT=Math.max(q.chillT||0,.15)}continue}
        const lim=c.R-Math.min(q.r,16)*.6;if(d>lim){q.x=c.x+dx/d*lim;q.y=c.y+dy/d*lim;q.kx*=.2;q.ky*=.2;q.push_=1}
        if(tick&&q.push_){q.push_=0;hitMob(q,c.sp.dmg*c.m*.5,Math.atan2(-dy,-dx),0,c.sp,0,false)}}}
    S.cages=S.cages.filter(c=>c.life>0)}
  if(S.novas){for(const n of S.novas)n.t+=dt;S.novas=S.novas.filter(n=>n.t<.45)}
  if(S.wails){for(const w of S.wails)w.t+=dt;S.wails=S.wails.filter(w=>w.t<.4)}
  for(const q of S.mobs){if(q.life<=0)continue;if(q.doomT>0)q.doomT-=dt;
    if(q.pois&&q.pois.length){q.pt=(q.pt||0)-dt;let dps=0;for(const s of q.pois){s.t-=dt;dps+=s.dps}q.pois=q.pois.filter(s=>s.t>0);if(q.pt<=0){q.pt+=.5;if(dps>0)hitMob(q,dps*.5,0,0,q.pois[0]?.sp||null,0,false)}}}}
"""

def game(r):
    # the skills themselves (and which supports mean nothing on them)
    r("const SKILL={", "var NOEFF={mark:['fork','chain','volley','burst','heavy','burn','chill','leech','mleech','pull'],cage:['fork','chain','volley','burst'],nova:['fork','chain','volley','pull'],wail:['fork','chain','volley','burst']};\nconst SKILL={")
    r("  raise:{name:'Raise dead',", SKILLS.strip('\n')+"\n  raise:{name:'Raise dead',")
    # a support with no effect on a skill: no effect and no extra price
    r("for(const q of sups){SUP[q.id].f(s,SUP[q.id].v(q.l),q.l);s.costM*=PRICE[q.id]||1}", "for(const q of sups){if(NOEFF[id]?.includes(q.id))continue;SUP[q.id].f(s,SUP[q.id].v(q.l),q.l);s.costM*=PRICE[q.id]||1}")
    # Doom: 20% more damage taken, bosses included
    r("  m.life-=n;m.flash=.09;", "  if(m.doomT>0)n*=1.2;m.life-=n;m.flash=.09;")
    # fear and flinch from Banshee wail
    r("if(k.delay>0||S.dead)sp=0;", "if(m.fear>0&&!S.dead){m.fear-=dt;m.wind=0;ux=-ux;uy=-uy}else if(m.flinch>0){m.flinch-=dt;sp=0}else if(k.delay>0||S.dead)sp=0;")
    # echo timing and meaning per skill (Doom mark: lasts longer instead of a second cast)
    r("KIND[sp.kind](t.x,t.y,1,sp);if(sp.echo)S.echo.push({t:.34,m:sp.echo,x:t.x,y:t.y,sp})}", "KIND[sp.kind](t.x,t.y,1,sp);if(sp.echo&&sp.kind!=='mark')S.echo.push({t:{cage:1,nova:.5,wail:.6}[sp.kind]||.34,m:sp.echo,x:t.x,y:t.y,sp})}")
    # the wail aims like a line
    r("const p=S.p,hw=W/Z/2,hh=H/Z/2,R=sp.kind==='line'?55:sp.radius*.9;", "const p=S.p,hw=W/Z/2,hh=H/Z/2,R=sp.kind==='line'||sp.kind==='wail'?55:sp.radius*.9;")
    r("  if(sp.kind==='line'){for(const m of l){", "  if(sp.kind==='line'||sp.kind==='wail'){for(const m of l){")
    # the new specials drop, sell and come with new skill slots like the old ones
    r("...['spear','arc','spikes','storm','raise'].flatMap(k=>[k,k])", "...['spear','arc','spikes','storm','raise','mark','cage','nova','wail'].flatMap(k=>[k,k])")
    r("all=['spikes','storm','raise'],n=all.filter(k=>!own.has(k)),id=(n.length?n:all)[rnd(n.length||3)|0]", "all=['spikes','storm','raise','mark','cage','nova','wail'],n=all.filter(k=>!own.has(k)),id=(n.length?n:all)[rnd(n.length||all.length)|0]")
    r("function step(dt){\n", "function step(dt){if(!S.haven)newSkills(dt);\n")
    # how they look
    r("  for(const s of S.slams)flat(2,", r"""  if(S.marks)for(const z of S.marks){const X=wx(z.x),Y=wy(z.y),R=z.R/U,f=Math.min(1,z.life*3,(z.max-z.life)*5);flat(5,X,Y,-GT*.7,R*1.05,R*1.05,0,[1.3,.12,.22],.75*f,.024);flat(4,X,Y,GT*.3,R,R,.5,[.55,.02,.08],.35*f,.022);lamp(X,Y,R*1.4,2.4,[1,.15,.2],.8*f)}
  if(S.cages)for(const c of S.cages){const X=wx(c.x),Y=wy(c.y),R=c.R/U,e=el(c.sp),u=1-c.life/c.max,h=u<.08?u/.08:c.life<.25?c.life/.25:1,n=Math.max(14,Math.round(c.R/5.5));flat(5,X,Y,0,R,R,0,[1.1,1.02,.85],.85*h,.024);flat(4,X,Y,0,R,R,.5,[.25,.22,.18],.35*h,.022);for(let i=0;i<n;i++){const a=i/n*TAU;put3('spike',X+Math.cos(a)*R,Y+Math.sin(a)*R,a*3+c.x,(1.05+hash(i,c.x)*.4)*Math.max(.02,h),{g:[e.c[0],e.c[1],e.c[2],.18],t:[1,.95,.85]})}lamp(X,Y,R*1.2,2.2,[1,.9,.7],.5*h)}
  if(S.novas)for(const n of S.novas){const u=n.t/.45,R=n.R/U*(.25+.85*u),c=n.sp.el==='ash'?[1.3,.5,.1]:n.sp.el==='ice'?[.6,1,1.3]:[.55,1.25,.2];flat(5,wx(n.x),wy(n.y),0,R,R,0,c,.9*(1-u),.025);for(let i=0;i<10;i++){const a=i/10*TAU+u;puff(wx(n.x)+Math.cos(a)*R,wy(n.y)+Math.sin(a)*R,.25,.5,c,.5*(1-u))}}
  if(S.wails)for(const w of S.wails){const u=w.t/.4,R=w.R/U*(.3+.8*u);for(let i=0;i<14;i++){const a=-(w.a+(i/13-.5)*2*w.half);puff(wx(w.x)+Math.cos(a)*R,wy(w.y)+Math.sin(a)*R,.5,.55,[.75,.85,1.25],.55*(1-u))}}
  for(const q of S.mobs){if(q.life<=0)continue;if(q.doomT>0)flat(5,wx(q.x),wy(q.y),GT*2,.55,.55,0,[1.4,.15,.25],.8,.026);if(q.pois&&q.pois.length&&(S.tick+q.id)%5===0)puff(wx(q.x),wy(q.y),.4+q.pois.length*.08,.45,[.5,1.1,.2],.35)}
  for(const s of S.slams)flat(2,""")
    r("window.exile={", JS + "\nwindow.exile={NOEFF,KIND,newSkills,compile,SKILL_:SKILL,")

# Batch 2: Soul siphon (auto), Tombstone, Bone colossus (stand-in model: a big bone servant until its own model is made).
SKILLS2 = r"""
  siphon:{name:'Soul siphon',col:'#d9475a',txt:'A red thread to an enemy that drains it and heals you a little. Never misses. Builds up the longer it stays on one target.',dmg:7,splash:0,radius:0,every:.25,range:260,push:0,thread:1},
  totem:{name:'Tombstone',col:'#b9c4c8',txt:'Plants a tombstone that fires your auto skill, with its supports, at 45% damage for 8 seconds. One at a time; cast again to move it.',sp:1,kind:'totem',cost:30,dmg:0,splash:0,radius:0,every:1,range:220,push:0,life:8},
  colossus:{name:'Bone colossus',col:'#e6d7b0',txt:'Summons one huge bone golem with three times your life. It pulls normal and magic enemies onto itself and slams the ground. It stays until it dies, also through zones and the hideout. Cast again to heal it.',sp:1,kind:'colossus',cost:60,dmg:45,splash:45,radius:60,every:1,range:120,push:120,life:1},
"""
NOEFF2 = "siphon:['echo','wide','pull','volley','fork','chain'],totem:[],colossus:['fork','chain','volley','echo','pull'],"
JS2 = r"""
/* ---------- Soul siphon, Tombstone, Bone colossus ---------- */
const lvOf=(sp,k)=>sp.sl&&sp.sl[k];
function siphonHit(t,sp,m){const p=S.p;if(S.sT!==t){S.sT=t;S.sR=0}S.sR=Math.min(.6,S.sR+.1*sp.every);const hits=[[t,1+S.sR]],no=[t];
  const nearT=(x,y,r)=>{let b=null,bd=r;for(const q of S.mobs)if(q.life>0&&q.pack.awake&&!no.includes(q)){const d=Math.hypot(q.x-x,q.y-y);if(d<bd&&los(x,y,q.x,q.y)){bd=d;b=q}}return b};
  if(lvOf(sp,'chain')){let x=t.x,y=t.y;for(let i=0;i<SUP.chain.v(lvOf(sp,'chain'));i++){const q=nearT(x,y,180);if(!q)break;no.push(q);hits.push([q,.6]);x=q.x;y=q.y}}
  if(lvOf(sp,'fork')){const q=nearT(p.x,p.y,sp.range);if(q){no.push(q);hits.push([q,.45])}}
  if(lvOf(sp,'volley'))for(let i=0;i<2;i++){const q=nearT(p.x,p.y,sp.range);if(!q)break;no.push(q);hits.push([q,.5])}
  for(let i=1;i<sp.count;i++){const q=nearT(p.x,p.y,sp.range);if(!q)break;no.push(q);hits.push([q,1])}
  let dealt=0;for(const[q,k]of hits){const n=sp.dmg*m*k;hitMob(q,n,Math.atan2(q.y-p.y,q.x-p.x),0,sp,0,false);dealt+=n;(S.threads||(S.threads=[])).push({q,t:.12,main:q===t})}
  const cap=Math.max(6,sp.leech?9:0)*sp.every;p.life=Math.min(P.life,p.life+Math.min(cap,dealt*.2))}
// the tombstone fires your auto skill: same skill and supports, 45% damage, no Nine-Wick
function totemTick(dt){const z=S.totem;if(!z)return;z.life-=dt;z.cd-=dt;if(z.life<=0){bits(10,z.x,z.y,'#b9c4c8',140);S.totem=null;return}if(z.cd>0)return;
  const m0=gemBy(V.main);if(!m0)return;const wick=P.U.wick;P.U.wick=0;const sp=compile(m0.id,m0.l,V.sock.main.map(gemBy));P.U.wick=wick;z.cd=sp.every;
  let t=null,bd=sp.range;for(const q of S.mobs){if(q.life<=0||!q.pack.awake)continue;const d=Math.hypot(q.x-z.x,q.y-z.y);if(d<bd&&los(z.x,z.y,q.x,q.y)){bd=d;t=q}}if(!t)return;
  const p=S.p,keep={x:p.x,y:p.y,face:p.face,recoil:p.recoil,aimX:p.aimX,aimY:p.aimY,aimT:p.aimT,act:p.act,actN:p.actN},bs=BS.main;BS.main=sp;p.x=z.x;p.y=z.y-10;
  try{if(sp.thread)siphonHit(t,sp,.45);else castMain(t,.45)}finally{BS.main=bs;Object.assign(p,keep)}}
// the colossus: one at a time, permanent until killed, follows you through zones and the hideout
let COLO=null;
function colSpawn(x,y,sp){const s=sp||COLO.sp;servant(x,y,s,1,A.bone,2.3);const a=S.pals[S.pals.length-1];Object.assign(a,{colossus:1,perm:1,taunt:1,tauntR:150,r:26,hp:COLO.hp,max:COLO.max,life:1e9});return a}
function colTick(){const a=S.pals.find(q=>q.colossus);if(a){if(a.hp<=0||a.life<=0){COLO=null;return}COLO.hp=a.hp;return}
  if(COLO&&COLO.hp>0){const p=S.p,q=reachFrom(p.x,p.y,p.x-40,p.y+30);colSpawn(q.x,q.y)}}
Object.assign(KIND,{
  totem:(x,y,m,sp)=>{const p=S.p,a=Math.atan2(y-p.y,x-p.x),q=reachFrom(p.x,p.y,p.x+Math.cos(a)*60,p.y+Math.sin(a)*60);if(S.totem)bits(8,S.totem.x,S.totem.y,'#b9c4c8',120);S.totem={x:q.x,y:q.y,life:sp.life,max:sp.life,cd:.3};S.shake=Math.min(6,S.shake+2);snd.spike()},
  colossus:(x,y,m,sp)=>{const p=S.p,mx=Math.round(P.life*3);const a=S.pals.find(q=>q.colossus);if(a){a.hp=a.max=mx;COLO={hp:mx,max:mx,sp};burst('raise',a.x,a.y,sp,60);snd.raise();return}
    COLO={hp:mx,max:mx,sp};const q=reachFrom(p.x,p.y,x,y);colSpawn(q.x,q.y,sp);S.shake=Math.min(9,S.shake+5);snd.raise()}
});
"""

def game2(r):
    r("  raise:{name:'Raise dead',", SKILLS2.strip('\n')+"\n  raise:{name:'Raise dead',")
    r("var NOEFF={", "var NOEFF={"+NOEFF2)
    # compile remembers which supports a skill has (Soul siphon uses them its own way)
    r("for(const q of sups){if(NOEFF[id]?.includes(q.id))continue;", "s.sl={};for(const q of sups)s.sl[q.id]=q.l;for(const q of sups){if(NOEFF[id]?.includes(q.id))continue;")
    # Tombstone's price goes up with your auto skill's supports
    r("if(s.sp)s.cost=Math.max(3,Math.round(SKILL[id].cost*s.every*s.costM*", "if(id==='totem'&&V&&V.sock)for(const u of V.sock.main){const q=gemBy(u);if(q&&!NOEFF.totem.includes(q.id))s.costM*=PRICE[q.id]||1}if(s.sp)s.cost=Math.max(3,Math.round(SKILL[id].cost*s.every*s.costM*")
    # the siphon thread instead of a projectile
    r("const sp=BS.main,d=Math.hypot(t.x-p.x,t.y-p.y);p.recoil=1;", "const sp=BS.main,d=Math.hypot(t.x-p.x,t.y-p.y);p.recoil=1;if(sp.thread){siphonHit(t,sp,m);return}")
    # the colossus: permanent, slow heavy slam, takes half damage while slamming; never pushed out by other servants
    r("if(!P.U.crown)a.life-=dt;", "if(!P.U.crown&&!a.perm)a.life-=dt;if(a.slamT>0)a.slamT-=dt;")
    r("a.cd=.62;a.hit=1;", "a.cd=a.colossus?1.6:.62;a.hit=1;if(a.colossus){a.slamT=.5;S.shake=Math.min(8,S.shake+3)}")
    r("function servant(x,y,sp,m,look,s){if(S.pals.length>(P.U.crown?39:15))S.pals.shift();", "function servant(x,y,sp,m,look,s){if(S.pals.length>(P.U.crown?39:15)){const i=S.pals.findIndex(q=>!q.colossus);if(i>=0)S.pals.splice(i,1)}")
    r("function hitPal(a,n){", "function hitPal(a,n){if(a.slamT>0)n*=.5;")
    r("let b=null,bd=260;for(const a of S.pals){if(!a.taunt||a.life<=0)continue;const d=Math.hypot(a.x-m.x,a.y-m.y);if(d<bd", "let b=null,bd=1e9;for(const a of S.pals){if(!a.taunt||a.life<=0)continue;const d=Math.hypot(a.x-m.x,a.y-m.y);if(d<(a.tauntR||260)&&d<bd")
    # taunt works on archers and leapers too, and the colossus's body stops shots (not the Abbot's)
    r("const tn=m.pack.awake&&!m.type.startsWith('archer')&&m.type!=='leaper'?taunter(m):null,", "const tn=m.pack.awake?taunter(m):null,_t=(m.tgt=tn),")
    r("if(m.wind>K.lock){const[x,y]=lead(Math.min(.8,d/K.arrow+K.lock)*.9);", "if(m.wind>K.lock){const[x,y]=m.tgt?[m.tgt.x,m.tgt.y]:lead(Math.min(.8,d/K.arrow+K.lock)*.9);")
    r("m.aim=Math.atan2(S.p.y-m.y,S.p.x-m.x);return 0}", "{const tg=m.tgt||S.p;m.aim=Math.atan2(tg.y-m.y,tg.x-m.x)}return 0}")
    r("let[x,y]=lead((K.windup+K.air)*.75);", "let[x,y]=m.tgt?[m.tgt.x,m.tgt.y]:lead((K.windup+K.air)*.75);")
    r("if(d<32){m.wind=0;if(m.cd<K.every-1.2){hurt(m.dmg*.6,'a leaper');", "if(d<32){m.wind=0;if(m.cd<K.every-1.2){if(m.tgt)hitPal(m.tgt,m.dmg*.6);else hurt(m.dmg*.6,'a leaper');")
    r("if(Math.hypot(S.p.x-m.x,S.p.y-m.y)<K.R)hurt(m.dmg,'a leaper')}}", "if(m.tgt&&Math.hypot(m.tgt.x-m.x,m.tgt.y-m.y)<K.R+20)hitPal(m.tgt,m.dmg);else if(Math.hypot(S.p.x-m.x,S.p.y-m.y)<K.R)hurt(m.dmg,'a leaper')}}")
    r("for(const b of S.spit){b.x+=b.vx*dt;b.y+=b.vy*dt;b.t-=dt;if(sight(b.x,b.y+FOOT))b.t=0;", "for(const b of S.spit){b.x+=b.vx*dt;b.y+=b.vy*dt;b.t-=dt;if(sight(b.x,b.y+FOOT))b.t=0;if(b.t>0&&!/Abbot/.test(b.who||''))for(const a of S.pals)if(a.colossus&&Math.hypot(b.x-a.x,b.y-a.y)<a.r+6){hitPal(a,b.dmg);b.t=0;break}")
    # every step: tombstone, colossus upkeep
    r("function step(dt){if(!S.haven)newSkills(dt);\n", "function step(dt){if(!S.haven){newSkills(dt);totemTick(dt)}colTick();if(S.threads){for(const q of S.threads)q.t-=dt;S.threads=S.threads.filter(q=>q.t>0)}\n")
    # drops and slots
    r("...['spear','arc','spikes','storm','raise','mark','cage','nova','wail'].flatMap(k=>[k,k])", "...['spear','arc','siphon','spikes','storm','raise','mark','cage','nova','wail','totem','colossus'].flatMap(k=>[k,k])")
    r("all=['spikes','storm','raise','mark','cage','nova','wail'],", "all=['spikes','storm','raise','mark','cage','nova','wail','totem','colossus'],")
    # how they look: the red thread, the tombstone, the colossus's life
    r("  for(const s of S.slams)flat(2,", r"""  if(S.threads)for(const q of S.threads){if(!q.q||q.q.life<=0&&q.t<.05)continue;const p=S.p,ax=wx(p.x),ay=wy(p.y),bx=wx(q.q.x),by=wy(q.q.y),n=9;for(let i=0;i<=n;i++){const u=i/n,w=Math.sin(u*Math.PI)*.18*Math.sin(GT*18+i);puff(ax+(bx-ax)*u+w,ay+(by-ay)*u+w,.55+Math.sin(u*Math.PI)*.25,q.main?.32:.24,[1.4,.12,.18],q.main?.75:.45)}lamp(bx,by,1.2,2.2,[1,.1,.15],.8)}
  if(S.totem){const z=S.totem,X=wx(z.x),Y=wy(z.y),f=Math.min(1,z.life*2,(z.max-z.life)*6);if(ART.m.grave_b)put3('grave_b',X,Y,0,1.1*Math.max(.05,f),{g:[.5,.9,1,.18*f]});flat(5,X,Y,GT,.6,.6,0,[.6,.95,1.2],.6*f,.024);lamp(X,Y,1.6,2.6,[.5,.9,1],.7*f)}
  for(const s of S.slams)flat(2,""")
    r("window.exile={", JS2 + "\nwindow.exile={siphonHit,totemTick,colTick,get COLO(){return COLO},set COLO(v){COLO=v},")
