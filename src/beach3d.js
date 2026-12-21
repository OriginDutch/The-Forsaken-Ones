
/* ---------- the beach in 3D: one smooth terrain mesh and a water surface ---------- */
let BCH=null;const WZ=-.06,SKY={day:0,open:0};
const terrP=prog(`layout(location=0)in vec3 p;layout(location=1)in vec3 n;layout(location=2)in vec4 m;uniform mat4 uVP;out vec3 vW,vN;out vec4 vM;void main(){vW=p;vN=n;vM=m;gl_Position=uVP*vec4(p,1.);}`,
`in vec3 vW,vN;in vec4 vM;out vec4 o;${LIGHT}uniform vec3 uGa,uGb,uGc,uGd,uGx;uniform float uGl;uniform vec4 uP1,uP2,uPx,uTn;
// noise without visible repeats: two rotated, offset lookups blended by a slow mask
float nn(vec2 p){float b=texture(uN,p*.0137+.31).r;vec2 q=mat2(.8,-.6,.6,.8)*p+vec2(17.3,5.1);return mix(texture(uN,p).r,texture(uN,q).r,smoothstep(.3,.7,b));}
float h21(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
// scattered stones: k=0 pebbles (round), k=1 rubble (angular, bigger); returns x=cover, y=shade, z=id
vec3 stones(vec2 p,float sc,float k,float dens){vec2 g=p*sc,c=floor(g);vec3 r=vec3(0.,1.,0.);for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 o=c+vec2(i,j),h=vec2(h21(o),h21(o+7.7));if(h21(o+3.1)>dens)continue;
  vec2 d=g-(o+.2+h*.6);float an=h.x*6.28;d=mat2(cos(an),-sin(an),sin(an),cos(an))*d;float rad=mix(.1,.26,h.y)*(1.+k*.5);d.y*=1.+.5*h.x;
  float dist=k>.5?max(max(abs(d.x),abs(d.y)*1.2),abs(d.x*.7+d.y*.7)*1.1)+.04*sin(atan(d.y,d.x)*5.+h.y*9.)*rad*4.:length(d);float cv=smoothstep(rad,rad*.8,dist);
  float sh=smoothstep(rad*1.35,rad,length(d+vec2(.05,-.06)))*.22;if(cv>r.x||sh>.0&&r.x<.01){r=vec3(max(cv,r.x),mix(1.-sh,.72+.5*(1.-dist/rad)-.2*(d.x-d.y)/rad,cv),h.x);}}return r;}
vec3 patchL(vec4 P,float amt,float sc,vec3 a,inout float gl,inout vec3 Nadd,float fl){int k=int(P.w+.5);if(k==0||amt<=0.)return a;
  float th=1.-amt*.55;float msk=smoothstep(th,th+.1,nn(vW.xy*sc*.045+P.w*3.7)*.8+nn(vW.xy*sc*.19+1.3)*.2)*fl;if(msk<=0.)return a;vec3 c=P.rgb;
  if(k==1){float rr=sin(dot(vW.xy,vec2(4.3,2.2))+nn(vW.xy*.6)*7.)*.5+.5;return mix(a,c*(.88+.14*nn(vW.xy*1.9)+.06*rr),msk*.9);}
  if(k==2){vec3 s=stones(vW.xy,2.2*sc,0.,.12+.3*msk);float hv=h21(vec2(s.z,1.));vec3 pc=c*(.55+.8*hv)*mix(vec3(1.),vec3(1.12,.98,.85),h21(vec2(s.z,4.)));return mix(a,pc,s.x*msk)*mix(1.,s.y,msk);}
  if(k==3){float m2=smoothstep(.0,.35,msk),rim=smoothstep(.0,.12,msk)*(1.-smoothstep(.12,.35,msk));gl=max(gl,.9*m2);Nadd*=1.-m2*.85;return mix(a*(1.-.25*rim),a*.72+c*.35+.04*nn(vW.xy*2.+uTime*.05),m2);}
  if(k==4){vec3 s=stones(vW.xy,1.1*sc,1.,.1+.35*msk);vec3 col=mix(a,a*.82,msk*.35);return mix(col,c*(.7+.6*h21(vec2(s.z,2.))),s.x)*mix(1.,s.y,msk);}
  if(k==5){float sp=step(.82,h21(floor(vW.xy*22.*sc)))*step(.5,nn(vW.xy*3.));return mix(a,c,sp*msk*.85);}
  return a;}
void main(){vec4 m=vM/max(.001,vM.x+vM.y+vM.z+vM.w);
 float n1=nn(vW.xy*.23),n2=nn(vW.xy*1.15),n3=nn(vW.xy*.061),rip=sin(vW.x*5.1+vW.y*2.3+n1*6.)*.5+.5;
 float w2=nn(vW.xy*.5),rp=sin(dot(vW.xy,vec2(3.1,5.3))+w2*9.)*.5+.5,gr=texture(uN,vW.xy*3.7).r;vec3 sand=uGa*(.80+.16*n1+.07*n2+.10*rp*rp*uGx.x+.10*(gr-.5)),wet=uGb*(.82+.2*n1),jung=uGc*mix(.8,1.15,n2)*(.75+.45*n3),rock=uGd*mix(.85,1.15,n1)*(.72+.45*n2);
 float sl=step(1.5,uGx.z),cz=min(uGx.z,1.);vec2 q=vW.xy*mix(1.45,.62,sl)+(vec2(texture(uN,vW.xy*.19).r,texture(uN,vW.yx*.23+.3).r)-.5)*mix(.9,.12,sl);float rw=floor(q.y);q.x+=fract(rw*.618)+.0;vec2 sid=floor(q),fq=fract(q);float hs=fract(sin(dot(sid,vec2(12.9898,78.233)))*43758.5);
 float bev=min(min(fq.x,1.-fq.x)*(.8+hs*.5),min(fq.y,1.-fq.y));float fl0=smoothstep(.86,.96,vN.z);float cob=fl0*cz*smoothstep(mix(.07,.035,sl),.0,bev)*smoothstep(.3,.55,texture(uN,vW.xy*.07).r+.18);
 float tone2=1.+fl0*cz*(hs-.5)*.28*smoothstep(.3,.55,texture(uN,vW.xy*.07).r+.18);wet*=(1.-cob*.5)*tone2;sand*=(1.-cob*.35)*tone2;
 float sn=uGx.y*smoothstep(.55,.85,vN.z)*smoothstep(.35,.6,n3+n1*.3);rock=mix(rock,vec3(.74,.77,.82),sn);
 float steep=1.-vN.z;float st=texture(uN,vec2(vW.z*.9,(vW.x+vW.y)*.04)).r;rock*=mix(1.,.62+.55*st+.12*sin(vW.z*11.+n1*4.),smoothstep(.25,.6,steep));rock=mix(rock,rock*vec3(.95,.9,.8),smoothstep(.2,.0,steep)*.4);
 vec3 a=sand*m.x+wet*m.y+jung*m.z+rock*m.w;a*=.86+.28*nn(vW.xy*.029+.17);
 float tv=nn(vW.xy*.043+5.3),tv2=nn(vW.xy*.16+2.1);a*=mix(vec3(1.),uTn.rgb,smoothstep(.35,.75,tv)*uTn.a)*(.93+.14*tv2);
 float gl0=0.;vec3 Nk=vec3(1.);float flw=smoothstep(.8,.95,vN.z)*(1.-m.w)*(1.-smoothstep(.02,-.25,vW.z));
 a=patchL(uP1,uPx.x,uPx.y,a,gl0,Nk,flw);a=patchL(uP2,uPx.z,uPx.w,a,gl0,Nk,flw);a*=a;
 vec3 N=normalize(vN+vec3(dFdx(n2),dFdy(n2),0.)*(-2.2*m.w-.5*m.z-.25*m.x)/max(fwidth(vW.x),.02)*.02*Nk.x);
 float uw=smoothstep(.02,-.7,vW.z);a=mix(a,a*vec3(.45,.75,.72),uw);
 vec3 lit=shade(vW,N,a,0.,max(m.y*.75+m.w*.12,gl0),mix(1.,.8,m.w),0.);lit+=uGl*vec3(1.,.32,.07)*smoothstep(.16,-.04,vW.z)*(.24+.16*sin(uTime*1.3+vW.x*.7));o=vec4(tone(lit),1.);}`);
