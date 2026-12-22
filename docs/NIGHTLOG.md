# Night log, 22 Dec 2026

Marcel is asleep until about 06:45. Queue (decided work gets built in the test copy; everything else is prep or experiment for him to judge):
A1 UI art · A2 systems · A3 inventory · A4 skills · A5 enemies · A6 bosses · A7 controller · A8 phone
B9 speed · B10 tests · B11 repo tidy
C12 7 bosses · C13 atlas mockup · C14 backlog proposals · C15 archetypes · C16 sounds · C17 balance sheet
D18-22 storyline (hero is the player's choice: caster, melee or bow; 8-10 acts; two tones) · E23-24 big zone experiment · F25 interactables experiment

## Log
- 00:16 started. A1: UI art into windows, HUD, start, loading, death.
- 00:35 **A1 done** (test copy updated, commit below). Cut 45 pieces from the 27 sheets (`tools/uicut.py`), embedded as webp (`tools/uiart.py`, +0.7 MB).
  - Windows: panel background, bronze frame (9-slice), title plate, painted tabs (teal underline = active), primary/secondary buttons, bone close button, coin by gold, divider lines, sockets for gems, cell + painted silhouettes for empty gear slots, tooltip plate for the item sheet.
  - NPC faces in window headers: Odo (trader), Sister Vey (gem cutter), map device. Brann, Ilse and the Mourner have no portrait art yet.
  - HUD: skill ring on all round buttons, the red/blue globe frames on the two flask buttons, minimap frame, boss bar frame on the rare/boss life bar.
  - Screens: cover art on the start screen (wide on PC and sideways phone, tall on upright phone) with the sigil above the title, death art on "You died" (a win keeps the plain screen), panel background on pause, loading screen while the 16 MB file comes in, sigil as tab icon.
  - Bugs found on the way: a closed window stayed visible (my CSS beat `hidden`); "Talk to Odo" followed you into the run. Both fixed, s7 now checks what is really visible (34 checks).
  - **For you to judge:** I put the globe frames on the flask buttons, not as big Diablo-style life/mana globes. Real globes would move the life/mana bars into the bottom corners, which is a layout change, so that's your call. Region emblems, rarity bars, frame_key and the checkbox/toggle set are cut and ready but have no place yet (atlas, items, settings).
  - Title still says "Untitled exile game". Is the game called The Forsaken Ones now? Not changing it without you.
  - Screenshots: `docs/night/a1_*.jpg`.
- 00:50 **A2 (Step 2, systems) done**, test copy updated. `tools/systems.py`, test `tests/s8_systems.js` (21 checks), s6 errors 0, s7 34/34.
  - Targeting modes: Smart (Doom-marked > priority enemies > nearest; an enemy whose shield faces you is skipped while anything else is in range), Nearest, Manual focus. The mode button sits next to Sound in the pause screen and is remembered.
  - Tap or click an enemy to focus it; a teal ring on the ground marks it. Your pick wins as long as it can be hit; in Manual the auto skill fires only at your pick. Killing it clears the focus.
  - Hooks are ready for what comes later: `m.doomT` (Doom mark), `m.prio` (bell-ringer, wisp mother, open furnace), `m.lid` (coffin guard's facing).
  - Summoned enemies (raised by rares now, crawlers/wisps later) give nothing: they already gave no loot, but they still filled flasks, gave life on kill, Shroud stacks and burst chains. Fixed.
  - Boss camera: zooms out 15% while a boss is awake within 700, eases back afterwards.
  - Edge warnings: a boss or rare slam or charge that starts off-screen shows a pulsing red arrow on that edge of the screen.
  - Taunt: a minion with `taunt` pulls normal and magic melee enemies within 260 (they walk to it and hit it instead of you); rares and bosses ignore it. Archers and leapers still aim at you, since they have their own aim code. That gets done when the Bone colossus (the first taunter) is built.
  - Projectiles already stop at the first enemy they touch and lobbed skills already fly over, so no change was needed there.
  - **My choices, for you to check:** L3 cycles targets on a controller (the only free button). The targeting setting lives in the pause screen, because there's no settings window yet.
- 01:05 **A3 (Step 3, items and inventory) built**, test `tests/s9_inventory.js` (55 checks, PC and phone), s6/s7/s8 green. `tools/inventory.py`.
  - The "Gear" tab is now **Inventory**: paper doll, a 12×5 backpack with real item sizes (weapon 1×3, body armour 2×3, helmet/gloves/boots/offhand 2×2, belt 2×1, rings/amulets 1×1), currency, and what you carry but haven't banked yet.
  - Loot you bank lands in the backpack; what doesn't fit goes to the stash (the message says how many). Wearing an item takes it out of the bag, and the old one goes back into the bag.
  - The **stash** is the chest in the hideout (it already stood there), now a door like the NPCs: tabs Items / Gems / Currency, a sort button (by value or by slot), "sell normal and magic". Item details in the hideout get "To the stash" / "To your backpack".
  - **Odo sells gear only**: 6 items (2 rares), priced at 6× what he pays you, reroll for gold, free restock on a boss kill. You sell by picking an item in your backpack. On PC your inventory opens on the right while Odo is open on the left; on phone his window has an "Odo / Your inventory" switch.
  - **Sister Vey**: her window is the Gems window with her gem shop on top. Levelling, sockets and skill slots only work at her ("Sister Vey levels gems" elsewhere). NPC windows now always dock left, even hers.
  - **Orbs from the inventory**: pick the orb, then the item. Pick the orb again to stop.
  - **Loot filter** is now a button in the pause screen, next to Sound and Targeting.
  - Old saves migrate: everything not worn starts in the stash. A broken save (overlapping bag items) gets fixed on load.
  - Painted slot silhouettes are the item icons for now (no item art yet).
  - **For you to check:** the doc said a stash with **4 tabs**; your later decision said items, gems and currency, so I made 3. Selling still works anywhere you can see the item, not only at Odo (unchanged from before).
- 01:12 **Independent review of A1 + A2** (a separate agent that got only the code, the decisions and the screenshots). 12 points. Fixed:
  - The ring now marks the **current target** (soft white), and your own pick gets a brighter gold ring. It was only on a manual pick, and teal like Ghostflame, so it was hard to see.
  - **Echo** used plain "nearest"; it now follows the targeting mode (Doom, priority, focus, Manual).
  - **Summoned enemies** still spread burning on death and left a corpse that could be raised again (endless chains). Both fixed.
  - **Edge arrows**: only for threats that can actually reach you (charges coming your way, Abbot/rare embers flying at you), merged per direction (16 directions), no blur (cheaper on phone), and kept clear of the HUD corners.
  - **Picking an enemy** by tap/click now works in screen space, so it also works on slopes and high ground. A tap no longer wakes a pack behind a wall.
  - A taunting minion now has its own hit points (minion "life" was a lifetime timer).
  - The minimap frame only moves when the map does (it rewrote its style every 300 ms). Frames get re-added to buttons that appear later. Art that was embedded twice is now embedded once.
  - The art cutter now checks the number of parts on every sheet, so a stray speck can't silently shift the pieces.
  - On a sideways phone, the left window now starts below the life and mana bars.
  - **Not fixed, for A4:** archers and leapers don't honour taunt yet. Your rule says normal and magic enemies, so they should; it needs their shots to be able to hit minions and gets built with the Bone colossus (the first taunter).
  - **Your call (1):** on PC, a left click casts a skill, so clicking an enemy to focus it also casts. Options: Shift+click to focus, middle click to focus, or keep it as is (focus and cast with one click). Manual mode on keyboard has no other way to pick.
  - Noted, not changed: the 57 MB of source PNGs in `art/ui` make the repo heavy (Git LFS would help; your call when you set up hosting).
- 01:20 **A4 batch 1: four new skills** (no new models needed), `tools/skills.py`, test `tests/s10_skills.js` (21 checks), s6 and s8 green. They drop, sell at Sister Vey and come with new skill slots like the old specials. All rules are from the proposals page.
  - **Doom mark** (18 mana): a red curse on the ground for 6 s, radius 90. Anything standing in it is marked (lingers 1 s after leaving), takes 20% more damage (bosses too) and is the first auto target. Echo makes it last 50% longer; Wide blast makes it bigger; Haste/Thrift make it cheaper; every other support does nothing and costs nothing.
  - **Bone cage** (30 mana): a ring of bone bars, radius 80, 3 s. Normal and magic enemies inside can't get out and take 8 a second while pushing against the bars; rares are slowed by half; bosses only take the damage; you walk in and out freely. Undertow drags enemies in first; Echo gives a second, smaller cage 1 s later; Wildfire/Frostbite burn or chill. Fork/Chain/Volley/Corpse burst: no effect, no cost.
  - **Plague nova** (30 mana): a green ring around you, radius 90, no first hit. Poison 8 a second per stack for 4 s, up to 5 stacks, ticking twice a second. Wide blast makes it bigger with no penalty (watch: if it melts everything, the base goes to 7). Echo: a second ring 0.5 s later.
  - **Banshee wail** (28 mana): a 90° cone, range 200, 30 damage. Everything is shoved back 40; normal enemies flee for 0.8 s; rares and bosses flinch 0.3 s. Undertow pulls instead (no fear); Heavy hand: more damage, shorter fear; Echo: a second wail 0.6 s later.
  - **My reading, for you to check:** "Curses an area" for Doom mark I built as a zone that marks whatever stands in it, not a one-time stamp. Plague nova with Wildfire still poisons and also burns; the proposal says "burn instead of poison", so that's a small difference to settle.
  - Screenshot: `docs/night/a4_skills_batch1.jpg`.
- 01:30 **A4 batch 2: Soul siphon, Tombstone, Bone colossus**, test `tests/s11_skills2.js` (24 checks), s6/s8/s9/s10 green. With these, all 7 planned skills are in.
  - **Soul siphon** (auto): a red thread, 7 per tick, 4 ticks a second, range 260. It builds up +10% a second on one target (max +60%) and resets when it switches. It heals 20% of the damage, capped at 6 life a second (with Leech, the higher cap). Chain: the thread jumps on at 60%; Fork: a second thread at 45%; Volley: 2 more at 50%; Haste: faster ticks; Echo/Wide/Undertow: no effect.
  - **Tombstone** (30 mana × your auto skill's support prices): planted towards the enemies, fires your auto skill with its supports at 45% damage for 8 s. One at a time; cast again to move it. Nine-Wick doesn't apply.
  - **Bone colossus** (60 mana): one big bone golem with 3× your life, a heavy slam every 1.6 s (45, radius 60), half damage taken while slamming. It taunts normal and magic enemies within 150 (bosses ignore it). It stays until it dies, and comes back with you to the next zone, a new map and the hideout. Casting again heals it. Its body stops enemy arrows and spit (not the Abbot's).
  - **Taunt now also works on archers and leapers** (the review point I'd postponed): archers aim at the colossus, leapers pounce on it.
  - **Stand-in model:** the colossus is a big ghostly version of the bone servant until it gets its own model (the plan says it needs one). The tombstone uses the existing grave model.
  - **Not done from the proposals:** "Rares split their attention" for the colossus (rares now simply ignore taunt), and "shown greyed out in the socket" for supports that do nothing on a skill. Both are small, noted for later.
  - Screenshot: `docs/night/a4_skills_batch2.png`.
- 01:39 **A5 and A6 (enemy and boss rigs) not started, on purpose.** The 53 concept models are static and were built in posed stances for the art (crouched grave robber, charging cultists), all on one root joint. A quick auto-rig on top of those poses would give stiff, sliding animation, below your bar of smooth animation with planted feet. Doing it properly means rebuilding each family (humans, beasts, demons, crawlers) in a neutral pose on a real skeleton, like the ghoul and archer were. **Proposal for the morning:** one shared humanoid skeleton and one quadruped skeleton, rebuild the plain enemies on those first (they then reuse the ghoul/archer behaviour), gimmick enemies after. Your call on the approach.
- 01:39 **A7 controller pass** (`tools/polish.py`, test `tests/s12_pad.js`, 10 checks): the controller now reaches the inventory panel next to Odo and the stash; A on a backpack item opens its details and jumps there; B puts down whatever you picked (item, gem or orb) in every window, and closes the window when nothing is picked; LB/RB switch the stash tabs (and the Odo/inventory switch on phone); targeting and loot filter are reachable in the pause screen.
- 01:39 **A8 phone pass** (`tests/audit_phone.js` checks every window on a sideways and an upright phone for text under 13 px and buttons under 44 px): only the character tabs were too small (40 px), now 44. **Note:** on a sideways phone a backpack cell is about 36 px wide; that's the "decide the phone inventory layout after trying it" point from your decisions.
- 01:41 **B9–B11.** `tools/check.sh` builds, makes the test copy and runs every test in one go; README updated (patch layers, tests, how the build guards itself). **Size:** the game was 16.4 MB, of which 12.6 MB is models. Skins that share their animation with another model now store it once: **−0.87 MB (15.5 MB)**, frost ghouls checked in the fjord, s6 green. The next big win would be the zone skins of the ghoul and archer (ash, frost, drowned: 0.55–0.64 MB each), which repeat the whole body to change a few parts. That needs an engine change to draw a skin as "base + extra parts", so it's for daytime.
- 01:45 **D18–22 storyline, as options** in a doc: [The Forsaken Ones: story options (draft)](https://claude.ai/artifact/VS9oZvXoYofoJxueg1h2gK).
  - Three premises: **A, The Unlit** (the lamps that keep the dead asleep burn souls); **B, The Hollowtide** (a drowned god pulls the land under, you're one it gave back); **C, The Uncounted** (souls are counted and burned as fuel, you were never written down). Each has a sample in both tones.
  - One 10-act layout that uses all 19 zones once, with the existing and designed bosses as act bosses and the 7 still to design as midway bosses.
  - Quests per act with rewards from the systems you have; the five hideout NPCs fleshed out (each with a secret); one new NPC per act.
  - Three ways to connect campaign and maps; length versions from 10 acts (7–10 h) down to an act-1 slice.
  - The hero is the player's choice throughout. Eight questions for you at the end.
- 01:58 **C12: the 7 missing bosses, concepts with art** (`art/foes/bosses4.py`), on the proposals page as "batch 3, night draft". They fit the act layout in the story doc. Each has warnings of at least 0.7 s, a melee window and a drop.
  - **Mother Thresh** (Farmlands): a giant scarecrow-woman with a scythe; burning furrows; splits into straw dolls, and the real one carries the lantern.
  - **The Pale Bloom** (Glowcap hollow): a dead giant overgrown with glowing fungus; tendril lines; spore pulse shrinks your light; heals from caps you can break.
  - **The Frost Warden** (Frozen depths): a hooded ice watcher with a glaive; ice walls make corridors; late in the fight, standing still freezes you.
  - **The Choirmother** (Flooded temple, its map boss; the Bishop fights there in the campaign): a serpent matriarch with a conch; push waves; rising water, safe pillars.
  - **The Gullet King** (Drowned jungle): a giant toad; tongue pull; dives and resurfaces; sits winded after each dive.
  - **The Buried Regent** (Sunken ruins): a mummy king with a golden mask; urns make him take 75% less damage until broken; sand pits with scarabs.
  - **The Cinder Knight** (Ashen pass): a knight on a burning horse; charges leave fire; below half the horse throws him and keeps fighting on its own.
  - **Honest look:** Mother Thresh, the Pale Bloom and the Gullet King came out best. The Buried Regent's wrappings and the Cinder Knight's horse are the weakest; I did one fix round, but they'd need another. Screens: `docs/night/c12_*.jpg`.
- 02:00 **C13 atlas mockup**, added to the design canvas as "Round 3 · atlas with the UI art (night draft)": [Exile hideout menu redesign](https://claude.ai/artifact/5VcfK9LUfz2Mei7sSGE29K). PC: a wide framed window over the hideout with your atlas painting (darkened so pins read), all 19 zones placed where their region is painted (coast left, woods top, crypt centre, ruins right, caves bottom left, lava bottom right), cleared / open / locked pins, the six region emblems with progress, and on the right the selected zone with its boss portrait, tier, size, mods and "Open a portal". Phone sideways: the map left, a compact panel right. Only `canvas.json` and two new boards changed; your round 1 and 2 boards are untouched.
- 02:10 **C14–C16 as proposals** in a doc: [The Forsaken Ones: proposals for discussion (draft)](https://claude.ai/artifact/4dRtz9JBXyeRwTmt3b6fBQ). Forsaken Explorers (three stages: piñatas, duellists, rivals), guarded chests (rules plus six name suggestions, no PoE words), the monster rarity ladder with numbers and new mods, deterministic loot (shards, boss tokens, salvage, recipes), archetypes (weapon tags: bow, melee, traps, with first skills and what each costs to build), and the sound list for everything added tonight, with descriptions to paste into your ElevenLabs flow. Each section ends in what you'd need to choose.
