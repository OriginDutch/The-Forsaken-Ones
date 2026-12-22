# A5 prototype, experiment build only: the bandit cutthroat on the shared humanoid skeleton (art/blender/cutthroat.py).
# Both use the ghoul's brain and numbers for now; about a third of the plain ghouls outside the crypt are drawn as cutthroats,
# or as barbarian raiders (art/blender/raider.py) in the fjord, the pass and the glacier.
def game(r):
    r("for(const n of['archer','ghoul','archer_drowned','ghoul_drowned','archer_frost','ghoul_frost','archer_ash','ghoul_ash','leaper','ghoul_champion','lurker'])",
      "for(const n of['archer','ghoul','archer_drowned','ghoul_drowned','archer_frost','ghoul_frost','archer_ash','ghoul_ash','leaper','ghoul_champion','lurker','cutthroat','raider'])")
    r("const mk=m.lurk&&K3.lurker?'lurker':", "const mk=m.model&&K3[m.model]?m.model:m.lurk&&K3.lurker?'lurker':")
    r("function wobj(){const z=S.z;S.wo={brk:[],chest:[],shrine:[]};if(z.haven||!L3)return;",
      "function wobj(){const z=S.z;S.wo={brk:[],chest:[],shrine:[]};if(z.haven||!L3)return;if(z.fine&&K3.cutthroat){const nord=/^(fjord|pass|glacier)$/.test(z.biome)&&K3.raider;for(const m of S.mobs)if(m.type==='ghoul'&&!m.rare&&!m.raised&&rnd()<.35)m.model=nord?'raider':'cutthroat'}")
