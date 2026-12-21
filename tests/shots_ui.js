// Screenshots of every screen, for judging the UI art. node tests/shots_ui.js [pc|phone]
const L=require('./lib3.js');const which=process.argv[2]||'pc';
(async()=>{const dev=which==='pc'?{w:1280,h:720}:{w:390,h:844,touch:1,dpr:2};const{b,p}=await L(dev);const N=n=>`ui_${which}_${n}.png`;
 await p.evaluate(()=>{for(let i=0;i<20;i++){exile.draw(TT+=17)}});await p.screenshot({path:N('1start')});
 await p.evaluate(()=>document.getElementById('go').click());await p.waitForTimeout(600);await p.evaluate(()=>vid(30));await p.screenshot({path:N('2hideout')});
 await p.evaluate(()=>{exile.ovToggle('gems');vid(6)});await p.screenshot({path:N('3gems')});
 await p.evaluate(()=>{exile.ovToggle('gear');vid(6)});await p.screenshot({path:N('4gear')});
 await p.evaluate(()=>{const E=exile;E.ovClose();const d=E.S.z.npcs.find(n=>n.k==='npc_trader');E.S.p.x=d.x;E.S.p.y=d.y+50;vid(5);E.openNpc_(d);vid(6)});await p.screenshot({path:N('5trader')});
 await p.evaluate(()=>{const E=exile;E.ovClose();const d=E.S.z.npcs.find(n=>n.k==='map_device');E.S.p.x=d.x;E.S.p.y=d.y+50;vid(5);E.openNpc_(d);vid(6)});await p.screenshot({path:N('6map')});
 await p.evaluate(()=>{const E=exile;document.getElementById('enter').click();vid(10);E.S.p.x=E.S.z.exit.x;E.S.p.y=E.S.z.exit.y;vid(40);E.T.player.grace=1e9;toPack(k=>k.rare);vid(60,20);return [E.ovl,document.getElementById('hide').hidden,!!E.S.haven,E.mode,document.getElementById('hide').className].join(' ')}).then(x=>console.log('run state',x));await p.screenshot({path:N('7run')});
 await p.evaluate(()=>{const E=exile;E.S.p.life=0;E.S.killer='a test';E.S.dead=.001;vid(240,40)});await p.screenshot({path:N('8death')});
 console.log('errors',p.errs.length,p.errs.slice(0,3).join(' | '));await b.close()})();
