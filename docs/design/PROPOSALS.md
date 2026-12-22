# The Forsaken Ones: proposals for discussion (draft)

Dec 22, 2026 · @Marcel

Ideas from your backlog worked out as options, plus archetypes and a sound list. Nothing here is decided; each section ends in what you’d need to choose.

## Forsaken Explorers

Other Forsaken roam your maps with real gear: first as loot piñatas, later as fighters with builds. Three ways to stage it:

| Option | What happens | Build cost | Risk |
| --- | --- | --- | --- |
| 1. Piñatas | One Explorer per map at 15% chance, a named rare with a visible build (“Hessa the Bow, Volley and Frostbite”). They wander, flee when hit, and drop their gear. | Small: a rare with a model swap and a flee behaviour | Feels thin after a few |
| 2. Duellists | As 1, but they fight back with one of your skills and its supports, using the same rules as you (mana, cooldowns, flasks) | Medium: the player’s skill code run by an enemy | Balance; their skills must be readable |
| 3. Rivals | A fixed cast of 8 to 12 named Explorers who level with you, remember you, and turn up again with better gear. Beating one five times unlocks their unique | Large: saves, names, lines, scaling | The most memorable; needs writing |

All three share the same rules: their drops are their real gear (what you see is what drops), they never appear in boss arenas, and their names come from a list that avoids PoE’s. Option 1 can grow into 2 and then 3 without throwing anything away.

**To choose:** start with 1, or go straight to 2? Names written by you, or by me?

## Guarded chests

A chest you open on purpose, knowing a fight comes with it. The rules below are the same for every name you might pick.

- **How it plays:** opening takes 2 seconds and can be stopped. While it opens, guards spawn in waves (2 to 3) around it. Survive and the chest pays out; walk away and it closes again.
- **Kinds:** a few chest kinds lean the loot: an armourer’s (gear), a gem-cutter’s (gems), a reliquary (orbs), a war chest (gold). The kind is shown on the lid before you open it.
- **Mods:** like rares, a chest can roll one or two mods that make the guards harder and the loot better (“Cursed lock: guards are hasted”, “Gilded: +1 rare item”).
- **Where:** one per map at 25%, more with a map mod. Never in boss arenas.

**Name suggestions** (no PoE word in any of them):

| Name | Feel |
| --- | --- |
| Bound coffer | Plain, says what it is: a chest held shut by something |
| Reliquary | Fits the church-and-bones world; also works as the orb kind |
| Grave hoard | Grim; buried treasure with its owner still attached |
| Sealed casket | Funeral feel, short |
| Warden’s chest | Says there’s a guard |
| Ossuary box | Ties to the bone theme (and to premise C) |

**To choose:** a name (or your own), and whether to build it before or after the Explorers.

## Monster rarity ladder

The game already has normal packs, magic packs (blue, with a pack name), rares with mods, elites and bosses. The proposal makes the ladder explicit and gives each step a clear risk and reward, so players learn to read a pack at a glance.

| Step | Look | Life | Mods | Loot | Where |
| --- | --- | --- | --- | --- | --- |
| Normal | Plain | 1× | none | 1× | Most packs |
| Magic | Blue tint, pack name | 1.6× | 1 shared by the whole pack | 2× per enemy | About 1 pack in 4 |
| Rare | Gold, name and mods over its head | 4× | 2 to 3; 3 to 4 from tier 6 | 6×, at least one magic item | 2 to 4 per map, each with a small escort |
| Unique | Its own model and name | Boss budget | A fixed kit, no random mods | Boss table plus its own unique | Map bosses, act minibosses, Explorers later |

**Mods to add** (next to the six rare mods that exist):

- Magic packs: Swift (+20% speed), Hardy (+30% life), Vicious (+20% damage), Smouldering (hits burn), Frost-touched (hits slow 15%).
- Rares: Blink (teleports next to you every 6 s, 0.6 s warning), Bulwark (nearby allies take 30% less damage), Martyr (explodes on death, 1 s warning circle), Bloodthirsty (heals 5% on each hit), Hexer (a curse aura: you deal 15% less damage near it).
- Low tiers never roll the two nastiest together (Blink with Martyr), so tier 1 stays readable.

**To choose:** are the multipliers in the right range, and should magic packs share one mod (as now) or each enemy roll its own?

## Deterministic loot and crafting

Next to random drops, a few sources where you know what you get, so bad luck has a floor. Four mechanisms, from smallest to largest:

| Mechanism | How it works | Example |
| --- | --- | --- |
| Shards | Fragments drop instead of some orbs; 10 make one orb | 10 Grave wax shards = 1 Grave wax |
| Boss tokens | Every boss kill gives a token of that boss; tokens buy its unique from Old Ilse | 5 Bishop tokens = Bishop’s Anchor |
| Salvage | Sell to Brann for materials instead of gold; materials buy a targeted craft | Breaking a rare ring gives Ring dust; 3 Ring dust adds one ring mod of your choice |
| Recipes | Fixed vendor recipes, like PoE but our own | Three rares of the same slot = one Hex coin |