const terrD=prog(`layout(location=0)in vec3 p;uniform mat4 uSM;void main(){gl_Position=uSM*vec4(p,1.);}`,`void main(){}`);
const waterP=prog(`layout(location=0)in vec2 p;uniform mat4 uVP;uniform vec2 uWS;out vec3 vW;void main(){vW=vec3((p*1.5+.5)*uWS*vec2(1.,-1.),${WZ});gl_Position=uVP*vec4(vW,1.);}`,
`in vec3 vW;out vec4 o;${LIGHT}uniform sampler2D uH;uniform vec2 uWS;uniform vec3 uLS,uLD,uLF;uniform vec4 uLX;
float hgt(vec2 q){return texture(uH,vec2(q.x,-q.y)/uWS).r*4.-2.;}
void main(){float h=hgt(vW.xy),d=${WZ}-h;if(d<=0.)discard;vec2 q=vW.xy;float t=uTime;
 t*=1.-uLX.w*.75;float bm=smoothstep(.3,.7,texture(uN,q*.011+.47).r);mat2 R1=mat2(.8,-.6,.6,.8),R2=mat2(.28,.96,-.96,.28);
 float a1=mix(texture(uN,q*.21+vec2(t*.021,t*.013)).r,texture(uN,R1*q*.19+vec2(-t*.015,t*.02)+3.1).r,bm),a2=mix(texture(uN,q*.47-vec2(t*.017,-t*.024)).r,texture(uN,R2*q*.43+vec2(t*.02,t*.011)+7.7).r,1.-bm),a3=mix(texture(uN,q*1.3+vec2(t*.05,t*.03)).r,texture(uN,R1*q*1.17-vec2(t*.04,t*.035)+1.9).r,bm);
 vec3 N=normalize(vec3(dFdx(a1+a2*.6+a3*.25),dFdy(a1+a2*.6+a3*.25),0.)*-.9/max(fwidth(q.x),.015)*.015+vec3(0.,0.,1.));
 vec3 sh=uLS,dp=uLD,col=mix(sh,dp,smoothstep(.04,1.25,d));col*=col;
 float al=mix(uLX.x,uLX.y,smoothstep(0.,1.,d));
 float foam=smoothstep(.13,.0,d+(a2-.5)*.10)*smoothstep(.25,.65,a3+.25);
 float swell=smoothstep(.82,1.,sin(d*13.-t*2.1+a1*4.))*smoothstep(.55,.06,d)*smoothstep(.35,.7,a2);foam=max(foam,swell*.75);
 vec3 E=normalize(uEye-vW),R=reflect(-E,N);float fr=.03+.6*pow(1.-max(dot(N,E),0.),4.);
 vec3 c=shade(vW,N,col,0.,.97,1.,0.)*(.85+.3*a2)+min(uAmb,vec3(.13))*fr*1.5+min(uMoonC,vec3(.5))*fr*.3;c+=min(uMoonC,vec3(.6))*pow(max(dot(R,normalize(uMoon)),0.),70.)*1.1*(1.-uLX.z)*smoothstep(.35,.7,a3)*smoothstep(1.3,.9,uMoonC.r);
 vec3 f=shade(vW,vec3(0.,0.,1.),uLF*uLF,0.,0.,1.,.3);foam*=1.-uLX.w*.6;c=mix(c,f,foam);al=max(al,foam*.95);
 if(uLX.z>0.){float cr=smoothstep(.5,.66,a1*.55+a2*.6+a3*.15)+smoothstep(.22,.0,d)*.8,pu=.85+.15*sin(uTime*1.7+a1*9.);vec3 hot=col*(2.4+1.8*smoothstep(.55,.2,a2))*pu;c=mix(hot,vec3(.07,.035,.025)+col*.08*(1.-cr),clamp(cr,0.,.92));al=1.;}
 o=vec4(tone(c),al);}`);
