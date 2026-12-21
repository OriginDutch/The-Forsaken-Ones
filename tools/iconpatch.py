import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
# painted icons for skills, support gems and phone buttons (step 1 art swap)
import io,base64,os
from PIL import Image
D=ROOT+'art/skills/'
SK=['bolt','spear','arc','bomb','spikes','storm','raise','cage','mark','nova','siphon','wail','colossus','totem','armor']
SUP=['fork','chain','echo','volley','burst','heavy','haste','burn','chill','leech','thrift','mleech','wide','pull','linger','pierce']
HUD=['dash','life','mana','portal','pause','skill_empty']
def w(f,px):
    im=Image.open(D+f).convert('RGBA').resize((px,px),Image.LANCZOS);b=io.BytesIO();im.save(b,'WEBP',quality=82,method=6)
    return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def icons():
    ic={}
    for k in SK:
        if os.path.exists(D+k+'.png'): ic[k]=w(k+'.png',112)
    for k in SUP:
        if os.path.exists(D+'sup_'+k+'.png'): ic[k]=w('sup_'+k+'.png',112)
    for k in HUD: ic['hud_'+k]=w('hud_'+k+'.png',128)
    return ic
def game(r):
    r("const ico=id=>`<svg viewBox=\"0 0 24 24\" style=\"stroke:${info(id).col}\"><path d=\"${GL[id]}\"/></svg>`;",
      "const pic=v=>`<svg viewBox=\"0 0 24 24\" class=\"pic\"><image href=\"${v}\" x=\"0\" y=\"0\" width=\"24\" height=\"24\" preserveAspectRatio=\"xMidYMid slice\"/></svg>`;\n"
      "const ico=id=>ART.ic&&ART.ic[id]?pic(ART.ic[id]):`<svg viewBox=\"0 0 24 24\" style=\"stroke:${info(id).col}\"><path d=\"${GL[id]}\"/></svg>`;\n"
      ";(()=>{const H={dash:'dash',flask:'life',mflask:'mana',port:'portal',pause:'pause'};for(const k in H){const b=document.getElementById(k),v=ART.ic&&ART.ic['hud_'+H[k]];if(!b||!v)continue;const g=b.querySelector('svg');if(g)g.outerHTML=pic(v);b.classList.add('hasPic')}})();")
    r("</head>","""<style>
svg.pic{fill:initial!important;stroke:none!important}
.act svg.pic{position:absolute;inset:-2px;width:calc(100% + 4px)!important;height:calc(100% + 4px);margin:0!important;border-radius:50%;clip-path:circle(50%);pointer-events:none}
.act.hasPic{border-color:transparent!important;background:#0000!important}
#sk0,#sk1,#sk2{border-width:3px}
#sk0 b,#sk1 b,#sk2 b{z-index:1;font-weight:700;text-shadow:0 0 4px #000,0 0 4px #000,0 1px 2px #000}
#flask.hasPic::after,#mflask.hasPic::after{content:'';position:absolute;inset:6px;border-radius:50%;pointer-events:none;background:linear-gradient(0deg,#0000 var(--f,100%),#000b 0)}
#flask b,#mflask b{z-index:1}
#pause svg.pic{width:100%;height:100%}#pause.hasPic{background:#0000;border:0}
.gem svg.pic{width:100%!important;height:100%;border-radius:4px}
</style></head>""")
