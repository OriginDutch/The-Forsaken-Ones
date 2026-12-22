# Puts Marcel's ChatGPT UI art into the game (22 Dec 2026).
# Pieces are cut from art/ui/*.png by tools/uicut.py, shrunk to the size they are shown at, and embedded as webp.
import os,io,base64,sys
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
sys.path.insert(0,ROOT+'tools');import uicut

def uri(im,w=None,q=82,h=None):
    im=im.copy()
    if w and im.width>w:im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    if h and im.height>h:im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
    b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()

def assets():
    N={'ui_frame':1,'ui_buttons':2,'ui_tabs':2,'ui_title_plate':1,'ui_close':1,'ui_socket':1,'ui_coin':1,'ui_portraits':3,'ui_globes':2,'ui_skill_ring':1,'ui_boss_bar':1,'ui_minimap_frame':1,'ui_sigil':1,'ui_tooltip_bg':1,'ui_divider':1,'ui_controls':6,'ui_slot_icons':10}
    def P(n):
        l=uicut.parts(n);assert len(l)==N[n],(n,len(l),'expected',N[n]);return l
    A={}
    A['frame']=uri(P('ui_frame')[0],566)              # 1133 -> 566 (half)
    A['bg']=uri(Image.open(ROOT+'art/ui/ui_panel_bg.png').convert('RGB'),512,72)
    b=P('ui_buttons');A['btn1']=uri(b[0],578);A['btn2']=uri(b[1],578)   # half
    t=P('ui_tabs');A['tabOn']=uri(t[0],300);A['tabOff']=uri(t[1],300)    # half
    A['plate']=uri(P('ui_title_plate')[0],684)        # half
    A['close']=uri(P('ui_close')[0],96)
    A['socket']=uri(P('ui_socket')[0],128)
    c=Image.open(ROOT+'art/ui/ui_cell.png').convert('RGB');A['cell']=uri(c.crop((300,300,900,900)),128,75)
    A['coin']=uri(P('ui_coin')[0],64)
    A['port']=[uri(p,160) for p in P('ui_portraits')]
    g=P('ui_globes');A['globeL']=uri(g[0],200);A['globeM']=uri(g[1],200)
    A['ring']=uri(P('ui_skill_ring')[0],200)
    A['boss']=uri(P('ui_boss_bar')[0],900)
    A['mapfr']=uri(P('ui_minimap_frame')[0],300)
    s=P('ui_sigil')[0];A['sigil']=uri(s,256);fv=s.resize((64,64),Image.LANCZOS);bb=io.BytesIO();fv.save(bb,'PNG');A['fav']='data:image/png;base64,'+base64.b64encode(bb.getvalue()).decode()
    A['tip']=uri(P('ui_tooltip_bg')[0],432)
    A['div']=uri(P('ui_divider')[0],700)
    k=P('ui_controls');A['chk0']=uri(k[0],64);A['chk1']=uri(k[1],64);A['tg0']=uri(k[4],140);A['tg1']=uri(k[5],140)
    sl=P('ui_slot_icons');boots=Image.new('RGBA',(sl[5].width+sl[6].width+10,max(sl[5].height,sl[6].height)));boots.paste(sl[5],(0,boots.height-sl[5].height));boots.paste(sl[6],(sl[5].width+10,boots.height-sl[6].height))
    order=['weapon','off','head','chest','gloves',None,None,'belt','amulet','ring'];A['slot']={k:uri(sl[i],96,h=96) for i,k in enumerate(order) if k};A['slot']['boots']=uri(boots,96,h=96)
    A['coverW']=uri(Image.open(ROOT+'art/ui/cover_wide.png').convert('RGB'),1600,70)
    A['coverT']=uri(Image.open(ROOT+'art/ui/cover_tall.png').convert('RGB'),1024,70)
    A['death']=uri(Image.open(ROOT+'art/ui/screen_death.png').convert('RGB'),1536,66)
    A['load']=uri(Image.open(ROOT+'art/ui/screen_loading.png').convert('RGB'),1280,60)
    return A

