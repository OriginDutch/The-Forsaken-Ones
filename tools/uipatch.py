# Menus as windows over the running world (decided 21 Dec 2026).
# - The old full-screen hideout menu becomes a docked window; the world keeps running behind it and the player keeps their place.
# - NPC windows (map, trader) dock left; the character windows (gems, gear, passives) dock right. Phone: a bottom sheet.
# - NPCs are the doors; clicking or tapping one walks you there. The map device opens a portal in the world that you walk into.
# - I / G / P open gear, gems and passives anywhere, also during a run. Escape or the X closes. On a phone a run pauses while a sheet is open.
CSS = """<style>
#hide.ov[hidden]{display:none!important}
#hide.ov{position:fixed!important;display:flex!important;flex-direction:column;z-index:20;background:#120d0ef5;border:1px solid #6b5232;box-shadow:0 10px 40px #000a,inset 0 0 0 3px #120e0c,inset 0 0 0 4px #3b2d22;touch-action:auto}
#hide.ov header{display:flex;align-items:center;gap:12px;padding:12px 14px 6px}
#hide.ov h2{font-size:26px!important;flex:1}
#hide.ov #ovx{min-height:44px!important;width:44px;padding:0!important;font-size:20px!important;background:#1f1816;color:#cdbb9c;border:1px solid #3b2d22;border-radius:6px}
#hide.ov #tab{padding:12px 14px 16px!important;max-width:none!important;grid-template-columns:minmax(0,1fr)!important;display:block!important}
#hide.ov #sheet{position:static!important;width:auto!important;max-height:45%;overflow:auto;border-left:0!important;border-top:2px solid #4a3a37!important}
#hide.ov footer{grid-column:auto!important;flex-direction:column!important;align-items:stretch!important;gap:6px!important;padding:10px 14px 12px!important;text-align:center!important}
#hide.ov footer>div{flex:none!important}
#hide.ov #walk,#hide.ov [data-turn]{display:none!important}
#hide.ov:not(.tmap) #enter{display:none!important}
#hide.ov.side-r #tabs [data-t=map],#hide.ov.side-r #tabs [data-t=vendor]{display:none!important}
#hide.ov.side-r #tabs{grid-template-columns:repeat(3,minmax(0,1fr))!important}
#hide.ov.side-l #tabs{display:none!important}
#hide.ov #padhint{display:none}
#hide.ov #msg{position:static!important;transform:none!important;inset:auto!important;margin:0 14px!important;width:auto!important}
#hide.ov #msg:empty{display:none}
body.pad #hide.ov #padhint{display:block;font-size:13px}
#hide.ov{top:16px!important;bottom:16px!important;width:min(560px,44%);border-radius:8px}
#hide.ov.side-l{left:16px!important;right:auto!important}
#hide.ov.side-r{right:16px!important;left:auto!important}
.land #hide.ov{top:0!important;bottom:0!important;width:min(470px,58%);border-radius:0;border-top:0;border-bottom:0}
.land #hide.ov.side-l{left:0!important;top:44px!important}.land #hide.ov.side-r{right:0!important}
.land #hide.ov header{padding:6px 10px 2px!important}.land #hide.ov h2{font-size:21px!important}
.land #hide.ov #tabs{grid-column:auto!important;grid-row:auto!important;display:grid!important;border-right:0!important;border-bottom:2px solid #3a2e2b!important}
.land #hide.ov.side-l #tabs{display:none!important}
.land #hide.ov #tabs button{min-height:44px!important;border:0!important}
.land #hide.ov footer{padding:6px 10px 8px!important}
.touch:not(.land) #hide.ov{left:0!important;right:0!important;bottom:0!important;top:auto!important;width:auto;height:74%;border-radius:14px 14px 0 0;border-bottom:0}
.touch:not(.land) #hide.ov header::before{content:"";position:absolute;left:50%;top:6px;width:44px;height:4px;margin-left:-22px;border-radius:2px;background:#4a3d3a}
#bagbtn{position:fixed;z-index:2;right:14px;width:54px;height:54px;border-radius:50%;padding:0;background:#1c1618d9;border:2px solid #86f2d6aa;display:grid;place-items:center;color:var(--bone)}
#bagbtn svg{width:56%;fill:none;stroke:#e9ddc8;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
</style></head>"""

