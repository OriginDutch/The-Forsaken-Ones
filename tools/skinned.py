# Weighted, textured models (normal build and experiment build).
#
# A model json with "smooth":1 is drawn by this path instead of the classic one-joint-per-point, palette path:
#   v      points: position (short3), uv (ushort2), normal (byte3), ao (ubyte), 4 joints (ubyte4), 4 weights (ubyte4)
#          and, with "tangents":1, a tangent (byte4, w = bitangent sign): 28 bytes a point, else 24
#   i      indices (uint16, or uint32 when "i32")
#   rest   inverse bind matrices, 3 rows per joint;  bones: joint names (for a hero body: the hero's joints, same order)
#   tex    {alb: sRGB albedo, alpha 1 = not metal;  nrm: tangent-space normal map, alpha = gloss} as image data URIs
#   anim/clips (optional): its own clips in the hero's animation-row layout (tools/blender/glb2skinned.py writes them)
#
# Hero bodies: a smooth model on the hero's skeleton can stand in for the classic hero (hero_core + robe pieces).
# It is opt-in: ?hero=<model name> in the address, or localStorage "fo.hero", or heroBody('<name>') at run time;
# heroBody(null) goes back to the classic hero, which always stays available. With its own clips, they replace the
# classic ones in the hero's pose code, which is otherwise unchanged (gameplay state, timing, blending, cast/throw
# overlay, aim twist). Weapon and lantern (classic pieces on Wrist.R / Wrist.L) are still drawn; armour pieces are not,
# because they are made for the classic body.
JS = r"""
/* ---------- weighted, textured models ---------- */
const SKIN2=`layout(location=0)in vec3 p;layout(location=1)in uvec4 bi;layout(location=2)in vec3 n;layout(location=3)in float ao;layout(location=4)in vec4 bw;layout(location=5)in vec2 uv;layout(location=6)in vec4 tg;
layout(location=8)in vec4 i0;layout(location=9)in vec4 iA;layout(location=10)in vec4 iB;layout(location=11)in vec4 iT;layout(location=12)in vec4 iG;
uniform sampler2D uF,uRest;uniform vec4 uS;
mat3x4 row(int r,int b){return mat3x4(texelFetch(uF,ivec2(b*3,r),0),texelFetch(uF,ivec2(b*3+1,r),0),texelFetch(uF,ivec2(b*3+2,r),0));}
mat3x4 rst(int b){return mat3x4(texelFetch(uRest,ivec2(b*3,0),0),texelFetch(uRest,ivec2(b*3+1,0),0),texelFetch(uRest,ivec2(b*3+2,0),0));}
mat3x4 pose(int b){mat3x4 a=row(int(iA.x),b)*(1.-iA.z)+row(int(iA.y),b)*iA.z;if(iB.w>0.){mat3x4 c=row(int(iB.x),b)*(1.-iB.z)+row(int(iB.y),b)*iB.z;a=a*(1.-iB.w)+c*iB.w;}return a;}
void skin(out vec3 W,out vec3 N,out vec3 T){vec3 v=p*uS.x,q=vec3(0.),m=vec3(0.),t=vec3(0.);float ws=dot(bw,vec4(1.));
 for(int k=0;k<4;k++){float w=bw[k]/max(ws,1e-4);if(w<=0.)continue;int b=int(bi[k]);mat3x4 R=rst(b),P=pose(b);vec3 l=vec4(v,1.)*R,ln=vec4(n,0.)*R,lt=vec4(tg.xyz,0.)*R;q+=w*(vec4(l,1.)*P);m+=w*(vec4(ln,0.)*P);t+=w*(vec4(lt,0.)*P);}
 q*=i0.w;float c=cos(i0.z),s=sin(i0.z);mat2 Rz=mat2(c,s,-s,c);W=vec3(Rz*q.xy+i0.xy,q.z+iA.w);N=normalize(vec3(Rz*m.xy,m.z)+1e-5);T=vec3(Rz*t.xy,t.z);}`;
let tex2P=null,depth2P=null,cast2P=null;function progs2(){if(tex2P!==null)return !!tex2P;try{
tex2P=prog(`${SKIN2}uniform mat4 uVP;out vec3 vW,vN,vTg;out vec2 vUV;out float vA,vSg;flat out vec4 vT,vG;void main(){vec3 W,N,T;skin(W,N,T);vW=W;vN=N;vTg=T;vSg=tg.w<0.?-1.:1.;vUV=uv;vA=ao;vT=iT;vG=iG;gl_Position=uVP*vec4(W,1.);}`,
`in vec3 vW,vN,vTg;in vec2 vUV;in float vA,vSg;flat in vec4 vT,vG;out vec4 o;${LIGHT}uniform sampler2D uAlb,uNrm;uniform vec4 uS;uniform float uGl;
void main(){vec4 t=texture(uAlb,vUV),nm=texture(uNrm,vUV);vec3 a=pow(t.rgb,vec3(2.2))*vT.rgb,N=normalize(gl_FrontFacing?vN:-vN),tn=nm.xyz*2.-1.;tn.xy*=uS.y;
 if(uS.w>.5&&dot(vTg,vTg)>1e-8){vec3 T=normalize(vTg-N*dot(N,vTg)),B=cross(N,T)*vSg;if(!gl_FrontFacing)B=-B;N=normalize(T*tn.x+B*tn.y+N*max(tn.z,.15));}
 else{vec3 d1=dFdx(vW),d2=dFdy(vW);vec2 u1=dFdx(vUV),u2=dFdy(vUV);vec3 c2=cross(d2,N),c1=cross(N,d1),T=c2*u1.x+c1*u2.x,B=c2*u1.y+c1*u2.y;float im=inversesqrt(max(max(dot(T,T),dot(B,B)),1e-24));N=normalize(T*im*tn.x+B*im*tn.y+N*max(tn.z,.15));}
 float ao=mix(.14,1.,vA*vA)*(.5+.5*smoothstep(-.15,.6,vW.z));float me=1.-t.a,g=uGl;
 vec3 c=shade(vW,N,a,me,g,ao,.16),E=normalize(uEye-vW);
 {float fc=max(dot(N,E),0.);c+=a*(uAmb*.48+min(uMoonC,vec3(.38))*.13)*pow(1.-fc,2.4)*mix(.55,1.,ao);c+=a*fc*.10;}
 c=mix(c,vG.rgb*(.35+.65*pow(1.-abs(dot(N,E)),1.5))+c*.4,vG.a);o=vec4(tone(c),1.);}`);
depth2P=prog(`${SKIN2}uniform mat4 uSM;void main(){vec3 W,N,T;skin(W,N,T);gl_Position=uSM*vec4(W,1.);}`,`void main(){}`);
cast2P=prog(`${SKIN2}uniform mat4 uVP;uniform vec4 uL;out float vD;void main(){vec3 W,N,T;skin(W,N,T);float k=uL.z/max(uL.z-W.z,.45);vec2 s=uL.xy+(W.xy-uL.xy)*k;vD=length(s-i0.xy)*.24+length(i0.xy-uL.xy)/uL.w;gl_Position=uVP*vec4(s,.012,1.);}`,`in float vD;out vec4 o;uniform float uAl;void main(){o=vec4(.004,.003,.006,clamp(1.-vD,0.,1.)*uAl);}`);
return true}catch(e){console.warn('weighted models unavailable, classic hero kept:',e);tex2P=false;return false}}
let CAST3=null;const SMOOTH={};
function mesh2(D){const vao=gl.createVertexArray();gl.bindVertexArray(vao);const vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,raw(D.v),gl.STATIC_DRAW);
 const S_=D.tangents?28:24,at=(i,n,t,norm,o,int)=>{gl.enableVertexAttribArray(i);int?gl.vertexAttribIPointer(i,n,t,S_,o):gl.vertexAttribPointer(i,n,t,norm,S_,o)};
 at(0,3,gl.SHORT,true,0);at(5,2,gl.UNSIGNED_SHORT,true,6);at(2,3,gl.BYTE,true,10);at(3,1,gl.UNSIGNED_BYTE,true,13);at(1,4,gl.UNSIGNED_BYTE,0,14,1);at(4,4,gl.UNSIGNED_BYTE,true,18);
 if(D.tangents)at(6,4,gl.BYTE,true,22);else{gl.disableVertexAttribArray(6);gl.vertexAttrib4f(6,0,0,0,1)}
 const ib=gl.createBuffer(),x=raw(D.i);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,x,gl.STATIC_DRAW);for(let i=8;i<13;i++){gl.enableVertexAttribArray(i);gl.vertexAttribDivisor(i,1)}
 const i32=!!D.i32;return{vao,n:x.byteLength/(i32?4:2),it:i32?gl.UNSIGNED_INT:gl.UNSIGNED_SHORT,scale:D.scale,wave:0,tg:D.tangents?1:0}}
function texImg(u,src,px){const t=tex(u);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(px));gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);const i=new Image();i.onload=()=>{gl.activeTexture(gl.TEXTURE0+u);gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,i);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);const an=gl.getExtension('EXT_texture_filter_anisotropic');if(an)gl.texParameterf(gl.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,8)};i.src=src;return t}
function kind2(name,D){if(!D.tex||!D.tex.alb||!D.tex.nrm)throw new Error('weighted model without textures: '+name);const k=K3[name]={name,hi:mesh2(D),lo:null,nb:D.bones.length,bones:D.bones,list:[],skin:1,smooth:1,near:0};
 k.alb=texImg(TU.Alb,D.tex.alb,[128,110,90,255]);k.nrm=texImg(TU.Nrm,D.tex.nrm,[128,128,255,255]);k.nscale=D.nrmScale??1;k.gloss=D.gloss??.06;
 const r=new Float32Array(raw(D.rest));k.rest=tex(TU.Rest);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA32F,D.bones.length*3,1,0,gl.RGBA,gl.FLOAT,r);for(const q of[gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,q,gl.NEAREST);return k}
function models2(P,o){if(!tex2P)return;const Q=P===bodyP?tex2P:P===depthP?depth2P:P===castP?cast2P:null;if(!Q)return;let go=false;for(const n in K3){const k=K3[n];if(k.smooth&&k.cnt&&!o.skip?.(n,false))go=true}if(!go)return;
 use3(Q);if(P===castP&&CAST3){gl.uniform4fv(Q.u.uL,CAST3.slice(0,4));gl.uniform1f(Q.u.uAl,CAST3[4])}
 for(const n in K3){const k=K3[n];if(!k.smooth||!k.cnt||o.skip?.(n,false))continue;const M=k.hi;gl.bindVertexArray(M.vao);gl.bindBuffer(gl.ARRAY_BUFFER,inst);for(let i=0;i<5;i++)gl.vertexAttribPointer(8+i,4,gl.FLOAT,false,80,k.off*80+i*16);
  gl.activeTexture(gl.TEXTURE0+TU.F);gl.bindTexture(gl.TEXTURE_2D,k.hero&&HERO?HERO.tex:k.tex);gl.activeTexture(gl.TEXTURE0+TU.Rest);gl.bindTexture(gl.TEXTURE_2D,k.rest);gl.activeTexture(gl.TEXTURE0+TU.Alb);gl.bindTexture(gl.TEXTURE_2D,k.alb);gl.activeTexture(gl.TEXTURE0+TU.Nrm);gl.bindTexture(gl.TEXTURE_2D,k.nrm);
  gl.uniform4f(Q.u.uS,M.scale,k.nscale,k.nb,M.tg);if(Q.u.uGl)gl.uniform1f(Q.u.uGl,k.gloss);gl.drawElementsInstanced(gl.TRIANGLES,M.n,M.it,0,k.cnt)}
 gl.activeTexture(gl.TEXTURE0+TU.Shadow)}
"""
# the hero body switch, right after the hero is set up
BODY = r"""
/* hero bodies: classic by default; a weighted body is opt-in */
HERO.a0=HERO.a;HERO.clips0=HERO.clips;HERO.body=null;
function heroBody(name){const off=()=>{HERO.body=null;HERO.a=HERO.a0;HERO.clips=HERO.clips0;return null};if(!HERO)return null;
 const D=name&&Object.prototype.hasOwnProperty.call(SMOOTH,name)?SMOOTH[name]:null;if(!D)return off();
 const B=HERO.bones,tw=B.length*12+16;if(!D.bones||D.bones.length!==B.length||D.bones.some((b,i)=>b!==B[i]))return off();
 if(D.anim){const n=raw(D.anim).byteLength/4;if(!D.clips||n%tw||Object.keys(HERO.clips0).some(c=>{const q=D.clips[c];return !q||q[0]+q[1]>n/tw||q[1]<1}))return off()}
 if(!K3[name]){if(!progs2())return off();try{kind2(name,D)}catch(e){console.warn('hero body unavailable:',e);delete K3[name];return off()}}
 const k=K3[name];k.hero=1;HERO.body=name;if(!k.anim){k.anim=D.anim?new Float32Array(raw(D.anim)):null;k.clips=D.clips}if(k.anim){HERO.a=k.anim;HERO.clips=k.clips}else{HERO.a=HERO.a0;HERO.clips=HERO.clips0}return name}
window.heroBody=heroBody;
// register a hero body at run time (a future hero, or a test): data in the same format as a smooth model json
window.heroBodyData=(name,D)=>{if(typeof name!=='string'||!name||!D||!D.smooth||K3[name])return false;SMOOTH[name]=D;return true};
window.heroBodyGet=name=>Object.prototype.hasOwnProperty.call(SMOOTH,name)?SMOOTH[name]:null;
{let q=null;try{q=new URLSearchParams(location.search).get('hero')}catch(e){}if(!q)try{q=localStorage.getItem('fo.hero')}catch(e){}if(q)heroBody(q)}
"""
def game(r):
    r("TU={F:0,A:1,B:2,G:3,N:4,Mask:5,Shadow:6}", "TU={F:0,A:1,B:2,G:3,N:4,Mask:5,Shadow:6,Alb:10,Nrm:11,Rest:12}")
    r("const floorP=prog(", JS + "const floorP=prog(")
    r("const K3={};function kind(name,D,L){", "const K3={};function kind(name,D,L){if(D.smooth){SMOOTH[name]=D;return null}")
    r("function models(P,o={}){use3(P);for(const n in K3){const k=K3[n];if(!k.cnt)continue;", "function models(P,o={}){use3(P);for(const n in K3){const k=K3[n];if(!k.cnt||k.smooth)continue;")
    r("gl.UNSIGNED_SHORT,0,c)}}}", "gl.UNSIGNED_SHORT,0,c)}}models2(P,o)}")
    r("gl.uniform1f(castP.u.uAl,main3[4]);models(castP", "gl.uniform1f(castP.u.uAl,main3[4]);CAST3=main3;models(castP")
    r("if(HERO){HERO.hips=HB.bones.indexOf('Hips');", "if(HERO){HERO.hips=HB.bones.indexOf('Hips');" + BODY)
    r("const heroLook=()=>{const l=['hero_core']", "const heroLook=()=>{if(HERO&&HERO.body&&K3[HERO.body]){const l=[HERO.body],e=V.eq||{};for(const s of['weapon','off'])if(e[s])l.push('gear_'+s);return l.filter(n=>K3[n])}const l=['hero_core']")