CSS=r"""
/* ---- painted windows ---- */
#hide.ov{background:linear-gradient(#0c090add,#0c090add),var(--u-bg) 0 0/256px!important;background-clip:padding-box!important;border:28px solid #0000!important;border-image:var(--u-frame) 32/28px/4px stretch!important;box-shadow:none!important;filter:drop-shadow(0 12px 30px #000c);padding:0}
#hide.ov header{margin:0 6px;padding:8px 12px!important;border-image:var(--u-plate) 0 20 fill/0 14px stretch;min-height:56px}
#hide.ov header .por{width:48px;height:48px;flex:none;border-radius:50%;filter:drop-shadow(0 2px 4px #000)}
#hide.ov h2{font:700 25px/1.05 "Grenze Gotisch",Georgia,serif!important;color:#e9dcc2;text-shadow:0 2px 3px #000}
#hide.ov #ovx{width:44px;height:44px;min-height:44px!important;background:var(--u-close) center/100% no-repeat!important;border:0!important;color:transparent!important;font-size:0!important}
#hide.ov #ovx:hover{filter:brightness(1.25)}
#gold{display:flex;align-items:center;gap:6px}#gold::before{content:"";width:22px;height:22px;background:var(--u-coin) center/contain no-repeat}
#hide.ov #tabs{border-bottom:0!important;gap:6px;padding:8px 8px 4px;background:var(--u-div) 50% 100%/96% 12px no-repeat}
#hide.ov #tabs button{border:0!important;box-shadow:none!important;border-image:var(--u-tabOff) 0 24 fill/0 12px stretch;color:#a99a86;min-height:42px!important;font:600 17px/1 Grenze,Georgia,serif}
#hide.ov #tabs [aria-selected=true]{border-image-source:var(--u-tabOn);color:#f0e6d2}
#hide.ov .skill{background:#140f10cc!important;border:1px solid #3a2c22;border-radius:3px}
#hide.ov .skill+.skill,#hide.ov .line{border-bottom:0!important;background:var(--u-div) 50% 100%/90% 8px no-repeat}
#enter,#go,#again,#resume,#hide .wide{border:0!important;background:none!important;border-image:var(--u-btn1) 0 24 fill/0 14px stretch!important;color:#e8fff8!important;text-shadow:0 0 8px #86f2d6aa,0 2px 2px #000;font-family:Grenze,Georgia,serif!important;font-weight:700!important;letter-spacing:.02em}
#hide .line>button,#snd,.row .q,#hide .seg button{border:0!important;background:none!important;border-image:var(--u-btn2) 0 24 fill/0 14px stretch!important;color:#e6dac4!important}
#hide .seg [aria-pressed=true]{border-image-source:var(--u-btn1)!important;color:#e8fff8!important}
#enter:hover,#go:hover,#again:hover,#resume:hover,#hide .line>button:hover,#snd:hover{filter:brightness(1.18)}
#hide button:disabled{filter:grayscale(.85) brightness(.75)}
#hide .gem:not(.sk):not(.it){border-color:#0000!important;background:radial-gradient(circle at 50% 38%,color-mix(in srgb,var(--c,#333) 40%,#0000) 0 38%,#0000 60%),var(--u-socket) center/112% no-repeat!important}
#hide .hole:not(.it){background:var(--u-socket) center/112% no-repeat!important;border:0!important;opacity:.85}
#hide .gem.it{border:1px solid #4a3a2a!important;background:var(--u-cell) center/cover!important;box-shadow:inset 0 0 0 1px #000,inset 0 0 10px #000}
#hide .gem.it.hole img{width:70%;height:70%;object-fit:contain;opacity:.32;filter:sepia(.3)}
#sheet{border-image:var(--u-tip) 30 fill/18px stretch!important;background:none!important;border-top:0!important}
.land #sheet{border-left:0!important}
/* ---- HUD ---- */
.act>.ufr{position:absolute;pointer-events:none;z-index:2;max-width:none}
.act.hasRing{border-color:#0000!important;box-shadow:none}
.act>.ring{left:-6.8%;top:-6.8%;width:113.6%}
.act>.glb{left:-14.2%;top:-14.8%;width:128.7%}
#mapfr{position:fixed;pointer-events:none;z-index:1}
#mapfr img{position:absolute;left:-7.7%;top:-21%;width:115.3%}
#rare u{position:relative;height:11px!important;border:0!important;background:#1a1208!important;overflow:visible!important;margin:30px 4px 10px!important}
#rare u>img{position:absolute;left:-4.44%;top:-174.7%;width:108.9%;height:327%;pointer-events:none}
#rlife{background:linear-gradient(#e14b3c,#7a1410)!important}
/* ---- screens ---- */
#start{background:linear-gradient(#0b090a00 40%,#0b090ae8 82%),var(--u-coverW) center 35%/cover!important}
#app:not(.land).touch #start{background:linear-gradient(#0b090a00 45%,#0b090aea 80%),var(--u-coverT) center top/cover!important}
#start .sig{width:96px;height:96px;filter:drop-shadow(0 4px 10px #000)}
#over.dead{background:radial-gradient(ellipse at 50% 45%,#0b090acc,#0b090a66 55%,#0b090a00 80%),var(--u-death) 70% 70%/cover!important}
#paused{background:linear-gradient(#0b090acc,#0b090acc),var(--u-bg) 0 0/256px!important}
#boot{position:fixed;inset:0;z-index:99;background:#070605 var(--u-load) center/cover;display:flex;align-items:flex-end;justify-content:center;padding-bottom:9vh;color:#cfc3ad;font:20px Georgia,serif;text-shadow:0 2px 4px #000}
#boot img{position:absolute;left:50%;top:50%;width:86px;margin:-43px;animation:bootspin 2.4s linear infinite;opacity:.9}
@keyframes bootspin{to{transform:rotate(360deg)}}
"""