JS = r"""
let ovl=false,ovNpc=null,tapD=null;
const RIGHT_T=['gems','gear','passives'];
function ovOpen(){ovl=true;const h=$('hide');if(!S.haven&&!RIGHT_T.includes(tab))tab='gems';const r=!ovNpc&&RIGHT_T.includes(tab);h.classList.add('ov');h.classList.toggle('side-r',r);h.classList.toggle('side-l',!r);h.classList.toggle('tmap',tab==='map');
  const t=h.querySelector('h2');if(t)t.textContent=ovNpc?ovNpc.name.split(',')[0]:r?'Character':'Map device';
TALK.hidden=true;$('bagbtn').hidden=true;document.body.classList.toggle('pad',using==='pad')}
function ovClose(){if(!ovl)return;ovl=false;ovNpc=null;pick=pickI=null;const h=$('hide');h.hidden=true;$('sheet').hidden=true;h.classList.remove('picked','ov');TALK.hidden=true;if(mode==='play'){$('bagbtn').hidden=false}}
function ovToggle(t){if(mode!=='play'||S.dead)return;if(ovl&&tab===t&&RIGHT_T.includes(t))return ovClose();ovNpc=null;tab=t;pick=pickI=null;hideout()}
function openMapPortal(){const d=S.z.npcs&&S.z.npcs.find(n=>n.k==='map_device');if(!d)return;const p=S.p,O=[[130,50],[-130,50],[130,-20],[-130,-20],[0,140]];let q=null;for(const[ox,oy]of O){const x=d.x+ox,y=d.y+oy;if(!solid(x,y+12)&&Math.hypot(x-p.x,y-p.y)>80){q={x,y};break}}S.z.exit=q||{x:d.x+130,y:d.y+50};ovClose();snd.wake&&snd.wake();S.say={t:2.5,c:'#86f2d6',s:'The portal is open. Walk in.'}}
function enterPortal(){S.z.exit={x:-1e5,y:-1e5};ovClose();TALK.hidden=true;audio();if(!V.run)openRun();else if(live)back();else enterZone()}
(()=>{const h=$('hide').querySelector('header');if(h&&!$('ovx')){const b=document.createElement('button');b.id='ovx';b.setAttribute('aria-label','Close');b.textContent='\u2715';b.onclick=e=>{e.stopPropagation();ovClose()};h.appendChild(b)}
  const g=document.createElement('button');g.id='bagbtn';g.className='act';g.setAttribute('aria-label','Character: gear, gems and passives');g.innerHTML='<svg viewBox="0 0 24 24"><path d="M6 8h12l-1 12H7z"/><path d="M9 8a3 3 0 0 1 6 0"/></svg>';g.onclick=e=>{e.stopPropagation();ovToggle(RIGHT_T.includes(tab)?tab:'gems')};document.body.appendChild(g);g.hidden=true;
  const place=()=>{const p=$('port').getBoundingClientRect();g.style.top=(p.bottom?p.bottom+10:250)+'px'};addEventListener('resize',place);setTimeout(place,500);setInterval(()=>{if(!S||!S.haven||mode!=='play')TALK.hidden=true;if(mode==='play'&&!ovl){g.hidden=false;place()}else g.hidden=true},250)})();
addEventListener('pointerdown',e=>{tapD={x:e.clientX,y:e.clientY,t:performance.now(),id:e.pointerId}},true);
addEventListener('pointerup',e=>{if(!S||!S.haven||mode!=='play'||ovl||e.target!==cv||!tapD||e.pointerId!==tapD.id)return;if(performance.now()-tapD.t>350||Math.hypot(e.clientX-tapD.x,e.clientY-tapD.y)>12)return;
  const[x,y]=floorAt(...loc(e),0);let b=null,bd=60;for(const n of S.z.npcs){const d=Math.hypot(n.x-x,n.y-y);if(d<bd){bd=d;b=n}}if(b){S.goNpc=b}},true);
"""

