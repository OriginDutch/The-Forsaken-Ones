"""Experimental, opt-out lighting pass, applied after the existing terrain patch.
Keep the source replacement checks strict and leave gameplay/render geometry alone.
Use ?lighting=classic on the built HTML to compare with the committed lighting.
"""

def engine(e):
    def rep(a,b,n=1):
        nonlocal e
        assert e.count(a)==n,(e.count(a),a[:100])
        e=e.replace(a,b)

    # The classic switch uses the exact original coefficients and authored sky profiles.
    rep("const LIGHT=\x60uniform vec3", "const LIGHTING_V2=new URLSearchParams(location.search).get('lighting')!=='classic';\nconst LIGHT=\x60uniform vec3")
    rep("uniform int uNL;uniform float uTime,uOpen;uniform vec4 uFog;",
        "uniform int uNL;uniform float uTime,uOpen,uLightingV2,uExposure,uShadowWidth;uniform vec4 uFog;")
    rep("vec3 tone(vec3 c){c*=1.15;", "vec3 tone(vec3 c){c*=mix(1.15,uExposure,uLightingV2);")
    # Same shadow sample count; a slightly wider footprint on the experiment.
    rep("vec2(float(i&1)*1.6-.8,float(i>>1)*1.6-.8)*e",
        "vec2(float(i&1)-.5,float(i>>1)-.5)*mix(1.6,uShadowWidth,uLightingV2)*e")
    # More diffuse lower-hemisphere bounce. The direct light and AO still create depth.
    rep("c=alb*uAmb*(.62+.38*N.z)*ao;",
        "c=alb*uAmb*mix(.62+.38*N.z,.78+.22*N.z,uLightingV2)*ao;")
    # Dielectrics reflect a little light, not a broad white sheen. Preserve metal response.
    rep("vec3 f0=mix(vec3(.05+.10*gloss),alb*2.4,metal);",
        "vec3 f0=mix(vec3(.05+.10*gloss),alb*2.4,metal);if(uLightingV2>.5)f0=mix(vec3(.034+.036*gloss),min(alb*1.65,vec3(.95)),metal);")
    rep("*(.4+gloss*1.6);", "*mix(.4+gloss*1.6,.24+gloss*1.30,uLightingV2);")
    rep("float d=sqrt(d2);L/=d;", "float d=max(sqrt(d2),.0001);L/=d;")
    rep("*q*(.3+gloss*1.5)*ao)", "*q*mix(.3+gloss*1.5,.20+gloss*1.16,uLightingV2)*ao)")
    # Model AO only: lift overly crushed fabric shadows, not the crevices in walls/floors.
    rep("float ao=mix(.12,1.,vA*vA)*(.5+.5*smoothstep(-.15,uWall>.5?.9:.6,vW.z));",
        "float softAO=uLightingV2*(1.-step(.5,uWall));float ao=mix(mix(.12,.25,softAO),1.,vA*vA)*mix(.5+.5*smoothstep(-.15,uWall>.5?.9:.6,vW.z),.66+.34*smoothstep(-.15,.6,vW.z),softAO);")
    # Original additive rim is albedo-independent and creates a white outline on wool.
    # New rim is bounded, coloured by the surface, and accompanied by gentle diffuse fill.
    rep("c+=(min(uMoonC,vec3(.5))*.22+vec3(.015))*pow(1.-max(dot(N,E),0.),3.)*(m==18||m==30?.2:1.)*ao*1.2;c+=a*max(dot(N,E),0.)*.10;",
        "if(uLightingV2<.5){c+=(min(uMoonC,vec3(.5))*.22+vec3(.015))*pow(1.-max(dot(N,E),0.),3.)*(m==18||m==30?.2:1.)*ao*1.2;c+=a*max(dot(N,E),0.)*.10;}else{float facing=max(dot(N,E),0.);float natural=(m==18||m==30)?.2:1.;vec3 bounce=a*(uAmb*.48+min(uMoonC,vec3(.38))*.13);c+=bounce*pow(1.-facing,2.4)*natural*mix(.55,1.,ao);c+=a*(.042+.068*facing)*mix(.65,1.,ao);}")
    # Hero's readability light should not look like a bright blue spotlight.
    rep("lamp(X,Y,2.6,4.5,[.75,.80,1],.55);",
        "lamp(X,Y,2.6,4.5,LIGHTING_V2?[.82,.85,.90]:[.75,.80,1],LIGHTING_V2?.32:.55);")
    # Tone down idle spell light spill; recoil/impact lighting still responds as before.
    rep("lamp(hand[0],hand[1],hand[2]+.2,5.2,e.c,1.0+p.recoil*2.2);",
        "lamp(hand[0],hand[1],hand[2]+.2,5.2,e.c,(LIGHTING_V2?.78:1.0)+p.recoil*2.2);")
    # Pass the same profile to all world shaders using the shared LIGHT block.
    rep("s('uOpen',l=>gl.uniform1f(l,SKY.open));",
        "s('uOpen',l=>gl.uniform1f(l,SKY.open));s('uLightingV2',l=>gl.uniform1f(l,LIGHTING_V2?1:0));s('uExposure',l=>gl.uniform1f(l,SKY.exposure||1.15));s('uShadowWidth',l=>gl.uniform1f(l,SKY.shadowWidth||1.6));")
    # Apply the profile after the original sky code sets the biome, fog and sun direction.
    # Daylight is less intense; wet/overcast sky is less golden, while night retains contrast.
    rep("if(sk==='ember')SKY.fog=[.25,.06,.02,.3]}",
        """if(sk==='ember')SKY.fog=[.25,.06,.02,.3];
  SKY.exposure=1.15;SKY.shadowWidth=1.6;
  if(LIGHTING_V2){
    if(day){
      SKY.c=z.rain?[.87,.91,.94]:[1.16,1.08,.94];
      SKY.a=z.rain?[.32,.34,.37]:[.265,.29,.33];
      SKY.exposure=1.03;SKY.shadowWidth=z.rain?2.45:2.1;
      if(fg)SKY.fog=[fg[0]*1.65,fg[1]*1.65,fg[2]*1.65,fg[3]*.6];
    }else if(sk==='cave'){
      SKY.c=[.015,.015,.025];SKY.a=[.20,.195,.22];SKY.exposure=1.13;SKY.shadowWidth=1.9;
    }else if(sk==='ember'){
      SKY.c=[.38,.25,.19];SKY.a=[.19,.12,.10];SKY.exposure=1.13;SKY.shadowWidth=1.9;
    }else{
      SKY.c=z.fine?[.32,.39,.61]:[.37,.46,.66];
      SKY.a=z.fine?[.12,.135,.17]:[.145,.153,.178];
      SKY.exposure=1.15;SKY.shadowWidth=2.15;
    }
  }
}""")
    return e
