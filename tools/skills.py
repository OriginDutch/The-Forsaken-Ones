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
