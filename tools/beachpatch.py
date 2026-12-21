import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
# the beach zone: game rules (fine collision, zone choice) and the engine hooks
def engine(e):
    def rep(a,b,n=1):
        nonlocal e
        assert e.count(a)==n,(e.count(a),a[:80]);e=e.replace(a,b)
    rep("uniform int uNL;uniform float uTime;","uniform int uNL;uniform float uTime,uOpen;")
    # everything drawn in the world (models, effects, aim lines, telegraphs, loot) sits on the real ground height, not on flat zero
    # blood: dark red on land; in water it thins out into a faint red cloud instead of a black hole floating on the surface
    rep("flat(b?0:1,d.x/U,wy(d.y-8),hash(d.x,d.y)*6,s,s,0,b?[.045,.004,.005]:[.007,.005,.005],hash(d.y,d.x),.008+hash(d.x)*.004)}","{const wt=BCH&&S.z.fine?S.z.fine.t[Math.floor((d.y)/S.z.fine.FC)*S.z.fine.FN+Math.floor(d.x/S.z.fine.FC)]:3,wa=wt<=1;flat(b?0:1,d.x/U,wy(d.y-8),hash(d.x,d.y)*6,s*(wa?1.4:1),s*(wa?1.4:1),wa?.25:0,b?(wa?BLD(.55,.07,.05):BLD(.42,.03,.026)):[.007,.005,.005],hash(d.y,d.x),.008+hash(d.x)*.004)}}")
    rep("if(k==0){float n=texture(uN,q*.31+c.a*7.).r;a=smoothstep(.0,.12,n*1.15-r*.78)*.82;","if(k==0){float n=texture(uN,q*.31+c.a*7.).r;a=smoothstep(.0,.12,n*1.15-r*.78)*.82;if(u>0.)a*=u;")
    rep("flat=(k,X,Y,a,hx,hy,u,c,al=1,z=.02)=>FL.push(X,Y,a,z,","flat=(k,X,Y,a,hx,hy,u,c,al=1,z=.02)=>FL.push(X,Y,a,z+(BCH?GH(X,Y)+.13:0),")
    rep("puff=(X,Y,Z_,s,c,a,kind=0,rot=0,st=1,sd=0)=>PF.push(X,Y,Z_,","puff=(X,Y,Z_,s,c,a,kind=0,rot=0,st=1,sd=0)=>PF.push(X,Y,Z_+GH(X,Y),")
    rep("line=(A_,B_,w,c,a,k=0)=>LN.push(A_[0],A_[1],A_[2],w,B_[0],B_[1],B_[2],","line=(A_,B_,w,c,a,k=0)=>LN.push(A_[0],A_[1],A_[2]+GH(A_[0],A_[1]),w,B_[0],B_[1],B_[2]+GH(B_[0],B_[1]),")
    rep("l.push(X,Y,yaw,s,A_[0],A_[1],A_[2],o.z||0,","l.push(X,Y,yaw,s,A_[0],A_[1],A_[2],(o.z||0)+GH(X,Y),")
    rep("for(const n of['archer','ghoul'])if(M3[n]){","for(const n of['archer','ghoul','archer_drowned','ghoul_drowned','archer_frost','ghoul_frost','archer_ash','ghoul_ash','leaper','ghoul_champion','lurker'])if(M3[n]){")
    rep("kk=K3[k];if(!kk)return;","kk=K3[k];if(!kk)return;const mk=m.lurk&&K3.lurker?'lurker':m.type==='leaper'&&K3.leaper?'leaper':k==='ghoul'&&m.rare&&!m.boss&&K3.ghoul_champion?'ghoul_champion':k,sk=!m.boss&&S.z.skin&&K3[mk+'_'+S.z.skin]?mk+'_'+S.z.skin:mk;")
    i=e.index('function drawMob');j=e.index('\nfunction',i+10);e=e[:i]+e[i:j].replace("fr(k,","fr(mk,")+e[j:]
    rep("  put3(k,X,Y,v.yaw,","  put3(sk,X,Y,v.yaw,")
    rep("return sh*mix(.10,1.,hole);}","return sh*mix(.10,1.,max(hole,uOpen));}")
    rep("uniform int uNL;uniform float uTime,uOpen;","uniform int uNL;uniform float uTime,uOpen;uniform vec4 uFog;")
    rep(" return c;}`;"," if(uFog.a>0.){float d=length(uEye-P),mist=texture(uN,P.xy*.05+uTime*.006).r;float f=uFog.a*clamp(.25+.75*smoothstep(9.,30.,d),0.,1.)*(1.-.55*smoothstep(0.,3.5,P.z))*(.7+.6*mist);c=mix(c,uFog.rgb*uFog.rgb*.6,clamp(f,0.,.92));}\n return c;}`;")
    rep("s('uMoonC',l=>gl.uniform3f(l,.44,.60,.98));s('uAmb',l=>gl.uniform3f(l,.105,.120,.175));","s('uMoonC',l=>gl.uniform3fv(l,SKY.c||[.44,.60,.98]));s('uAmb',l=>gl.uniform3fv(l,SKY.a||[.105,.120,.175]));s('uOpen',l=>gl.uniform1f(l,SKY.open));s('uFog',l=>gl.uniform4fv(l,SKY.fog||[0,0,0,0]));")
    rep("function buildPlace(){const z=S.z,o=z.open;","function buildPlace(){setSky(S.z);if(S.z.fine){L3={z:S.z,walls:[],props:[],lights:[],cut:new Map()};buildBeach(S.z);beachProps(S.z);vis=new Map();corpses=new Map();return}BCH=null;const z=S.z,o=z.open;")
    rep("models(depthP,{low:1,skip:n=>/^(rubble|bones|coin|candles)/.test(n)});","models(depthP,{low:1,skip:n=>/^(rubble|bones|coin|candles)/.test(n)});if(BCH)beachDepth();")
    rep("use3(floorP);gl.uniform3f(floorP.u.uC,cam.t[0],cam.t[1],45);gl.bindVertexArray(quad.one);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);","if(BCH)beachGround();else{use3(floorP);gl.uniform3f(floorP.u.uC,cam.t[0],cam.t[1],45);gl.bindVertexArray(quad.one);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}")
    rep("gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);quads(flatP,FL);","if(BCH){gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);beachWater()}gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);quads(flatP,FL);")
    rep("void main(){int m=int(vM);vec3 w=abs(vN);","uniform vec4 uHS;\nvoid main(){int m=int(vM);if(uHS.z>0.&&((m==18||m==30)&&vW.z>.6||vW.z>1.35&&(m==19||m==4||m==20||m==29))){vec2 d=(gl_FragCoord.xy-uHS.xy)/uHS.z;float r=length(d*vec2(1.,.85));float px=r*uHS.z,bd=uHS.w;if(px<uHS.z){ivec2 f=ivec2(gl_FragCoord.xy)&3;float bay=(float[16](0.,8.,2.,10.,12.,4.,14.,6.,3.,11.,1.,9.,15.,7.,13.,5.)[f.y*4+f.x]+.5)/16.;if(bay<smoothstep(uHS.z,uHS.z-bd,px))discard;}}vec3 w=abs(vN);")
    # far away things use their simple model: near ones first in the list, the rest after
    rep("const far=(coarse?10.5:13.5)/Math.min(1,cam.zoom),cx=cam.t[0]+cam.f[0]*1.2,cy=cam.t[1]+cam.f[1]*1.2,nr=(X,Y,e=0)=>Math.abs(X-cx)<far+e&&Math.abs(Y-cy)<far+e;","const far=(coarse?10.5:13.5)/Math.min(1,cam.zoom),cx=cam.t[0]+cam.f[0]*1.2,cy=cam.t[1]+cam.f[1]*1.2,VB=viewBox(),nr=VB?(X,Y,e=0)=>X>VB[0]-e&&X<VB[2]+e&&Y>VB[1]-e&&Y<VB[3]+e:(X,Y,e=0)=>Math.abs(X-cx)<far+e&&Math.abs(Y-cy)<far+e;")
    rep("let off=0;for(const n in K3){const k=K3[n];k.off=off;k.cnt=k.list.length/IS;off+=k.cnt}","let off=0;for(const n in K3){const k=K3[n];k.off=off;k.cnt=k.list.length/IS;off+=k.cnt;k.near=k.cnt;if(k.lo&&k.cnt>1){const L=k.list,a=[],b=[],R=(coarse?7:11)/Math.min(1,cam.zoom);for(let i=0;i<k.cnt;i++){const s=L.slice(i*IS,i*IS+IS);(Math.hypot(s[0]-cam.t[0],s[1]-cam.t[1])<R?a:b).push(...s)}k.near=a.length/IS;k.list=a.concat(b)}}")
    rep("const M=o.low&&k.lo?k.lo:k.hi;gl.bindVertexArray(M.vao);gl.bindBuffer(gl.ARRAY_BUFFER,inst);for(let i=0;i<5;i++)gl.vertexAttribPointer(8+i,4,gl.FLOAT,false,80,k.off*80+i*16);if(k.skin){gl.activeTexture(gl.TEXTURE0+TU.F);gl.bindTexture(gl.TEXTURE_2D,k.tex)}gl.uniform4f(P.u.uS,M.scale,M.wave,k.nb,k.skin);if(P.u.uWall)gl.uniform1f(P.u.uWall,wall?1:0);gl.drawElementsInstanced(gl.TRIANGLES,M.n,gl.UNSIGNED_SHORT,0,k.cnt)}}",
     "const parts=o.low||!k.lo?[[o.low&&k.lo?k.lo:k.hi,0,k.cnt]]:[[k.hi,0,k.near],[k.lo,k.near,k.cnt-k.near]];if(k.skin){gl.activeTexture(gl.TEXTURE0+TU.F);gl.bindTexture(gl.TEXTURE_2D,k.tex)}if(P.u.uWall)gl.uniform1f(P.u.uWall,wall?1:0);for(const[M,a,c]of parts){if(c<=0)continue;gl.bindVertexArray(M.vao);gl.bindBuffer(gl.ARRAY_BUFFER,inst);for(let i=0;i<5;i++)gl.vertexAttribPointer(8+i,4,gl.FLOAT,false,80,(k.off+a)*80+i*16);gl.uniform4f(P.u.uS,M.scale,M.wave,k.nb,k.skin);gl.drawElementsInstanced(gl.TRIANGLES,M.n,gl.UNSIGNED_SHORT,0,c)}}}")
    rep("scene(dt);pickLights();","scene(dt);if(BCH){beachFx();airFx()}pickLights();")
    rep("s('uOpen',l=>gl.uniform1f(l,SKY.open));","s('uOpen',l=>gl.uniform1f(l,SKY.open));s('uHS',l=>{if(!BCH||!S?.p)return gl.uniform4f(l,0,0,0,1);const X=wx(S.p.x),Y=wy(S.p.y),q=project(X,Y,1),q0=project(X,Y,0),q1=project(X,Y,2.6),k=glc.width/W;gl.uniform4f(l,q[0]*k,glc.height-q[1]*k,(Math.max(40,Math.hypot(q1[0]-q0[0],q1[1]-q0[1])*1.25)+10)*k,20*k)});")
    rep("c+=(uMoonC*.22+vec3(.015))*pow(1.-max(dot(N,E),0.),3.)","c+=(min(uMoonC,vec3(.5))*.22+vec3(.015))*pow(1.-max(dot(N,E),0.),3.)*(m==18||m==30?.2:1.)")
    assert e.count('[18]')==6;e=e.replace('[18]','[${COL.length}]')
    e=e+open(ROOT+'src/beach3d.js').read()+open(ROOT+'src/beachprops.js').read()
    return e