def game(r):
    r('</head>', CSS)
    # the menu is a window, not a state
    r("function hideout(t=''){mode='hide';drop();aimer.id=null;", "function hideout(t=''){if(!S||S.dead||mode==='over'||mode==='start')toHaven();ovOpen();drop();aimer.id=null;")
    r("size();if(mode==='hide')hideout()};", "size();if(ovl)hideout()};")
    r("$('enter').textContent=V.run?'Back through the portal':'Open the map';","$('enter').textContent=S.haven?(V.run?'Open a portal back':'Open a portal'):(V.run?'Back through the portal':'Open the map');")
    # the map device opens a portal in the world
    r("$('enter').onclick=()=>{TALK.hidden=true;audio();", "$('enter').onclick=()=>{TALK.hidden=true;audio();if(S&&S.haven){openMapPortal();return}")
    r("if(S.rare.life<=0)return V.run.zone>2?winRun():nextZone();", "if(S.haven)return enterPortal();if(S.rare.life<=0)return V.run.zone>2?winRun():nextZone();")
    r("function goHome(){if(S.haven){TALK.hidden=true;hideout();return}", "function goHome(){if(S.haven){TALK.hidden=true;ovNpc=null;tab='map';hideout();return}")
    # NPCs are the doors; walking away closes their window; tap or click one to walk there
    r("function openNpc(n){TALK.hidden=true;tab=n.tab;hideout(n.name)}", "function openNpc(n){TALK.hidden=true;S.goNpc=null;tab=n.tab;ovNpc=n;pick=pickI=null;hideout()}")
    r("function havenTick(){const p=S.p;", "function havenTick(){const p=S.p;if(ovl&&ovNpc&&Math.hypot(ovNpc.x-p.x,ovNpc.y-p.y)>200)ovClose();")
    r("S.near=b;TALK.hidden=!b||mode!=='play';", "S.near=b;TALK.hidden=!b||mode!=='play'||ovl;")
    r("function wish(){if(bot)return bot;const[x,y]=wish0();return steer(turnIn(x,y))}",
      "function wish(){if(bot)return bot;const[x,y]=wish0();if((x||y)&&S.goNpc)S.goNpc=null;const n=S.goNpc;if(n&&S.haven){const dx=n.x-S.p.x,dy=n.y+30-S.p.y,d=Math.hypot(dx,dy);if(d<64){openNpc(n);return[0,0]}return steer([dx/d,dy/d])}return steer(turnIn(x,y))}")
    # keys: Escape closes first; I / G / P open the character window
    r("if(e.code==='Escape'||e.code==='KeyP')mode==='play'?pause():mode==='paused'&&resume();",
      "if(e.code==='Escape'){if(ovl)ovClose();else mode==='play'?pause():mode==='paused'&&resume()}{const t_={KeyI:'gear',KeyG:'gems',KeyP:'passives'}[e.code];if(t_&&(mode==='play'||mode==='paused')){if(mode==='paused')resume();ovToggle(t_)}}")
    # controller: the window takes the pad while it is open; B closes; B in the world opens the character window or talks
    r("if(mode==='play'){const d=[(down[15]?1:0)", "if(mode==='play'&&!ovl){const d=[(down[15]?1:0)")
    r("if(hit(8))portal();if(hit(9))pause();", "if(hit(8))portal();if(hit(9))pause();if(hit(1)){if(S.haven&&S.near)openNpc(S.near);else ovToggle(RIGHT_T.includes(tab)?tab:'gems')}")
    r("else if(using==='pad'){if(aimer.id==='pad')aimer.id=null;menuPad(now,hit,down,L,A_)}", "else if(using==='pad'||ovl){if(aimer.id==='pad')aimer.id=null;menuPad(now,hit,down,L,A_)}")
    r("if(p.id==='hide'){const T_=['map','gems','gear','passives','vendor'],i=T_.indexOf(tab);if(hit(4)||hit(5)){const b=$('tabs').children[(i+(hit(5)?1:4))%5];b.click();light(b);return}if(hit(9))return $('enter').click()}",
      "if(p.id==='hide'){const T_=[...$('tabs').children].filter(b=>b.offsetWidth),i=T_.findIndex(b=>b.dataset.t===tab),n=T_.length;if(n>1&&(hit(4)||hit(5))){const b=T_[(i+(hit(5)?1:n-1))%n];b.click();light(b);return}if(hit(9)&&$('enter').offsetWidth)return $('enter').click()}")
    r("else if(p.id==='paused')$('resume').click();return}", "else if(p.id==='paused')$('resume').click();else if(p.id==='hide')ovClose();return}")
    # a phone pauses a run while a sheet covers the screen; the hideout and the PC keep running
    r("if(mode==='play'){acc+=dt;", "if(mode==='play'&&!(ovl&&!S.haven&&coarse)){acc+=dt;")
    # the new code goes in right before the game's exports
    r("window.exile={", JS + "\nwindow.exile={ovOpen,ovClose,ovToggle,openMapPortal,enterPortal,openNpc_:n=>openNpc(n),get ovl(){return ovl},get tab_(){return tab},")
