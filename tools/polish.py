# A7 controller pass and A8 phone pass (22 Dec 2026).
def game(r):
    # the controller reaches the inventory panel next to the trader and the stash
    r("function menuPad(now,hit,down,L,A_){const p=panel();if(!p)return;const all=spots(p);",
      "function menuPad(now,hit,down,L,A_){const p=panel();if(!p)return;const all=p.id==='hide'&&!CP.hidden?[...spots(p),...spots(CP)]:spots(p);")
    # B puts down whatever item or gem you picked, in every window
    r("if(hit(1)){if(p.id==='hide'&&(tab==='gems'&&pick||tab==='gear'&&pickI)){const k=tab==='gear'?pickI:pick;",
      "if(hit(1)){if(p.id==='hide'&&orbSel){orbSel=null;hideout();return}if(p.id==='hide'&&(pick||pickI)){const k=pickI||pick;")
    r("light(spots(p).find(b=>b.dataset.u===String(k)))}", "light([...spots(p),...(CP.hidden?[]:spots(CP))].find(b=>b.dataset.u===String(k)))}")
    # LB / RB switch the stash tabs (and the phone switch at Odo and the stash)
    r("if(p.id==='hide'){const T_=[...$('tabs').children].filter(b=>b.offsetWidth),",
      "if(p.id==='hide'&&(hit(4)||hit(5))){const sw=[...$('tab').querySelectorAll('[data-do=\"stab\"],[data-do=\"pinv\"]')];if(sw.length>1){const i=Math.max(0,sw.findIndex(b=>b.getAttribute('aria-pressed')==='true')),b=sw[(i+(hit(5)?1:sw.length-1))%sw.length];b.click();light($('tab').querySelector(`[data-do=\"${b.dataset.do}\"][aria-pressed=\"true\"]`)||b);return}}\n  if(p.id==='hide'){const T_=[...$('tabs').children].filter(b=>b.offsetWidth),")
    # a picked item's details open next to it: the controller jumps there, also from the inventory panel
    r("if(hit(0)){const b=lit,open=b.dataset.do==='pick'||b.dataset.do==='ipick';b.click();", "if(hit(0)){const b=lit,open=b.dataset.do==='pick'||b.dataset.do==='ipick';b.click();if(open&&b.closest('#cpan')&&!$('sheet').hidden){light($('sheet').querySelector('button:not([disabled])')||lit);return}")
