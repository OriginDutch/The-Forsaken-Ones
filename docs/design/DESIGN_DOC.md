# Untitled exile game — design doc

Dec 21, 2026 · @Marcel

## The game

A small Path of Exile-style mapping ARPG in 3D, played as a necromancer, for phone and PC. You set up a map, clear three zones and a boss, bank your loot in the hideout and push higher tiers for better drops.

**Pillars**

- **Finding tinks.** High-tier loot, divines, valuable currency, a build-enabling unique. Loot must have real value.
- **Smashing through a map fast.** Clear speed matters; mapping, not a dungeon crawl.
- **Builds.** Skill gems plus supports, gear mods and uniques combine into very different builds. Curses and auras may become build staples.
- **Deadly, not spongy.** Higher tiers get deadlier rather than tankier. Bosses are meant to be deadly (git gud).
- **Dark and grim, with flashy effects.** PoE-like look; effects in the style of PoE’s Automaton herald effects.

**What it is not**

- Not a Vampire Survivors-style swarm game. The first version felt like that; its assets may be reused for a separate idea later.
- Not a full PoE clone: scope stays small, one step at a time.

## Story

Working title: **The Forsaken Ones**. This is Marcel’s pitch from 22 December. The structure is decided; the details are still open.

**The premise.** An empire enslaves children from all over the world. You were a free child, taken as a slave and raised to fight as a gladiator. You win enough to gain real notoriety and have everything you want, except your freedom. So you plan an escape at the risk of your life. You make it, then fight your way past both kinds of evil to topple the tyranny.

**Two kinds of evil.**

- **The empire:** Roman, or a spin-off of Rome. Barbarians belong to the empire and are sent to hunt you down.
- **True evil:** undead, ghosts, nature and demons. In the campaign it’s a problem along the way, not the target. Once the empire falls, true evil becomes the focus; this is the endgame (the current map device loop).

**Structure.**

- 5 to 10 acts. An act is a chapter of the story.
- Each act has 10–15 zones. Some have subzones, as in Path of Exile, for a mission or a miniboss.
- You work through the zones to the minibosses and then the act boss. Beating the act boss starts the next act.
- Act 1 starts in the arena and ends with your escape. After that you’re free to work towards toppling the empire.
- Act minibosses come back later as map bosses (already decided).

**Decided alongside it:**

- The campaign has checkpoints, one per zone. Death will be made somewhat less punishing later.
- The hero is a player choice (spellcaster, melee or bow). The world doesn’t have to be Earth.
- More skills are coming beyond necromancy: fire, cold, earth and lightning, possibly all four elements with sub-elements.
- Crown of the Uncounted, the existing unique, fits the story.

**Still open:**

- Zones per act, and which atlas regions become acts.
- Which bosses belong to the empire and which to true evil (ChatGPT’s take is coming too).
- Families for bandits, crystal creatures and constructs.
- The empire’s look.
- Who the hideout NPCs are (placeholders for now).
- The name of the Forsaken Explorers proposal.

## Core loop

A run is three zones and then a boss; you choose the zone type when you set up the map.

1. In the hideout, pick a zone type, a tier and map mods. More size and mods give more rewards and more difficulty.
2. Clear three zones. Each map rolls day or night at random.
3. Kill the boss in the third zone.
4. Portal home to bank loot, then spend gold and orbs.

**Hideout and portal**

- The portal goes both ways: you can portal to the hideout any time to bank loot, and go back into the run as long as you didn’t die.
- The hideout is a proper place (the Haven) with NPCs, decor and a portal that opens the map menu.

**Death**

- Death ends the run. Everything not banked in that run is lost.
- Banked and equipped gems and the gear you wear are safe.

## Controls, camera and platforms

Four inputs work side by side and are used interchangeably: mouse click/hold to move, a virtual stick on phone, WASD, and an Xbox controller.