def game(r):
    r("const solid=(x,y)=>{const i=at(Math.floor(x/C),Math.floor(y/C));return i<0||!S.z.open[i]};",
      "const solid=(x,y)=>{const f=S.z.fine;if(f){const i=Math.floor(x/f.FC),j=Math.floor(y/f.FC);if(i<0||j<0||i>=f.FN||j>=f.FN)return true;const k=j*f.FN+i,t=f.t[k];return f.blk[k]===1||t===0||t===5||t===7}const i=at(Math.floor(x/C),Math.floor(y/C));return i<0||!S.z.open[i]};\n"+open(ROOT+'src/land.js').read())
    r("z=boss?makeArena():makeZone(q.n,q.side);","z=boss?makeArena():BIOMES[run.place==='beach'?'isle':run.place]?makeLand(q.n,q.side,BIOMES[run.place==='beach'?'isle':run.place]):makeZone(q.n,q.side);if(z.fine){z.day=run.day;z.skin=SKINS[z.biome];z.rain=rnd()<(BIOMES[z.biome]?.rain||0)}")
    r("function move(e,dx,dy,r){","function move(e,dx,dy,r){if(S.z.fine&&wetAt(e.x,e.y)){dx*=.68;dy*=.68}")
    r("  if(!blocked(e.x+dx,e.y,r))e.x+=dx;if(!blocked(e.x,e.y+dy,r))e.y+=dy}","  const x0=e.x,y0=e.y;if(!blocked(e.x+dx,e.y,r))e.x+=dx;if(!blocked(e.x,e.y+dy,r))e.y+=dy;\n  // outdoors: walk around trees and posts instead of pushing into them\n  if(S.z.fine){const m=Math.hypot(dx,dy);if(m>.01&&Math.hypot(e.x-x0,e.y-y0)<m*.35){const sd=(e.id||1)%2?1:-1;for(const a of[.7,-.7,1.3,-1.3,1.9,-1.9]){const c=Math.cos(a*sd),s=Math.sin(a*sd),nx=dx*c-dy*s,ny=dx*s+dy*c;if(!blocked(x0+nx,y0+ny,r)){e.x=x0+nx;e.y=y0+ny;break}}}}}")
    r('<div class="seg">${SIZES.map(','<div class="seg" style="flex-wrap:wrap">${places().map(q=>`<button data-do="place" data-k="${q.k}" aria-pressed="${(c.place||\'crypt\')===q.k}">${q.name}<small>${q.txt}</small></button>`).join(\'\')}</div>     <div class="seg">${SIZES.map(')
    r("size:d=>{V.map.size=+d.i},","size:d=>{V.map.size=+d.i},place:d=>{V.map.place=d.k},")
    r("const SIZES=[","const places=()=>[{k:'crypt',name:'Crypt',txt:'Always night'},...Object.keys(BIOMES).filter(k=>k!=='haven').map(k=>({k,name:BIOMES[k].name,txt:BIOMES[k].txt}))];const SIZES=[")
    r("z=boss?makeArena():BIOMES[","z=run.place==='haven'?makeHaven():boss?makeArena():BIOMES[")
    r("if(boss||field(mid(r.cx),mid(r.cy))","if(boss||z.haven||field(mid(r.cx),mid(r.cy))")
    r("function goHome(){const t=bank();store();tab='gems';hideout(t||'Nothing new to bank');snd.gem()}","function goHome(){if(S.haven){TALK.hidden=true;hideout();return}const t=bank();store();tab='gems';toHaven(t||'Nothing new to bank');snd.gem()}")
    r("function back(){audio();","function back(){TALK.hidden=true;if(S.haven&&RUN_S)S=RUN_S;audio();")
    r('<footer><button id="enter"></button>','<footer><div class="fbtn"><button id="walk">Walk around the hideout</button><button id="enter"></button></div>')
    r('</head>','<style>footer .fbtn{display:flex;gap:10px;align-items:stretch;width:100%;max-width:608px;margin:0 auto}footer .fbtn #enter{flex:1 1 auto;width:auto!important;max-width:none;margin:0}footer .fbtn #walk{flex:0 1 34%;min-height:56px;margin:0;padding:6px 12px;background:#26201f;color:var(--bone);border:1px solid #4a3d3a;font-size:15px;line-height:1.2;box-shadow:none}footer .fbtn #walk:hover{background:#322a28}footer .fbtn #walk[hidden]{display:none}</style></head>')
    r("$('enter').onclick=()=>{audio();","$('walk').onclick=()=>toHaven();$('enter').onclick=()=>{TALK.hidden=true;audio();")
    r("$('carry').textContent=`${R.zone","if(R)$('carry').textContent=`${R.zone")
    r("if(mode==='start'){if(V.n.runs||V.run)hideout();else openRun()}","if(mode==='start')toHaven()")
    r("window.exile={T,","window.exile={toHaven,blocked,get mode(){return mode},T,")
    r("if(s<0)return f;const q=[s];f[s]=0;","if(s<0)return f;const q=[s];f[s]=0;if(!o[s]&&S.z.fine){const cx=s%N,cy=(s/N)|0;for(let R=1;R<9&&q.length===1;R++)for(let b=-R;b<=R;b++)for(let a=-R;a<=R;a++){const k=at(cx+a,cy+b);if(k>=0&&o[k]&&f[k]===9999){f[k]=R;q.push(k)}}}")
    r("if(solid(ax+dx*i/n,ay+dy*i/n+FOOT))return false","if(sight(ax+dx*i/n,ay+dy*i/n+FOOT))return false")
    r("b.t-=dt;if(solid(b.x,b.y+FOOT))b.t=0;","b.t-=dt;if(sight(b.x,b.y+FOOT))b.t=0;")
    r("b.left<=0||solid(b.x,b.y+FOOT)","b.left<=0||sight(b.x,b.y+FOOT)")
    r("blocked=(x,y,r)=>solid(x-r,y+FOOT-6)||","blocked=(x,y,r)=>solid(x,y+FOOT)||(S.z.fine&&r>7&&(solid(x,y+FOOT-6)||solid(x,y+FOOT+6)||solid(x-r,y+FOOT)||solid(x+r,y+FOOT)))||solid(x-r,y+FOOT-6)||")
    r("dmg:m.dmg,arrow:1,","dmg:m.dmg,arrow:m.lurk?0:1,")
    # outdoors you can stand in a tight spot the coarse path grid can't reach; mobs that run out of path walk straight at you instead of circling
    r("  if(!t)return[0,0];const dx=mid(t[0])-x","  if(!t){if(f===S.flow&&S.z.fine){const dx=S.p.x-x,dy=S.p.y-y,d=Math.hypot(dx,dy)||1;if(d<C*9)return[dx/d,dy/d]}return[0,0]}const dx=mid(t[0])-x")
    r("if(S.flow[at(Math.floor(m.x/C),Math.floor((m.y+FOOT)/C))]>22)sp=0}","if(S.flow[at(Math.floor(m.x/C),Math.floor((m.y+FOOT)/C))]>22&&!(S.z.fine&&d<C*9))sp=0}")
    r("function wish(){if(bot)return bot;const[x,y]=wish0();return turnIn(x,y)}","function wish(){if(bot)return bot;const[x,y]=wish0();return steer(turnIn(x,y))}")
    r("if(m.type==='ghoul'&&!m.rare&&m.side&&m.see&&d>62&&d<320){const w=m.side*.85;","if(m.type==='ghoul'&&!m.rare&&m.side&&m.see&&d>62&&d<320){const w=m.side*.6*Math.min(1,(d-62)/160);")
    r("m.rest=G.recover;m.kx+=dx/d*130;m.ky+=dy/d*130;","m.rest=G.recover;{const lu=130*Math.max(0,Math.min(1,(d-20)/40));m.kx+=dx/d*lu;m.ky+=dy/d*lu}")
    r("\n    pickup(dt);","\n    if(S.haven)havenTick();if(S.z.fine&&S.tick%12===0)unstick();bodyRoom();pickup(dt);")
    r("fresh(V.run);live=true;","fresh(V.run);if(S.z.fine){pruneMobs();lurkers()}live=true;")
    r("function openRun(){const c=V.map;V.run={tier:c.tier,","function openRun(){const c=V.map;V.run={place:c.place||'crypt',day:rnd()<.5,tier:c.tier,")