function buildBeach(z){const{F,FN,FC,t,blk}=z.fine,V=FN+1,h=new Float32Array(FN*FN),hs=new Float32Array(FN*FN);
  // how far each cell is from dry land and from the water, for the shape of the shore
  const dl=new Int16Array(FN*FN).fill(99),q=[];for(let k=0;k<FN*FN;k++)if(t[k]>=2&&t[k]!==6){dl[k]=0;q.push(k)}
  for(let i=0;i<q.length;i++){const k=q[i],x=k%FN;for(const d of[1,-1,FN,-FN]){if((d===1&&x===FN-1)||(d===-1&&!x))continue;const n=k+d;if(n<0||n>=FN*FN||dl[n]!==99)continue;dl[n]=dl[k]+1;q.push(n)}}
  const rk=v=>v===5||v===7,dr=new Int16Array(FN*FN).fill(99),q3=[];for(let k=0;k<FN*FN;k++)if(!rk(t[k])){dr[k]=0;q3.push(k)}
  for(let i=0;i<q3.length;i++){const k=q3[i],x=k%FN;for(const d of[1,-1,FN,-FN]){if((d===1&&x===FN-1)||(d===-1&&!x))continue;const n=k+d;if(n<0||n>=FN*FN||dr[n]!==99)continue;dr[n]=dr[k]+1;q3.push(n)}}
  for(let k=0;k<FN*FN;k++){const x=k%FN,y=k/FN|0,n=hash(x*.37,y*.53),ty=t[k];
    h[k]=ty===0||ty===6&&dl[k]>5?-1.5-Math.min(dl[k],14)*.04:ty===1||ty===6?-.08-dl[k]*.07:ty===2?-.03:ty===4?.07:.05+.05*n}
  for(let pass=0;pass<3;pass++){for(let y=0;y<FN;y++)for(let x=0;x<FN;x++){let s=0,c=0;for(let j=-1;j<2;j++)for(let i=-1;i<2;i++){const a=x+i,b=y+j;if(a<0||b<0||a>=FN||b>=FN)continue;s+=h[b*FN+a];c++}hs[y*FN+x]=s/c}h.set(hs)}
  for(let k=0;k<FN*FN;k++){if(t[k]>=2&&!rk(t[k]))h[k]=clamp(h[k],-.04,.16)}
  // rocks and cliffs rise from their edges: steep sides, rounded tops
  const nz=(x,y,f,s)=>{const X=x*f,Y=y*f,x0=Math.floor(X),y0=Math.floor(Y),u=X-x0,v=Y-y0,a=hash(x0+s,y0),b=hash(x0+1+s,y0),c=hash(x0+s,y0+1),d=hash(x0+1+s,y0+1);return a+(b-a)*u*u*(3-2*u)+(c-a)*v*v*(3-2*v)+(a-b-c+d)*u*v};
  for(let k=0;k<FN*FN;k++){if(!rk(t[k]))continue;const x=k%FN,y=k/FN|0,e=dr[k];
    h[k]+=t[k]===7?(BIOMES[z.biome]?.layout==='tunnels'?2.6+nz(x,y,.06,3)*1.2:1.5+nz(x,y,.045,3)*2.4)+nz(x,y,.16,6)*.5+nz(x,y,.5,9)*.12:Math.min(1.5,.35+e*.32)+nz(x,y,.3,5)*.45+nz(x,y,.9,7)*.15}
  for(let y=0;y<FN;y++)for(let x=0;x<FN;x++){let s=0,c=0;for(let j=-1;j<2;j++)for(let i=-1;i<2;i++){const a=x+i,b=y+j;if(a<0||b<0||a>=FN||b>=FN)continue;s+=h[b*FN+a];c++}hs[y*FN+x]=s/c}
  for(let k=0;k<FN*FN;k++)if(t[k]===5||dr[k]<=1&&!(t[k]===7))h[k]=t[k]===7?h[k]:hs[k];
  const P=new Float32Array(V*V*3),Nn=new Float32Array(V*V*3),M=new Float32Array(V*V*4),HV=new Float32Array(V*V);
  const cellAt=(i,j)=>(clamp(j,0,FN-1))*FN+clamp(i,0,FN-1);
  for(let j=0;j<V;j++)for(let i=0;i<V;i++){const v=j*V+i;let s=0;const w=[0,0,0,0];for(const[a,b]of[[i-1,j-1],[i,j-1],[i-1,j],[i,j]]){const k=cellAt(a,b),ty=t[k];s+=h[k];if(ty===3||ty===6)w[0]++;else if(ty<=2)w[1]++;else if(ty===4)w[2]++;else w[3]++}
    {let cl=0,ct=0,gs=0,gn=0;for(const[a,b]of[[i-1,j-1],[i,j-1],[i-1,j],[i,j]]){const k=cellAt(a,b);if(t[k]===7){cl++;ct+=h[k]}else{gs+=h[k];gn++}}HV[v]=cl>=2?ct/cl:cl?gs/gn:s/4}P[v*3]=i*FC/U;P[v*3+1]=-j*FC/U;P[v*3+2]=HV[v];M.set(w,v*4)}
  for(let j=0;j<V;j++)for(let i=0;i<V;i++){const v=j*V+i,gx=(HV[j*V+Math.min(V-1,i+1)]-HV[j*V+Math.max(0,i-1)])/(2*FC/U),gy=-(HV[Math.min(V-1,j+1)*V+i]-HV[Math.max(0,j-1)*V+i])/(2*FC/U),l=Math.hypot(gx,gy,1);Nn[v*3]=-gx/l;Nn[v*3+1]=-gy/l;Nn[v*3+2]=1/l}
  // cliff faces: trace the outline of every cliff and stand a rock wall up along it
  const cm=(i,j)=>i>=0&&j>=0&&i<FN&&j<FN&&t[j*FN+i]===7?1:0,segs=[];
  for(let j=0;j<FN-1;j++)for(let i=0;i<FN-1;i++){const a=cm(i,j),b=cm(i+1,j),c=cm(i+1,j+1),d=cm(i,j+1),n=a+b*2+c*4+d*8;if(!n||n===15)continue;
    const T=[i+1,j+.5],R_=[i+1.5,j+1],B_=[i+1,j+1.5],L_=[i+.5,j+1],E=[[i+1,j+.5],[i+1.5,j+1],[i+1,j+1.5],[i+.5,j+1]],ed=[];
    // edges crossed: top a-b, right b-c, bottom c-d, left d-a
    const cr=[a!==b,b!==c,c!==d,d!==a],pts=[];for(let q=0;q<4;q++)if(cr[q])pts.push(E[q]);
    if(pts.length===2)segs.push([pts[0],pts[1]]);else if(pts.length===4){segs.push([pts[0],pts[1]]);segs.push([pts[2],pts[3]])}}
  const key=p=>p[0]*4+','+p[1]*4,adj=new Map();for(const g of segs)for(const p of g){const k=key(p);if(!adj.has(k))adj.set(k,[]);adj.get(k).push(g)}
  const used=new Set(),loops=[];for(const g of segs){if(used.has(g))continue;used.add(g);const line=[g[0],g[1]];let ext=true;
    while(ext){ext=false;const end=line.at(-1),nx=(adj.get(key(end))||[]).find(o=>!used.has(o));if(nx){used.add(nx);line.push(key(nx[0])===key(end)?nx[1]:nx[0]);ext=true}}
    if(line.length>4)loops.push(line)}
  const WV=[],WN=[],WM=[],WI=[];
  for(let L of loops){const closed=key(L[0])===key(L.at(-1));if(closed)L.pop();
    for(let r=0;r<2;r++){const o=[];for(let q=0;q<L.length;q++){const a=L[q],b=L[(q+1)%L.length];if(!closed&&q===L.length-1){o.push(a);break}o.push([a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25],[a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75])}L=o}
    const n=L.length,rows=7,base=WV.length/3;
    for(let q=0;q<n;q++){const a=L[(q-1+n)%n],b=L[(q+1)%n];let nx=b[1]-a[1],ny=-(b[0]-a[0]);const l=Math.hypot(nx,ny)||1;nx/=l;ny/=l;
      const px=L[q][0],py=L[q][1];if(cm(Math.floor(px+nx*.7),Math.floor(py+ny*.7))){nx=-nx;ny=-ny}
      const ci=clamp(Math.floor(px-nx*.8),0,FN-1),cj=clamp(Math.floor(py-ny*.8),0,FN-1),top=t[cj*FN+ci]===7?h[cj*FN+ci]:2.6;
      for(let r=0;r<=rows;r++){const u=r/rows,z=-.25+(top+.25)*u,led=(nz(q*.18,Math.floor(z*2.2),1,4)-.5)*.32+Math.sin(z*5.5+q*.05)*.07,lean=Math.max(0,nz(px*.05,py*.05,1,11)*2.2-.75),out=(.22+led*(u>.02&&u<.98?1:0)+(u<.02?.12:0)-(u>.98?.12:0)+lean*(1-u)*(1-u))*FC/U;
        WV.push((px+nx*out*U/FC)*FC/U,-(py+ny*out*U/FC)*FC/U,z);WN.push(nx,-ny,0);WM.push(0,0,0,1)}}
    const segsN=closed?n:n-1;for(let q=0;q<segsN;q++){const a=base+q*(rows+1),b=base+((q+1)%n)*(rows+1);for(let r=0;r<rows;r++)WI.push(a+r,b+r,a+r+1,a+r+1,b+r,b+r+1)}}
  // normals that follow the ledges
  {const NN=new Float32Array(WV.length);for(let i=0;i<WI.length;i+=3){const[a,b,c]=[WI[i],WI[i+1],WI[i+2]].map(v=>v*3),ux=WV[b]-WV[a],uy=WV[b+1]-WV[a+1],uz=WV[b+2]-WV[a+2],vx=WV[c]-WV[a],vy=WV[c+1]-WV[a+1],vz=WV[c+2]-WV[a+2],nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;for(const v of[a,b,c]){NN[v]+=nx;NN[v+1]+=ny;NN[v+2]+=nz}}
   for(let v=0;v<NN.length;v+=3){const l=Math.hypot(NN[v],NN[v+1],NN[v+2])||1,d=(NN[v]*WN[v]+NN[v+1]*WN[v+1])<0?-1:1;WN[v]=NN[v]/l*d;WN[v+1]=NN[v+1]/l*d;WN[v+2]=NN[v+2]/l*d}}
  // skip the open sea far from any shore
  const idx=[];for(let j=0;j<FN;j++)for(let i=0;i<FN;i++){if(dl[j*FN+i]>18)continue;const a=j*V+i,b=a+1,c=a+V,d=c+1;idx.push(a,c,b,b,c,d)}
  const vao=gl.createVertexArray();gl.bindVertexArray(vao);const put=(loc,arr,n)=>{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,arr,gl.STATIC_DRAW);gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,n,gl.FLOAT,false,0,0)};
  put(0,P,3);put(1,Nn,3);put(2,M,4);const ib=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint32Array(idx),gl.STATIC_DRAW);gl.bindVertexArray(null);
  let cvao=null,cn=0;if(WI.length){cvao=gl.createVertexArray();gl.bindVertexArray(cvao);put(0,new Float32Array(WV),3);put(1,new Float32Array(WN),3);put(2,new Float32Array(WM),4);const ib2=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib2);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint32Array(WI),gl.STATIC_DRAW);gl.bindVertexArray(null);cn=WI.length}
  // heights for the water, as a texture
  const ht=new Uint8Array(V*V);for(let v=0;v<V*V;v++)ht[v]=clamp(Math.round((HV[v]+2)/4*255),0,255);
  const tx=gl.createTexture();gl.activeTexture(gl.TEXTURE0+7);gl.bindTexture(gl.TEXTURE_2D,tx);gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.texImage2D(gl.TEXTURE_2D,0,gl.R8,V,V,0,gl.RED,gl.UNSIGNED_BYTE,ht);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  BCH={z,look:BIOMES[z.biome]?.look||BIOMES.isle.look,vao,n:idx.length,cvao,cn,tx,ws:[FN*FC/U,FN*FC/U],HV,V,FC}}
