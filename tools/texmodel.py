# Textured, smoothly skinned models (experiment build only, EXP=1).
# A model json with "smooth":1 carries: v (24-byte vertices: position, uv, normal, ao, 4 bones, 4 weights),
# i (indices), scale, bones, rest (inverse rest matrices, 3 rows per bone) and tex {alb, nrm} as image data URIs.
# The first such model is the new Torven, drawn instead of hero_core and the robe pieces; poses come from the hero's own row texture.
JS = r"""
/* ---------- textured, smoothly skinned models ---------- */
const SKIN2=`layout(location=0)in vec3 p;layout(location=1)in uvec4 bi;layout(location=2)in vec3 n;layout(location=3)in float ao;layout(location=4)in vec4 bw;layout(location=5)in vec2 uv;
layout(location=8)in vec4 i0;layout(location=9)in vec4 iA;layout(location=10)in vec4 iB;layout(location=11)in vec4 iT;layout(location=12)in vec4 iG;
uniform sampler2D uF,uRest;uniform vec4 uS;
mat3x4 row(int r,int b){return mat3x4(texelFetch(uF,ivec2(b*3,r),0),texelFetch(uF,ivec2(b*3+1,r),0),texelFetch(uF,ivec2(b*3+2,r),0));}
mat3x4 rst(int b){return mat3x4(texelFetch(uRest,ivec2(b*3,0),0),texelFetch(uRest,ivec2(b*3+1,0),0),texelFetch(uRest,ivec2(b*3+2,0),0));}
mat3x4 pose(int b){mat3x4 a=row(int(iA.x),b)*(1.-iA.z)+row(int(iA.y),b)*iA.z;if(iB.w>0.){mat3x4 c=row(int(iB.x),b)*(1.-iB.z)+row(int(iB.y),b)*iB.z;a=a*(1.-iB.w)+c*iB.w;}return a;}
void skin(out vec3 W,out vec3 N){vec3 v=p*uS.x,q=vec3(0.),m=vec3(0.);float ws=dot(bw,vec4(1.));
 for(int k=0;k<4;k++){float w=bw[k]/max(ws,1e-4);if(w<=0.)continue;int b=int(bi[k]);mat3x4 R=rst(b),P=pose(b);vec3 l=vec4(v,1.)*R,ln=vec4(n,0.)*R;q+=w*(vec4(l,1.)*P);m+=w*(vec4(ln,0.)*P);}
 q*=i0.w;float c=cos(i0.z),s=sin(i0.z);mat2 Rz=mat2(c,s,-s,c);W=vec3(Rz*q.xy+i0.xy,q.z+iA.w);N=normalize(vec3(Rz*m.xy,m.z)+1e-5);}`;
const tex2P=prog(`${SKIN2}uniform mat4 uVP;out vec3 vW,vN;out vec2 vUV;out float vA;flat out vec4 vT,vG;void main(){vec3 W,N;skin(W,N);vW=W;vN=N;vUV=uv;vA=ao;vT=iT;vG=iG;gl_Position=uVP*vec4(W,1.);}`,
`in vec3 vW,vN;in vec2 vUV;in float vA;flat in vec4 vT,vG;out vec4 o;${LIGHT}uniform sampler2D uAlb,uNrm;
void main(){vec4 t=texture(uAlb,vUV),nm=texture(uNrm,vUV);vec3 a=pow(t.rgb,vec3(2.2))*vT.rgb,N=normalize(gl_FrontFacing?vN:-vN);
 vec3 d1=dFdx(vW),d2=dFdy(vW);vec2 u1=dFdx(vUV),u2=dFdy(vUV);vec3 c2=cross(d2,N),c1=cross(N,d1),T=c2*u1.x+c1*u2.x,B=c2*u1.y+c1*u2.y;float im=inversesqrt(max(max(dot(T,T),dot(B,B)),1e-24));
 vec3 tn=nm.xyz*2.-1.;N=normalize(T*im*tn.x+B*im*tn.y+N*max(tn.z,.15));
 float ao=mix(.14,1.,vA*vA)*(.5+.5*smoothstep(-.15,.6,vW.z));float me=1.-t.a,g=nm.a;
 vec3 c=shade(vW,N,a,me,g,ao,.16),E=normalize(uEye-vW);c+=(uMoonC*.22+vec3(.015))*pow(1.-max(dot(N,E),0.),3.)*ao*1.2;c+=a*max(dot(N,E),0.)*.10;
 c=mix(c,vG.rgb*(.35+.65*pow(1.-abs(dot(N,E)),1.5))+c*.4,vG.a);o=vec4(tone(c),1.);}`);
const depth2P=prog(`${SKIN2}uniform mat4 uSM;void main(){vec3 W,N;skin(W,N);gl_Position=uSM*vec4(W,1.);}`,`void main(){}`);
const cast2P=prog(`${SKIN2}uniform mat4 uVP;uniform vec4 uL;out float vD;void main(){vec3 W,N;skin(W,N);float k=uL.z/max(uL.z-W.z,.45);vec2 s=uL.xy+(W.xy-uL.xy)*k;vD=length(s-i0.xy)*.24+length(i0.xy-uL.xy)/uL.w;gl_Position=uVP*vec4(s,.012,1.);}`,`in float vD;out vec4 o;uniform float uAl;void main(){o=vec4(.004,.003,.006,clamp(1.-vD,0.,1.)*uAl);}`);
let CAST3=null;
function mesh2(D){const vao=gl.createVertexArray();gl.bindVertexArray(vao);const vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,raw(D.v),gl.STATIC_DRAW);
 const at=(i,n,t,norm,o,int)=>{gl.enableVertexAttribArray(i);int?gl.vertexAttribIPointer(i,n,t,24,o):gl.vertexAttribPointer(i,n,t,norm,24,o)};
 at(0,3,gl.SHORT,true,0);at(5,2,gl.UNSIGNED_SHORT,true,6);at(2,3,gl.BYTE,true,10);at(3,1,gl.UNSIGNED_BYTE,true,13);at(1,4,gl.UNSIGNED_BYTE,0,14,1);at(4,4,gl.UNSIGNED_BYTE,true,18);
 const ib=gl.createBuffer(),x=raw(D.i);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,x,gl.STATIC_DRAW);for(let i=8;i<13;i++){gl.enableVertexAttribArray(i);gl.vertexAttribDivisor(i,1)}return{vao,n:x.byteLength/2,scale:D.scale,wave:0}}
function texImg(u,src,px){const t=tex(u);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(px));const i=new Image();i.onload=()=>{gl.activeTexture(gl.TEXTURE0+u);gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,i);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);const an=gl.getExtension('EXT_texture_filter_anisotropic');if(an)gl.texParameterf(gl.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,8)};i.src=src;return t}
function kind2(name,D){const k=K3[name]={name,hi:mesh2(D),lo:null,nb:D.bones.length,list:[],skin:1,smooth:1,near:0};
 k.alb=texImg(TU.Alb,D.tex.alb,[128,110,90,255]);k.nrm=texImg(TU.Nrm,D.tex.nrm,[128,128,255,90]);
 const r=new Float32Array(raw(D.rest));k.rest=tex(TU.Rest);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA32F,D.bones.length*3,1,0,gl.RGBA,gl.FLOAT,r);for(const q of[gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,q,gl.NEAREST);return k}
function models2(P,o){const Q=P===bodyP?tex2P:P===depthP?depth2P:P===castP?cast2P:null;if(!Q)return;let go=false;for(const n in K3){const k=K3[n];if(k.smooth&&k.cnt&&!o.skip?.(n,false))go=true}if(!go)return;
 use3(Q);if(P===castP&&CAST3){gl.uniform4fv(Q.u.uL,CAST3.slice(0,4));gl.uniform1f(Q.u.uAl,CAST3[4])}
 for(const n in K3){const k=K3[n];if(!k.smooth||!k.cnt||o.skip?.(n,false))continue;const M=k.hi;gl.bindVertexArray(M.vao);gl.bindBuffer(gl.ARRAY_BUFFER,inst);for(let i=0;i<5;i++)gl.vertexAttribPointer(8+i,4,gl.FLOAT,false,80,k.off*80+i*16);
  gl.activeTexture(gl.TEXTURE0+TU.F);gl.bindTexture(gl.TEXTURE_2D,k.hero&&HERO?HERO.tex:k.tex);gl.activeTexture(gl.TEXTURE0+TU.Rest);gl.bindTexture(gl.TEXTURE_2D,k.rest);gl.activeTexture(gl.TEXTURE0+TU.Alb);gl.bindTexture(gl.TEXTURE_2D,k.alb);gl.activeTexture(gl.TEXTURE0+TU.Nrm);gl.bindTexture(gl.TEXTURE_2D,k.nrm);
  gl.uniform4f(Q.u.uS,M.scale,0,k.nb,1);gl.drawElementsInstanced(gl.TRIANGLES,M.n,gl.UNSIGNED_SHORT,0,k.cnt)}
 gl.activeTexture(gl.TEXTURE0+TU.Shadow)}
"""
def game(r):
    r("TU={F:0,A:1,B:2,G:3,N:4,Mask:5,Shadow:6}", "TU={F:0,A:1,B:2,G:3,N:4,Mask:5,Shadow:6,Alb:7,Nrm:8,Rest:9}")
    r("const floorP=prog(", JS + "const floorP=prog(")
    r("const K3={};function kind(name,D,L){", "const K3={};function kind(name,D,L){if(D.smooth){const k=kind2(name,D);if(name==='torven')k.hero=1;return k}")
    r("function models(P,o={}){use3(P);for(const n in K3){const k=K3[n];if(!k.cnt)continue;", "function models(P,o={}){use3(P);for(const n in K3){const k=K3[n];if(!k.cnt||k.smooth)continue;")
    r("gl.UNSIGNED_SHORT,0,c)}}}", "gl.UNSIGNED_SHORT,0,c)}}models2(P,o)}")
    r("gl.uniform1f(castP.u.uAl,main3[4]);models(castP", "gl.uniform1f(castP.u.uAl,main3[4]);CAST3=main3;models(castP")
    r("const heroLook=()=>{const l=['hero_core']", "const heroLook=()=>{if(K3.torven&&!window.OLDHERO){const l=['torven'],e=V.eq||{};for(const s of['weapon','off'])if(e[s])l.push('gear_'+s);return l.filter(n=>K3[n])}const l=['hero_core']")
