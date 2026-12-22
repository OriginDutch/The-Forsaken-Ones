# Morning summary, 22 December

Everything from the night, in one place. The full log with times and screenshots is in [NIGHTLOG.md](NIGHTLOG.md). The links are in [LINKS.md](LINKS.md).

## Done

**In the test copy ("Cursed isle preview")**
- A1: UI art in the windows, HUD, start, loading and death screens.
- A2: targeting modes, summon and chain rules, boss camera, edge warnings, taunt.
- A3: backpack and stash.
- A4: seven new skills.
- A7: controller pass.
- A8: phone pass.
- B9–B11: build 0.87 MB smaller, one-command check, README.
- An independent review of A1 and A2, with its findings fixed.

**Drafts for you to judge**
- Story options doc (D18–22): acts, zones, quests, and the hero as your choice of spellcaster, melee or bow.
- Proposals doc: Explorers, guarded chests, rarity ladder, deterministic loot, archetypes, sound list.
- Balance sheet (C17).
- The 7 missing bosses (C12) on the proposals page. The Regent and the Cinder Knight got a second pass.
- Atlas mockup (C13) on the design canvas.

**Experiment copy ("Forsaken Ones experiment")**
- Big zones (E23–24).
- Interactables: breakables, a chest and a shrine (F25).
- Rigged enemies (A5 prototype): a bandit cutthroat and a barbarian raider on the shared humanoid skeleton, and a hound on a new four-legged skeleton.

**Design doc**
- Two suggestions are waiting for you: the hero choice replacing "necromancer", and a summary of the night.

## Half done
- A5/A6, enemy and boss rigs: two humanoids and one beast as a prototype. Bosses aren't started, and the hound's feet slide a little (no IK).
- Interactables: an independent review was done and its 3 bugs fixed (21 of 21 tests pass). Still open: the chest or shrine can land out of reach on very open maps, zaps and novas don't break barrels, the sounds are borrowed, and the chest and shrine use stand-in models (the stash and the obelisk).

## Needs your input
1. **Rigs:** is the two-skeleton approach (humanoid and four-legged) the way to go? Should the cutthroat, raider and hound get numbers of their own instead of the ghoul's and the leaper's?
2. **Big zones:** is this size right, should enemy density drop, and is the load time OK on your phone?
3. **Interactables:** keep them? If yes, which chest name (see the proposals doc)?
4. **Story:** which option, and how many acts?
5. **Proposals doc:** your picks on Explorers, chests, rarity, deterministic loot, archetypes (bow or melee first) and sounds.
6. **Balance:** loot stays at 1.10× at every tier, and a tier-10 ghoul kills you in one hit if you have no gear. Is that intended?
7. **Earlier open choices:**
   - Globes or frames on the flasks.
   - The game's name.
   - L3 cycling targets.
   - Where the targeting setting lives.
   - Stash with 3 tabs or 4.
   - Doom mark as a zone.
   - Plague nova + Wildfire.
   - Whether a left click on an enemy also casts a skill on PC.
   - Backpack cells on a sideways phone.
   - Storing the source PNGs with git LFS.