// ground height at a spot in the game, for feet and splashes
const beachH=(x,y)=>{if(!BCH)return 0;const i=clamp(Math.round(x/BCH.FC),0,BCH.V-1),j=clamp(Math.round(y/BCH.FC),0,BCH.V-1);return BCH.HV[j*BCH.V+i]};
function beachDepth(){gl.useProgram(terrD.p);gl.uniformMatrix4fv(terrD.u.uSM,false,SMm);gl.bindVertexArray(BCH.vao);gl.drawElements(gl.TRIANGLES,BCH.n,gl.UNSIGNED_INT,0);if(BCH.cvao){gl.bindVertexArray(BCH.cvao);gl.drawElements(gl.TRIANGLES,BCH.cn,gl.UNSIGNED_INT,0)}}
function beachGround(){use3(terrP);const L=BCH.look;gl.uniform3fv(terrP.u.uGa,L.a);gl.uniform3fv(terrP.u.uGb,L.b);gl.uniform3fv(terrP.u.uGc,L.c);gl.uniform3fv(terrP.u.uGd,L.d);gl.uniform3f(terrP.u.uGx,L.rip||0,L.snow||0,L.cobble||0);gl.uniform1f(terrP.u.uGl,L.liq.glow||0);{const P=L.patch||[],f=(i,u)=>{const q=P[i];gl.uniform4f(u,...(q?[...q.c,q.k]:[0,0,0,0]))};f(0,terrP.u.uP1);f(1,terrP.u.uP2);gl.uniform4f(terrP.u.uPx,P[0]?.amt||0,P[0]?.sc||1,P[1]?.amt||0,P[1]?.sc||1);gl.uniform4f(terrP.u.uTn,...(L.tint||[1,1,1,0]))}gl.bindVertexArray(BCH.vao);gl.drawElements(gl.TRIANGLES,BCH.n,gl.UNSIGNED_INT,0);if(BCH.cvao){gl.disable(gl.CULL_FACE);gl.bindVertexArray(BCH.cvao);gl.drawElements(gl.TRIANGLES,BCH.cn,gl.UNSIGNED_INT,0)}}
function beachWater(){use3(waterP);const Q=BCH.look.liq;gl.uniform3fv(waterP.u.uLS,Q.sh);gl.uniform3fv(waterP.u.uLD,Q.dp);gl.uniform3fv(waterP.u.uLF,Q.foam);gl.uniform4f(waterP.u.uLX,Q.al[0],Q.al[1],Q.glow,Q.calm);gl.activeTexture(gl.TEXTURE0+7);gl.bindTexture(gl.TEXTURE_2D,BCH.tx);gl.uniform1i(waterP.u.uH,7);gl.uniform2fv(waterP.u.uWS,BCH.ws);gl.bindVertexArray(quad.one);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
// sun or moon for the open sky
function setSky(z){const B=BIOMES[z.biome],sk=B?.sky||'crypt',day=sk==='rand'&&z.day||sk==='day'?1:0;SKY.day=day;SKY.open=z.fine&&sk!=='cave'&&sk!=='ember'?1:0;
  const v=day?[-.35,.42,.84]:[-.46,.36,.81],l=Math.hypot(...v);for(let i=0;i<3;i++)MOON[i]=v[i]/l;
  SKY.c=day?[1.75,1.55,1.25]:sk==='cave'?[.015,.015,.025]:sk==="ember"?[.38,.25,.19]:z.fine?[.36,.46,.78]:[.44,.60,.98];
  SKY.a=day?[.30,.36,.46]:sk==='cave'?[.21,.20,.25]:sk==='ember'?[.19,.12,.10]:z.fine?[.085,.10,.15]:[.105,.120,.175];
  const fg=B?.fog;SKY.fog=fg?(day?[fg[0]*2.2,fg[1]*2.2,fg[2]*2.2,fg[3]*.6]:fg):[0,0,0,0];if(sk==='ember')SKY.fog=[.25,.06,.02,.3]}
// wading: rings and spray around legs in the shallows
const wetAt=(x,y)=>{const f=S.z.fine;if(!f)return 0;const i=Math.floor(x/f.FC),j=Math.floor((y+FOOT)/f.FC);if(i<0||j<0||i>=f.FN||j>=f.FN)return 0;return f.t[j*f.FN+i]===1?1:0};
function beachFx(){const z=WZ+.03,who=[S.p,...S.mobs.filter(m=>m.life>0&&Math.abs(m.x-S.p.x)<700&&Math.abs(m.y-S.p.y)<500)];
  for(const e of who){if(!wetAt(e.x,e.y))continue;const X=wx(e.x),Y=wy(e.y),mv=Math.hypot(e.x-(e.lx??e.x),e.y-(e.ly??e.y));e.lx=e.x;e.ly=e.y;const r=e===S.p?.34:.3;
    puff(X,Y,z,r+.04*Math.sin(GT*6+e.x),[.75,.86,.88],.22,1);if(mv>.4){const a=GT*9+e.y;puff(X+Math.cos(a)*.15,Y+Math.sin(a)*.15,z+.12,.13,[.85,.92,.95],.35)}}}
window.BCHN=()=>BCH?BCH.n+BCH.cn:0;
// the air of each place: snow, embers, fireflies or dust, always around the camera
function rainFx(){const R=10/Math.min(1,cam.zoom),cx=cam.t[0],cy=cam.t[1],n=coarse?90:200,w=(v,c)=>((v-c+R)%(2*R)+2*R)%(2*R)-R+c;
  for(let i=0;i<n;i++){const h1=hash(i,11),h2=hash(i,12),h3=hash(i,13),f=(GT*(1.6+.5*h3)+h1)%1,X=w(h1*97+GT*.9,cx),Y=w(h2*97+GT*.3,cy),Z=7*(1-f);
    if(Z>.15)line([X,Y,Z],[X+.12,Y+.04,Z+.55],.012,[.7,.78,.9],.28,0);else puff(X,Y,.05,.06+.05*h3,[.75,.8,.9],.35,0)}
  if(SKY.z0!==S.z){SKY.z0=S.z;SKY.a0=[...SKY.a];SKY.fl=0;SKY.nx=GT+6+Math.random()*10}
  if(!SKY.day){if(GT>SKY.nx){SKY.fl=1;SKY.nx=GT+8+Math.random()*16;SKY.f2=GT+.18+Math.random()*.2}if(SKY.f2&&GT>SKY.f2){SKY.fl=Math.max(SKY.fl,.7);SKY.f2=0}SKY.fl*=.86;SKY.a=SKY.a0.map((v,i)=>v+SKY.fl*[.35,.4,.55][i])}}
function air2(A){const R=10/Math.min(1,cam.zoom),cx=cam.t[0],cy=cam.t[1],w=(v,c)=>((v-c+R)%(2*R)+2*R)%(2*R)-R+c;
  for(let i=0;i<A.n;i++){const h1=hash(i,21),h2=hash(i,22),h3=hash(i,23),ph=h3*TAU;
    if(A.k==='leaf'){const f=(GT*(.07+.05*h3)+h1)%1;const X=w(h1*91+GT*.35+Math.sin(GT*1.4+ph)*.5,cx),Y=w(h2*91+Math.cos(GT*1.1+ph)*.4,cy);puff(X,Y,5.5*(1-f)+.05,.06+.03*h2,(A.c||[[.45,.4,.15],[.35,.42,.12],[.5,.3,.12]])[i%3],Math.min(1,(1-f)*6)*.85,1,GT*3+ph)}
    else if(A.k==='bat'){if(SKY.day)return;const g=Math.floor(i/6),a=GT*(.9+.3*hash(g,24))+hash(g,25)*TAU,r=2.5+2*hash(g,26),gx=w(hash(g,27)*91+GT*.4,cx),gy=w(hash(g,28)*91+GT*.25,cy);
      const X=gx+Math.cos(a+i*.5)*r+Math.sin(GT*7+i)*.15,Y=gy+Math.sin(a+i*.5)*r*.7,Z=4.6+Math.sin(GT*3+i)*.4;puff(X,Y,Z,.09,[.03,.03,.04],.9,1);puff(X+.08,Y,Z,.06,[.03,.03,.04],.8*(.5+.5*Math.sin(GT*30+i)),1);puff(X-.08,Y,Z,.06,[.03,.03,.04],.8*(.5+.5*Math.sin(GT*30+i)),1)}}}
function airFx(){if(S.z.rain)rainFx();const B=BIOMES[S.z.biome],A=B?.amb;if(B?.amb2)air2(B.amb2);if(!A||A.night&&SKY.day)return;const R=10/Math.min(1,cam.zoom),cx=cam.t[0],cy=cam.t[1],n=coarse?A.n*.5|0:A.n,w=(v,c)=>((v-c+R)%(2*R)+2*R)%(2*R)-R+c;
  for(let i=0;i<n;i++){const h1=hash(i,1),h2=hash(i,2),h3=hash(i,3),ph=h3*TAU;let X,Y,Z,s,c,a,k=1;
    if(A.k==='snow'){const f=(GT*(.25+.2*h3)+h1)%1;X=w(h1*99+GT*.6+Math.sin(GT*.7+ph)*.4,cx);Y=w(h2*99+GT*.25,cy);Z=6.5*(1-f);s=.05+.04*h2;c=[.95,.97,1];a=.75*Math.min(1,f*5)}
    else if(A.k==='ember'){const f=(GT*(.18+.15*h3)+h1)%1;X=w(h1*99+Math.sin(GT*1.3+ph)*.5,cx);Y=w(h2*99+Math.cos(GT*1.1+ph)*.5,cy);Z=.2+4.5*f;s=.04+.04*h2;c=[1,.38+.2*h3,.08];a=(1-f)*(.6+.4*Math.sin(GT*9+ph));k=0}
    else if(A.k==='fly'){X=w(h1*99+Math.sin(GT*.35+ph)*1.6,cx);Y=w(h2*99+Math.cos(GT*.3+ph*1.3)*1.6,cy);Z=.6+1.2*h3+Math.sin(GT*.8+ph)*.3;s=.05;c=A.c||[.75,1,.35];a=Math.max(0,Math.sin(GT*(1.1+h3)+ph*4))**3;k=0}
    else{X=w(h1*99+GT*.12+Math.sin(GT*.2+ph),cx);Y=w(h2*99+Math.cos(GT*.17+ph),cy);Z=.3+2.6*h3+Math.sin(GT*.4+ph)*.3;s=.035+.03*h2;c=A.c||[.8,.8,.8];a=.22+.15*Math.sin(GT+ph)}
    puff(X,Y,Z,s,c,a,k)}}

// ground height under a world point (outdoor maps only); 0 indoors, never below the water line
function GH(X,Y){if(!BCH)return 0;const V=BCH.V,i=X*U/BCH.FC,j=-Y*U/BCH.FC;if(!(i>=0&&j>=0&&i<V-1&&j<V-1))return 0;const i0=i|0,j0=j|0,u=i-i0,v=j-j0,H=BCH.HV,k=j0*V+i0;
  return Math.max(0,(H[k]*(1-u)+H[k+1]*u)*(1-v)+(H[k+V]*(1-u)+H[k+V+1]*u)*v)}

// the part of the world the camera sees, as a box: screen corners cast onto the ground and onto treetop height, plus a margin
function viewBox(){try{let a=1e9,b=1e9,c=-1e9,d=-1e9;for(const h of[0,3.2])for(const[px,py]of[[0,0],[W,0],[0,H],[W,H],[W/2,0]]){const g=floorAt(px,py,h),X=g[0]/U,Y=-(g[1]+FOOT)/U;if(!isFinite(X)||!isFinite(Y))return null;a=Math.min(a,X);b=Math.min(b,Y);c=Math.max(c,X);d=Math.max(d,Y)}
  const m=3;if(c-a>220||d-b>220)return null;return[a-m,b-m,c+m,d+m]}catch(e){return null}}

// blood is drawn unlit, so it follows how bright the scene is: proper red by day, darker red at night or in caves
function BLD(r,g,b){const l=typeof SKY!=='undefined'?Math.min(1,Math.max(.78,(SKY.a[0]+SKY.c[0]*.35)*1.6)):1;return[r*l,g*l,b*l]}