The existing dry-spell rule (luck rises the longer you go without a tink) stays; these sit on top of it. A sensible first step is shards and boss tokens: small to build, and they make bosses worth farming on purpose.

**To choose:** which of the four, and whether Brann’s salvage replaces selling to Odo or sits next to it.

## Archetypes

You decided any character can use any archetype and the weapon decides which skills work. The proposal: every skill gem gets a tag (Spell, Bow, Melee, Trap, Minion), and each weapon base allows some tags. Your supports keep working; a few mean something different per tag, as some already do on the newer skills.

| Weapon | Allows | Auto skill to start with | First specials |
| --- | --- | --- | --- |
| Wand, staff (today’s weapons) | Spell, Minion | Ghostflame bolt | Gravebomb, Bone spikes, Soul storm, Raise dead (as now) |
| Bow | Bow, Trap | Barbed shot: an arrow that pierces 1 | Arrow rain (from above, skips what’s in between), Pinning shot (roots 1 s), Caltrops (a trap), Volley step (dash backwards, firing) |
| Two-handed axe or sword | Melee | Cleave: a 120° swing in front | Leap slam, Ground smash (a line), Whirl (a channel; you move slowly), War cry (taunts nearby normal and magic enemies to you) |
| One-handed weapon and offhand | Melee, Spell or Trap (per offhand) | Per weapon | A mix: the hybrid slot |

**What each needs to build:**

- **Bow:** the least. It’s projectile code you have, plus an arrow model (exists) and a draw-and-loose animation for the hero.
- **Melee:** the most. Hit arcs, the hero’s swing animations, and enemy hit reactions that read up close. The boss rule already in place (every boss beatable in melee) pays off here.
- **Traps:** small. A placed object that waits and goes off, like the Tombstone; good with Bone cage.
- **Gear:** Brann’s two-handed axe and the Cinder Knight’s two-handed sword drops are already written as “for later archetypes”.

**To choose:** which archetype first (bow is the cheapest, melee the most different), and whether the tags should also gate supports (for example Volley on melee as “extra swing arcs”).

## Sound list

The game has 50 sound sets today (skills, hits, flasks, loot, the Abbot’s voice and attacks, ambience). Tonight’s work added things that play silent or borrow another sound. These are the gaps, ordered by how often you’d hear them, each with a description you can paste into your ElevenLabs flow. Two or three takes each, as with the others.

| Priority | Sound | Plays when | Description for ElevenLabs |
| --- | --- | --- | --- |
| 1 | window\_open / window\_close | Any window opens or closes | Heavy leather-bound book opening, soft thud, short |
| 1 | stash\_open | The stash chest opens | Old wooden chest lid creaking open, iron hinges |
| 1 | orb\_apply | An orb is used on an item | Wax seal pressed and cracking, faint magical shimmer |
| 1 | buy\_sell | Buying from Odo, selling | A few heavy coins dropped on a wooden counter |
| 2 | doom\_mark\_cast | Doom mark | Low ominous whisper with a deep bell toll, dark magic |
| 2 | bone\_cage\_rise | Bone cage | Bones bursting from the ground and snapping into bars |
| 2 | plague\_nova | Plague nova | Wet bubbling whoosh spreading outward, rot |
| 2 | banshee\_wail | Banshee wail | Ghostly female scream, echoing, 1 second |
| 2 | siphon\_loop | Soul siphon while it drains | Thin hissing drain, faint heartbeat underneath, loopable |
| 2 | tombstone\_plant | Tombstone | Stone slab slamming into earth |
| 2 | colossus\_summon / colossus\_slam | Bone colossus | Huge bones grinding together into a giant; a massive bone fist hitting the ground |
| 3 | focus\_mark | Tapping an enemy to focus it | Short soft metallic tick |
| 3 | edge\_warning | An attack starts off-screen | Low short warning horn, distant |
| 3 | enemy\_fear | An enemy flees from the wail | Frightened skeletal rattle |
| 4 | Zone ambience | One loop per zone type (18) | E.g. “night beach, slow waves, distant gulls, wind”; “bog, frogs, bubbling mud” |
| 4 | Boss voices | Per boss: wake, phase change, death | As the Abbot’s: 3 to 4 lines each |

**To choose:** whether you want these described differently, and which order to make them in.

## Questions for Marcel

- [ ] Forsaken Explorers: start as piñatas (option 1) or straight to duellists (option 2)?
- [ ] Guarded chests: which name, or your own?
- [ ] Rarity ladder: are the life and loot multipliers in range? Magic packs: one shared mod or one each?
- [ ] Deterministic loot: which mechanisms (shards, boss tokens, salvage, recipes)?
- [ ] Archetypes: which first, bow or melee? Should tags gate supports?
- [ ] Sounds: which ones first?