- **Buttons:** an auto-firing basic skill, special skills (cost mana), a dash, a life flask and a mana flask, and a portal button.
- **Controller:** skills sit on the shoulder buttons; auto-targeting stays on.
- **Flasks:** pressing a flask never stops you from walking.
- **Movement:** the hero routes around trees, rocks and walls by itself. Bushes and ferns are walk-through; trees and columns block only their trunk.
- **Camera:** full 3D, the player can rotate it all the way around. Objects between the camera and the hero fade with a soft see-through edge.
- **Phone:** the game may rotate itself sideways inside the artifact until it becomes an app or PWA. Test devices: OnePlus 15 (90 fps cap) and PC (144 fps).

## Combat

You have one auto skill that fires by itself and special skills you cast, all with support gems. The player starts at 100 life.

**Skills in the game now**

| Skill | Type | What it does | Numbers |
| --- | --- | --- | --- |
| Ghostflame bolt | Auto | Explodes on the first thing it hits | 14 dmg, splash 6, radius 52, every 0.36 s, range 330 |
| Bone spear | Auto | Fast, goes through 4 enemies in a line | 23 dmg, every 0.52 s, range 370 |
| Grave arc | Auto | Lightning that always hits and jumps to 3 more | 12 dmg, every 0.44 s, range 270 |
| Gravebomb | Special, thrown | Wide blast | 26 mana, 50 dmg, radius 86 |
| Bone spikes | Special, line | Spikes burst from the floor in a long line | 22 mana, 40 dmg |
| Soul storm | Special, zone | Stays 4 s and shreds what stands in it | 34 mana, 11 dmg per tick, radius 82 |
| Raise dead | Special, summon | Up to 3 corpses fight for you for 14 s; none around means 2 crawl out of the floor | 38 mana, 17 dmg |

**Support gems**

Fork, Chain, Echo, Volley, Corpse burst, Heavy hand, Haste, Wildfire (ash), Frostbite (ice), Leech, Thrift (specials only), Mana leech, Wide blast and Undertow. Supports pick the element (ash, thunder, ice) and the effect look. Each support raises a special skill’s mana price by its own multiplier.

**Mana and life**

- Special skills cost mana, so a build can be very strong but cast rarely, or weak but spammable.
- Mana and life never regenerate by themselves: they come from flasks, the mana-regen passive, gear and the leech supports.
- Skill slots are bought with gold.

**Targeting rules**

- Auto skills pick, in order: a Doom-marked enemy in range, a priority enemy in range (bell-ringer, wisp mother, an open Ossuary furnace), then the nearest. A coffin guard facing you is skipped while anything else is in range.
- Tap or click an enemy to override and focus it. A ring marks the current target.
- Settings has a targeting mode: **Smart** (default, the order above), **Nearest**, or **Manual focus** (tap, click or a controller button cycles targets).
- A skill can target a specific enemy, but **projectiles hit whatever is in the way**. Only skills designed to come from above (meteor-style) skip what’s in between.

## Planned skills

