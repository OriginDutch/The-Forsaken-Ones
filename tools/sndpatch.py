import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
# wires the recorded sounds into the game (called from build3.py with r and s)
import json,glob,os,base64,re
def apply(r,get,set_):

    end="end:()=>sfx('e',.35,1.1,120,28,.2,400)};"
    r("const snd={cast:","const snd0={cast:")
    a=open(ROOT+'src/audio3.js').read()+"\nsetInterval(()=>{try{sfxTick()}catch{}},200);window.SFXT={SFX,snd,audio:()=>audio(),ac:()=>ac};document.addEventListener('click',e=>{if(e.target.closest?.('button'))snd.click()},true);\n"
    r(end,end+"\n"+a)
    r("ac??=new(window.AudioContext||window.webkitAudioContext)();ac.resume();","ac??=new(window.AudioContext||window.webkitAudioContext)();ac.resume();SFX.load();")
    r("burst('node',b.x,b.y-6,sp,20);snd.tick()","burst('node',b.x,b.y-6,sp,20);snd.tick(sp,b.x,b.y)")
    r("hitMob(t,a.sp.dmg*a.m,q,a.sp.push,a.sp,0,true);snd.tick()","hitMob(t,a.sp.dmg*a.m,q,a.sp.push,a.sp,0,true);snd.tick(a.sp,t.x,t.y)")
    r("big&&m>.7?snd.nova():snd.boom();","snd.blast(x,y,big&&m>.7);")
    r("snd.die();loot(m);","snd.die(m);loot(m);")
    r("S.shake=9;S.stop=.07;snd.nova()}","S.shake=9;S.stop=.07;snd.burst(m)}")
    r("S.shake=14;S.stop=.12;snd.nova();","S.shake=14;S.stop=.12;snd.rareDie(m);")
    r("drop();snd.nova();","drop();snd.win();")
    r("k.delay=T.wake.delay;snd.wake();","k.delay=T.wake.delay;snd.wakePack(k);")
    r("p.port=3;snd.wake()","p.port=3;snd.portal()")
    r("p.brew=T.flask.time;snd.sip()","p.brew=T.flask.time;snd.mflask()")
    r("p.heal=T.flask.time;snd.sip()","p.heal=T.flask.time;snd.flask()")
    r("if(c.up<=0)snd.dash();return}","if(c.up<=0)snd.charge(m);return}")
    r("S.say={t:2.4,c:'#ff8a5c',s:'All candles lit'};S.shake=12;snd.slam()","S.say={t:2.4,c:'#ff8a5c',s:'All candles lit'};S.shake=12;snd.rage()")
    r("if(s.t<=0){s.done=1;S.shake=12;snd.slam();","if(s.t<=0){s.done=1;S.shake=12;snd.land(s);")
    r("if(k==='slam'){const a=Math.atan2(p.y-m.y,p.x-m.x),l=Math.min(d,90);","if(k==='slam'){snd.taunt(m);const a=Math.atan2(p.y-m.y,p.x-m.x),l=Math.min(d,90);")
    r("who:'an archer'});snd.bow();","who:'an archer'});snd.bow(m);")
    r("m.wind=K.aim;m.windMax=K.aim;","m.wind=K.aim;m.windMax=K.aim;snd.draw(m);")
    r("m.from=[m.x,m.y];snd.leap()","m.from=[m.x,m.y];snd.leap(m)")
    r("if(m.air<=0){m.air=0;m.rest=.8;","if(m.air<=0){m.air=0;m.rest=.8;snd.thud(m);")
    r("if(m.wind<=0){m.wind=0;m.rest=G.recover;","if(m.wind<=0){m.wind=0;m.rest=G.recover;snd.claw(m);")
    r("function drop_(m,o,g){fall(m,{...o,g,t:g>3?-.5:0});tink(g)}","function drop_(m,o,g){fall(m,{...o,g,t:g>3?-.5:0});tink(g,o)}")
    r("let tinkT=0;function tink(g){if(g>3){S.shake=Math.max(S.shake,g>4?14:7);rumble(pad.g,g>4?420:200,g>4?1:.7)}","let tinkT=0;function tink(g,o){if(g>3){S.shake=Math.max(S.shake,g>4?14:7);rumble(pad.g,g>4?420:200,g>4?1:.7)}if(snd.tink(g,o)){if(g===5)S.stop=.22;return}")
    r("take(d,r);snd.gem();","take(d,r);snd.take();")
    r("r.gems.push({u:0,...d.gem});snd.gem();","r.gems.push({u:0,...d.gem});snd.take();")
    r("V.gems=V.gems.filter(x=>!l.includes(x));q.l++;snd.gem();","V.gems=V.gems.filter(x=>!l.includes(x));q.l++;snd.lvl();")
    r("if(q.l>9||V.gold<c)return;V.gold-=c;q.l++;snd.coin();","if(q.l>9||V.gold<c)return;V.gold-=c;q.l++;snd.lvl();")
def bank():
    b={}
    for f in sorted(glob.glob(ROOT+'assets/sounds/*.ogg')):
        k=re.sub(r'_\d+$','',os.path.basename(f)[:-4]); b.setdefault(k,[]).append(base64.b64encode(open(f,'rb').read()).decode())
    return '<script>const SBANK='+json.dumps(b,separators=(',',':'))+'</script>\n'