def game(r,A):
    vars_=';'.join(f'--u-{k}:url({v})' for k,v in A.items() if isinstance(v,str) and k not in('fav','sigil','ring','globeL','globeM','mapfr','boss'))
    r('</head>','<style>:root{'+vars_+'}'+CSS+'</style><link rel="icon" href="'+A['fav']+'"></head>')
    # a loading screen while the big file comes in (the website version is about 16 MB)
    r('<body>','<body><div id="boot"><img alt="" src="'+A['sigil']+'"><span>Loading</span></div>')
    r('<h1>Untitled exile game</h1>','<img class="sig" alt="" src="'+A['sigil']+'"><h1>Untitled exile game</h1>')
    # death gets its own screen; a win keeps the plain one
    r("live=false;store();mode='over';drop();$('head').textContent='You died';","live=false;store();mode='over';drop();$('over').classList.add('dead');$('head').textContent='You died';")
    r("$('head').textContent='The Abbot is dead';","$('over').classList.remove('dead');$('head').textContent='The Abbot is dead';")
    # empty gear slots show a painted silhouette of what goes there
    r("`<span class=\"gem it hole\">${gico(kindOf(k),'#4d413e')}</span>`","`<span class=\"gem it hole\"><img alt=\"\" src=\"${UI_SLOT[kindOf(k)]}\"></span>`")
    js='const UI_SLOT='+__import__('json').dumps(A['slot'])+',UI_PORT='+__import__('json').dumps(A['port'])+',UI_RING='+__import__('json').dumps(A['ring'])+',UI_GL='+__import__('json').dumps([A['globeL'],A['globeM']])+',UI_MAP='+__import__('json').dumps(A['mapfr'])+',UI_BOSS='+__import__('json').dumps(A['boss'])+';\n'+r"""
(()=>{const fr=(el,src,c)=>{if(!el||el.querySelector(':scope>.ufr'))return;const i=document.createElement('img');i.className='ufr '+c;i.alt='';i.src=src;el.appendChild(i);el.classList.add('hasRing')};
  const deco=()=>{for(const id of['dash','sk0','sk1','sk2','port','bagbtn'])fr($(id),UI_RING,'ring');fr($('flask'),UI_GL[0],'glb');fr($('mflask'),UI_GL[1],'glb');
    const u=document.querySelector('#rare u');if(u&&!u.querySelector('img')){const i=document.createElement('img');i.alt='';i.src=UI_BOSS;u.appendChild(i)}};
  deco();
  const m=document.createElement('div');m.id='mapfr';m.innerHTML='<img alt="" src="'+UI_MAP+'">';$('map').after(m);
  let last='';const sync=()=>{deco();const c=$('map'),on=!c.hidden&&c.offsetWidth>0,k=on?c.offsetLeft+','+c.offsetTop+','+c.offsetWidth+','+c.offsetHeight:'off';if(k===last)return;last=k;m.hidden=!on;if(on)m.style.cssText=`left:${c.offsetLeft}px;top:${c.offsetTop}px;width:${c.offsetWidth}px;height:${c.offsetHeight}px`};setInterval(sync,500);addEventListener('resize',sync);
  const b=$('boot');if(b)setTimeout(()=>{b.style.transition='opacity .5s';b.style.opacity=0;setTimeout(()=>b.remove(),520)},150)})();
"""
    r("window.exile={",js+"window.exile={")
    # the NPC's face in its window
    r("if(t)t.textContent=ovNpc?ovNpc.name.split(',')[0]:r?'Character':'Map device';","if(t)t.textContent=ovNpc?ovNpc.name.split(',')[0]:r?'Character':'Map device';{const h=$('hide').querySelector('header');let p=h.querySelector('.por');const k=ovNpc?ovNpc.k:(r?null:'map_device'),n={npc_trader:0,npc_mystic:1,map_device:2}[k];if(n===undefined){p&&p.remove()}else{if(!p){p=document.createElement('img');p.className='por';p.alt='';h.prepend(p)}p.src=UI_PORT[n]}}")