Seven new skills are designed and decided but not built yet; full rules and per-support notes are on the [New content proposals](https://claude.ai/artifact/GZpkbhSYRNPECW4tv4DwyE) page.

| Skill | Type | Decided rules |
| --- | --- | --- |
| Bone cage | Special | 30 mana. Bars trap enemies inside radius 80 for 3 s, 8 dmg per second while they push. Sets up Gravebomb and Soul storm. |
| Plague nova | Special | 30 mana. Small concentrated ring, radius 90, no first hit, poison 8 per second per stack for 4 s, max 5 stacks. Wide blast makes it bigger like on any skill, with no penalty on the nova. |
| Soul siphon | Auto | 7 per tick, 4 ticks a second, range 260. Ramps +10% per second on one target (max +60%). Heals 20% of damage, max 6 life a second. |
| Banshee wail | Special | 28 mana, 30 dmg, 90° cone, range 200. Shoves everything back 40, then normal enemies flee in fear for 0.8 s. Rares and bosses: shove plus a 0.3 s flinch. |
| Doom mark | Special, curse | 18 mana, 6 s, radius 90. +20% damage taken on everything, bosses included. Marked enemies are the first auto target. |
| Bone colossus | Special, summon | 60 mana. 3× your life, slam 45 dmg every 1.6 s, taunts normal and magic enemies (bosses ignore it). Permanent until killed and comes back with you through zones, the hideout and new maps. Cast again to heal it. |
| Tombstone | Special | 30 mana × support price. Fires your auto skill at 45% damage for 8 s. One at a time. |

**Also proposed:** Bone armour (20 mana, shield of 40% of your life for 4 s, 8 s cooldown) and two supports, Linger (zones, curses and summons last 50% longer) and Pierce (projectiles go through 2 more).

**Balance watch:** Plague nova with Wide blast brings back the big ring with full poison. If it melts everything in testing, the base drops to 7 a second.

## Monsters

The target is 40 enemy types, about half of them plain mobs (no gimmick: run at you and hit) and half with a gimmick or challenge. Maps always mix the two: a plain pack with a rare, a magic group, a gimmick pack, varied. 8 exist or are designed, 32 to go, added semi-mixed with the bosses (per zone, what that zone needs). Each map rolls 3–4 types from the pool, plus zone-bound ones (water mobs, crypt mobs) and types forced by map mods; regions weight the roll. Later the campaign uses new enemy types as story progression. Packs wake up and come at you; rares are elite champions with mods.

**In the game now**

| Monster | Role |
| --- | --- |
| Ghoul | Basic melee skeleton |
| Archer | Keeps its distance, aims, fires |
| Leaper | Pounces from range |
| Champion | The model for every rare and elite |
| Lurker | Rooted in the shallows, spits bile. Water zones only (isle, bog, flooded, jungle, fjord, grove, farm) |
| Drowned, frost and ash skins | Zone looks for the ghoul: beach/bog/flooded, fjord/pass/frozen, caldera |

**Planned enemies**

| Enemy | Family | Zone | Role | Key rules |
| --- | --- | --- | --- | --- |
| Bell-ringer | Undead | Any | Support | Life 34. Every 8 s rings: undead within 200 move and hit 20% harder for 3 s. Priority target. |
| Gravedigger | Undead | Any | Brute | Life 100. Lobs grave dirt every 4 s (radius 50, 22 dmg), digs up 2 crawlers every 12 s, max 4. |
| Coffin guard | Undead | Any | Blocker | Life 60. The lid blocks projectiles within 70° of where he faces; turns 45° a second, so you flank him. |
| Wisp mother | Undead | Any | Caster | Life 40, keeps 220–300 away. Releases 3 wisps every 6 s (max 6) that burst for 12. |
| Grave robber | Human | Black cemetery | Flanker | Smoke bomb, pops up behind you 0.5 s later. Art done. |
| Mourning cultists | Human | Black cemetery | Charger | Four carry a coffin and charge in a line (0.8 s warning). Kill two and a champion ghoul climbs out. Art done. |
| Watchman | Human | Fallen city | Heavy melee | Life 90, slow, 150° halberd sweep (0.7 s warning). Belt lantern lights the area. Art done. |
| Shardling | Crystal | Crystal cave | Splitter | Life 40, splits into 2 small ones (life 12). Art done. |
| Geode | Crystal | Crystal cave | Timing turret | Untouchable while curled; opens every 4 s for 1.5 s and sprays shards (0.6 s warning). Art done. |
| Bloater | Beast | Drowned bog | Area denial | Swells 0.6 s, bursts into a 4 s poison cloud when close or on death. Art done. |
| Mire hound | Beast | Drowned bog | Ambusher | Packs of 3; dives in shallows and pops up next to you (0.5 s ripple). Bog variant of the hound. Art done. |
| Ember imps + rift | Demon | Fallen city | Swarm with a target | Imps pour out of a burning rift and throw fireballs; destroy the rift to stop them. Art done. |
| Bandit cutthroat | Human | Everywhere | Plain | Runs at you and stabs. Art done. |
| Hound | Beast | Everywhere | Plain | Fast, bites, packs. Art done. |
| Imp | Demon | Everywhere | Plain | Small, fast, scratches. Art done. |
| Barbarian raider | Barbarian | Fjord, pass | Plain | Heavy two-handed axe swing. Art done. |

**Enemy batch 2 (art done):**

| Enemy | Family | Zone | Role | Key rules |
| --- | --- | --- | --- | --- |
| Cursed farmhand | Human | Farmlands | Plain | Pitchfork stab |
| Bandit archer | Human | Everywhere | Plain ranged | Simple bow shot |
| Drowned acolyte | Human | Flooded temple | Plain | Curved ritual knife |
| Blowgunner | Human | Drowned jungle | Plain ranged | Dart shot |
| Axe-thrower | Barbarian | Fjord, pass | Plain ranged | Thrown hand axe |
| Canyon brute | Ogre-kin | Red canyon | Plain | Heavy club swing |
| Feral boar | Beast | Farmlands, Hollow pines | Plain | Charges straight at you |
| Mine rats | Beast | Deep mine | Plain swarm | Tiny swarm |
| Jungle stalker | Beast | Drowned jungle | Plain | Pounces and slashes |
| Sand scarabs | Insect | Sunken ruins, Red canyon | Plain swarm | Swarm |
| Hellhound | Demon | Ashen pass, caldera | Plain | Fast, bites |
| Sporeling | Fungal | Glowcap hollow | Plain | Small, in packs |
| Frost wight | Undead | Frozen depths, fjord | Plain | Claw swipe |
| Rune caller + war totem | Barbarian | Frozen fjord | Gimmick | Totem buffs nearby raiders; break it |
| Tree weaver | Spider | Hollow pines | Gimmick | Webs root you 0.8 s (0.6 s warning) |
| Burrower | Worm | Deep mine | Gimmick | Bursts up beneath you (0.8 s circle) |
| Puffcap | Fungal | Glowcap hollow | Gimmick | Spore cloud shrinks your light radius |
| Scarecrow | Construct | Farmlands | Gimmick | Stands like a prop, wakes when you’re close |
| Rime golem | Construct | Frozen depths | Gimmick | Leaves ice; on ice you slide |
| Tide priestess | Serpentfolk | Flooded temple | Gimmick | Wave that pushes you (0.8 s line) |

With batch 2 the roster reaches 40 types: 19 plain, 21 with a gimmick.

Summoned enemies (crawlers, wisps, anything risen) give no loot, no flask charge and no kill effects, so they can’t be farmed.

## Bosses

Every zone type gets its own unique boss: the 18 zone types plus the crypt, so 19 bosses. Four exist or are designed; 15 still need designing, in batches of 3–4 with art.

| Boss | Zone | Status | Drop |
| --- | --- | --- | --- |
| The Abbot | Crypt | In the game, currently the boss everywhere; has voice lines | — |
| The Drowned Bishop | Drowned Coast (beach) | Designed: anchor censer swings, tide every 15 s, round arena radius 450 | Bishop’s unique |
| The Ossuary Engine | Bone wastes | Designed: walking reliquary, bells release skeletons every 14 s, ribcage door opens 5 s (furnace takes double damage), sweeping beam | Furnace Heart |
| Mother of Ash | Caldera (ash) | Designed: sinks into lava and rises elsewhere every 10 s, claw combo, arena edge turns to lava below a third of her life | Her unique |
| Batch 1 (art done): Gravedigger King (Black cemetery), Prism Warden (Crystal cave), Old Sump (Drowned bog), Lamplighter (Fallen city). Batch 2 (art done): Jarl Under the Ice (Frozen fjord), Foreman (Deep mine), Hollow Stag (Hollow pines), Carrion Matron (Red canyon). 7 more | One per remaining zone | To design | Each with a unique |

**Boss rules on every platform**

- Every attack warns at least 0.7 s ahead and can be avoided by moving or dashing sideways (a dash covers about 130).
- Boss camera zooms out 15%. Attacks from off-screen show an arrow or glow on that screen edge.
- Dash has no invulnerability; ground hazards hit on contact or tick while you stand in them.
- Boss damage stays deadly: no hit caps or softening.

**Later, with acts and a story:** act minibosses that come back as map bosses (as in PoE), a unique final boss and a few random bosses.

**Placement:** the crypt stays its own zone (the starting region) with the Abbot as its boss, and the Ossuary Engine is the Bone wastes boss.

## Zones and atlas

The test copy has 18 outdoor and underground zone types plus the hideout, next to the original roofless crypt. Shallow water is walkable, deep water blocks; ground has real height, and everything drawn (telegraphs, loot, UI) follows the terrain.

| Region (proposed atlas) | Zone types | Leans toward |
| --- | --- | --- |
| The Crypt | Roofless crypt by moonlight | Everything, evenly |
| The Drowned Coast | Cursed isle (cursed tropical beach), flooded temple, drowned bog, drowned jungle, frozen fjord | Rings, amulets, offhands |
| The Wilds | Farmlands, hollow pines, glowcap hollow, black cemetery | Boots, gloves, belts |
| The Deep | Crystal cave, deep mine, frozen depths | Weapons, body armour |
| The Ruins | Sunken ruins, fallen city, red canyon, bone wastes | Helmets, weapons |
| The Ash | Ash caldera, ashen pass | Fire-leaning rares |

**Zone rules**

- Layouts: island, tunnels, open (with cliff, house or wall borders) and the hideout layout.
- Each zone has its own sky (day/night at random, always night, underground), weather (rain with lightning, snow, embers, dust), ambience (flies, bats, leaves) and walk-through clutter.
- Ground uses mixed patches (sand drift, pebbles, puddles, rubble, grit) with no visible tiling, water included. Tried on beach, flooded temple and cave first; rolling it out to all zones waits for approval.

**Planned map mods** (from the proposals): Haunted, Bell-tolled, Flooded, Smouldering, Walled in, Cursed soil, each with 20–30% more loot.

## Loot and items

Gear uses PoE’s slots, orbs craft it and gold stays for gems, passives and the vendor. A divine or good unique should drop about every 4 runs and a jackpot about every 25.

**Pickup and filter**

- Currency and gems are picked up automatically; gear by walking over it.
- A loot filter and tink beams mark valuable drops.

**Gear (in the game)**

- Ten slots: weapon, offhand, helmet, body armour, gloves, boots, belt, amulet and two rings. Three bases per slot by item level, each with one fixed stat.
- Prefixes and suffixes include life, mana, damage reduction, damage, auto and special skill damage, blast size, element damage, speed, crit, mana back, life on kill, flask fill, dash cooldown and rarity.
- Gear you wear will set how your character looks, starting from a plain model in robes (3D, not built yet).

**Currency**

| Orb | Effect | Status |
| --- | --- | --- |
| Grave wax | Makes a normal or magic item rare | In game |
| Hex coin | Gives a rare item entirely new mods | In game |
| Saint’s tear | Rolls an item’s numbers again | In game |
| Bone dust | Removes one random mod | Planned |
| Mourner’s veil | Adds one mod to a rare with room | Planned |
| Black candle | Corrupts: tier up, nothing, a corrupted mod, or a new rare | Planned |

**Uniques**

| Unique | Slot | Effect | Status |
| --- | --- | --- | --- |
| The Red Rosary | Amulet | Specials cost life instead of mana, about a third of the price | In game |
| Chainpriest’s Mitts | Gloves | Kills explode and set each other off (capped at 6 links); auto skill does half damage | In game |
| Emberheel | Boots | Dashing casts your first special for free; no other way to cast it | In game |
| Crown of the Uncounted | Helmet | Raised dead never crumble, up to 40, each reserves 3% life (max 60%) | In game |
| Nine-Wick Candelabra | Weapon | Auto skill fires 4 more times, 35% less damage each. Jackpot | In game |
| The Runaway Shroud | Body armour | Each kill +1.5% speed and +3% strength, up to 20; lost after 4 s without a kill or on a hit. Jackpot | In game |
| Bishop’s Anchor | Weapon | Dash sends a wave that knocks back and slows 30%; dash cooldown 20% longer | Planned, Drowned Bishop |
| Furnace Heart | Amulet | Raised dead and colossus get 25% more life and burst into soulfire on death for 20% of your life, max 3 a second | Planned, Ossuary Engine |
| Veil of the Widow | Helmet | You leave burning ground where you walk (8 per second, 2 s) | Planned, Mother of Ash |
| Gravedigger’s Spade | Weapon | Raise dead raises 5 and lasts 50% longer, costs 30% more | Planned |
| Coffin Nail | Ring | Every 5 s your auto skill Doom-marks what it hits for 3 s | Planned |
| Lantern of Many Wisps | Offhand | Every 12th kill releases a gold wisp that bursts for your auto skill damage. Jackpot | Planned |

Not every unique has to be build-defining. All uniques roll a few stats.

**Inventory (planned)**

- Paper doll with the ten slots, a 12 by 5 backpack with real item footprints, a hideout stash with 4 tabs and a sort button.
- Tooltips compare with what you wear. On phone, tapping an item opens a bottom sheet with Equip, Move and Sell.
- Built in full first; the phone layout (6-wide scrolling grid, two pages, or one square per item) is decided after trying it.

**Later:** an economy so tinks have real value, possibly SSF with a hideout dealer who buys and sells for divines. Parked because of balancing work and scope.

## Progression

Gold pays for growth between runs; tiers and map mods set the challenge.

- **Gold buys** gem levels, passives, support slots, skill slots and gems from the vendor (with rerolls).
- **Gems** level up with gold. Three of the same gem merge into one a level higher. At gem level 10 a skill gets a heavier look.
- **Passives** (12, bought in ranks): Thick blood, Cruelty, Quick hands, Scar tissue, Deep well, Quiet mind, Short fuse, Deeper flasks, Stronger brew, Light feet, Restless, Grave robber. Planned: Grave tender (minion life and damage) and Rot (poison and burn).
- **Tiers** get deadlier, not spongier: each tier brings new rare and boss threats. Starting difficulty should already be a real challenge.
- **Map mods** (Crowded, Deadly, Hardened, Frenzied and more) add difficulty for more loot.
- **Planned gear mods:** +% minion damage, +% minion life and +% damage over time on weapon, offhand and amulet.

## Look, effects and sound

Grim, worn, PoE-like dark fantasy seen from above, built from Blender models with smooth animation and feet that stay planted.

**Look**

- Original designs only, strong silhouettes, finished from every angle since the camera turns all the way around.
- Light comes from the moon at night, the sun by day, and from spells, explosions, torches and loot beams.
- Ground textures avoid a plastic, uniform feel: mixed patches and no visible tiling.
- Blood reads as bright red, also in the dark and on water.

**Effects**

- All skills use the Automaton-herald style: rings and throws kept, a little grand, slightly chaotic, never slowing the skill down.
- Supports pick the element look (ash, thunder, ice); the look is always on and gets heavier at gem level 10.

**Sound**

- PoE-style grim sounds with clear hits. No sounds synthesized from scratch.
- Marcel makes the sounds himself in the ElevenLabs flow “Untitled exile game sounds”, including Abbot voice lines; Claude doesn’t spend credits on them.
- Where a sound has several takes, the game plays them at random. No pack wake-up sound.

## Tech and where things live

The game is one self-contained HTML page (WebGL2) running as a claude.ai artifact; a repo for hosting on terriblelizard.nl is planned.

| What | Where | Rule |
| --- | --- | --- |
| Real game | [Untitled exile game 3D](https://claude.ai/artifact/WG4pQJazmrvGN3JbVEQswq) | Only updated when Marcel asks |
| Test copy | [Cursed isle preview](https://claude.ai/artifact/afa161a9-e315-4c44-af0a-fe2e114ff979) | Everything new lands here first; own save slot |
| Design proposals | [New content proposals](https://claude.ai/artifact/GZpkbhSYRNPECW4tv4DwyE) | Art and full rules for planned content |
| 2D version | [Untitled exile game](https://claude.ai/artifact/GrQr6e23mEdzDMZUuPoos7) | Kept as is |
| Sounds | ElevenLabs flow “Untitled exile game sounds” | Marcel’s |

**Build:** game logic and the WebGL engine are merged into one page by a build script, with patch modules for terrain, props and sound, and Blender models embedded as data. Regression and bot tests (all zones, steering, melee behaviour, phone sizes) run before each update.

## Decision log

Every design call Marcel has made, newest first.

| Date | Area | Decision |
| --- | --- | --- |
| 21 Dec 2026 | Bosses batch 1 | Gravedigger King, Prism Warden, Old Sump and Lamplighter approved for art |
| 21 Dec 2026 | Enemy types | Target 40 types; semi-mixed with bosses, per zone; random 3–4 types per map; campaign progression later |
| 21 Dec 2026 | Archetypes | Later: bow, melee, traps and more, PoE-style; any character can use any archetype |
| 21 Dec 2026 | Boss placement | Left to Claude: the crypt stays its own zone with the Abbot (19 bosses in total), the Ossuary Engine is the Bone wastes boss |
| 21 Dec 2026 | Furnace Heart | Buffed a little (25% minion life, 20% life soulfire burst); not every unique has to be build-defining |
| 21 Dec 2026 | Plague nova | Small concentrated ring by default; Wide blast enlarges it like any skill, no penalty on the nova |
| 21 Dec 2026 | Bone colossus | Permanent until killed; comes back through zones, hideout and new maps while alive |
| 21 Dec 2026 | Doom mark | +20% on everything, bosses included; curses and auras may be build staples; revisit later |
| 21 Dec 2026 | Banshee wail | Hybrid: shove back, then a short fear |
| 21 Dec 2026 | Targeting | Smart priority with tap/click override, plus a setting: Smart, Nearest, Manual focus |
| 21 Dec 2026 | Bosses | One unique boss per zone; story bosses later |
| 21 Dec 2026 | Inventory | Build the full footprint version, decide the phone layout after trying it |
| 21 Dec 2026 | Projectiles | Hit whatever is in the way; only from-above skills skip it |
| 21 Dec 2026 | Outdoor zones | Height stays; UI follows terrain; bushes walk-through, trunks block; hero auto-routes; varied ground textures |
| 21 Dec 2026 | New zones | Player picks the zone; day/night random; monsters not tied to zones; beach first; shallow water walkable |
| 21 Dec 2026 | Sound | Marcel makes all sounds in ElevenLabs; several takes play at random |
| 20 Dec 2026 | 3D | Rebuild in 3D as a separate copy, starting with a roofless crypt; free camera; gear sets the look |
| 20 Dec 2026 | Bosses | Deadly bosses are intended; no hit caps |
| 20 Dec 2026 | Effects | Automaton-herald style for all skills; supports pick the element |
| 20 Dec 2026 | Loot | Smaller first loot step: gear, 3 orbs, a few uniques, filter and tinks; dealer later |
| 20 Dec 2026 | Mana | Specials cost mana; no natural regen for mana or life; more skill slots, buyable |
| 20 Dec 2026 | Difficulty | Deadlier tiers, not spongier; gem merging 3 into 1 |
| 20 Dec 2026 | Direction | PoE-style mapping, not a swarm game; dash and one big skill as buttons |
| 20 Dec 2026 | Run | 3 zones then a boss; lose unbanked loot on death; portal both ways |

## Build order and open items

Nothing below gets built until Marcel gives the go; each step lands in the test copy first.

1. **Art swap:** painted skill icons, support gems and phone buttons. No gameplay change.
2. **Systems:** targeting with the ring and the settings modes, summon and chain-reaction rules, boss camera and edge warnings, taunt support in enemy AI.
3. **Items and inventory:** full footprint inventory, paper doll, stash, item art, save migration, minion and damage-over-time mods, two new passives, new flasks.
4. **New skills:** Bone cage and Doom mark first, then Plague nova, Banshee wail, Soul siphon, Tombstone, and Bone colossus last (needs a model).
5. **New enemies:** Bell-ringer and Coffin guard, then Gravedigger and Wisp mother, each with model, sounds and a first-time hint; their map mods with them.
6. **Atlas, then bosses:** atlas regions and boss maps, the Drowned Bishop, then the rest of the 18 zone bosses with their uniques, then the new currency.

**Open items**

- [ ] Design the 15 missing zone bosses, in batches of 3–4 with art
- [ ] Prepare the game for the repo (it already runs standalone; cloud save sync won’t work off claude.ai)
- [ ] Roll the varied ground textures out to all zones (after approval)
- [ ] Set up the repo so the game can live on terriblelizard.nl
- [ ] Decide the inventory phone layout after trying the full version
- [ ] Watch Plague nova balance with Wide blast

**Later direction:** other archetypes next to the necromancer, such as bow, melee and traps, PoE-style: any character can use any archetype, and the weapon decides which skills work. Until then, bosses and enemies are designed so every archetype can fight them (no fight that only ranged skills can solve).

## Ideas backlog

Ideas Marcel has raised that aren’t planned or designed yet. Nothing here is decided; each gets discussed before it moves up.

- **Enemy variety beyond undead:** humans, barbarians, demons, beasts, elementals and constructs, with undead mainly in the crypt, cemetery and bone wastes. Some enemies are simply plain: a humanoid that runs at you and stabs, nothing else.
- **Monster rarity ladder:** normal (white, easy, low reward), magic (slightly harder, slightly more loot), rare (several modifiers, scaling from easy to hard combinations), unique (bosses and minibosses). Normal, magic packs and rares with mods already exist in the game; the ladder would be fleshed out.
- **Forsaken Explorers: rival adventurers roaming maps with gear (own take, not PoE’s rogue exiles, and not that name). First as loot piñatas, later smart enough to fight back with real builds, or all of it at once later; still open.**
- **Guarded chests (name to be decided): chests guarded by a fight, in this game’s own way and with its own name. PoE-inspired, not PoE: no borrowed names.**
- **Deterministic loot and crafting resources:** sources where you know what you get, next to random drops.
- **Acts and a story:** act minibosses re-featured as map bosses, a unique final boss, random bosses, new enemy types as story progression.
- **Economy:** a hideout dealer trading for divines (SSF or simulated).

## Menus and windows

The hideout menu is no longer a separate full-screen state: windows open over the running world, and the player keeps their position. Decided 21 Dec 2026 after an independent review.

- **NPCs are the doors:** the trader opens the trader window, the gem cutter the gems window, the stash chest the stash, the map device the atlas. Clicking or tapping an NPC walks you there.
- **PC layout:** NPC windows always open on the left; one character panel on the right with tabs (Inventory, Gems, Passives). I, G and P jump straight to a tab; LB/RB switch tabs on a controller.
- **Map device:** a wide atlas window in the middle showing all 19 zones at once; it closes into a portal in the world that you walk into.
- **During a run:** inventory, gems and passives can be opened mid-run. PC keeps running behind the windows; phone pauses while a sheet is open.
- **Phone:** one bottom sheet at a time; tap to select and tap to act instead of dragging.
- **Roles:** one stash (the chest) with tabs for items, gems and currency; the gem cutter sells gems, levels them and sells sockets and skill slots; the trader sells gear only; orbs are used from the inventory (pick the orb, then the item); the loot filter moves to settings.
- **Build order:** first the core change (windows over the world, position kept, NPCs as doors) in the current look, then the redesign with the ChatGPT UI art (first set in `art/ui/` in the repo).
- **Start:** the game starts in the hideout, not in a run.
