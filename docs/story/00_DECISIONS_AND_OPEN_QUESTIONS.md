# The Forsaken Ones: decisions so far and open questions

Status as of 22 December 2026. This is a handoff for continued story work. **Decided** means the developer (Marcel) chose it. **Open** means it still needs a decision. **Proposal** means a suggestion nobody has agreed to yet.

Earlier documents this builds on, and replaces where they differ:
- Campaign Design Document v0.1
- Torven Character Design
- Torven and Act I Narrative Update

---

## 1. The game and the world

**Decided**
- Working title: **The Forsaken Ones**.
- A Path of Exile-style ARPG. Right now it's a browser game for PC and phone, but it doesn't have to stay that way. The desktop experience comes first; mobile is parked until the desktop version is solid.
- Setting: an **original Roman-inspired fantasy world**, a spin-off of Rome. It doesn't have to be Earth.
- Atmosphere: epic dark fantasy.
- There are two kinds of evil:
  - **The Empire**, human cruelty. Barbarians are part of the Empire and are sent to hunt the player down.
  - **True evil**: undead, ghosts, nature and demons. During the campaign it's an obstacle, not the target. After the Empire falls, it becomes the endgame focus.
- The Empire calls stolen children "the Forsaken". The name becomes the identity of the resistance: the Forsaken Ones.
- The North is made up of several clans that share a culture. Some resisted the Empire, others made deals with it (warlords trading their neighbours' independence). Being from the North does not make someone an enemy.

## 2. Campaign structure

**Decided**
- 5 to 10 acts. An act is a chapter of the story.
- Each act has 10–15 zones, sometimes with subzones (as in Path of Exile) for a mission or a miniboss.
- Zones are **procedurally generated**, using tilesets that fit the setting (for example a Roman tileset for Act I).
- You work through the zones to the minibosses and then the act boss. Beating the act boss starts the next act.
- The campaign has checkpoints per zone. Death will be made somewhat less punishing in the campaign.
- Act minibosses come back later as map bosses in the endgame.
- The existing map device (pick a zone type, tier and modifiers; clear 3 zones and a boss) is the endgame.
- Start with Act I as a test: see if it works before going further.

**Open**
- How many acts exactly, and the act outline. v0.1 proposes 7; that isn't confirmed.
- Which existing bosses belong to the Empire and which to true evil. Existing and designed bosses: the Abbot, the Drowned Bishop, the Ossuary Engine and the Mother of Ash. There are also 7 concepts: Mother Thresh, Pale Bloom, Frost Warden, Choirmother, Gullet King, Buried Regent and Cinder Knight. The developer likes reusing and tweaking existing bosses; demoting a zone boss to miniboss is fine.
- Enemy families for bandits, crystal creatures and constructs.
- The Empire's visual identity.
- Whether to add character levels and XP. Today gold buys gem levels, passives and skill slots.

## 3. Heroes

**Decided**
- The game is **classless**. Any hero can use any archetype (spellcaster, melee, bow), and the weapon decides which skills work. Origins never restrict skills or weapons.
- The player picks a hero. Each hero has their **own fixed voice and set of voice lines**.
- Start with **one hero**: work out everything they need through the campaign and the endgame, then make the lines good (not cringe).
- The story revolves around **the hero you're playing**. Every hero fights the same fights in the same order; each has their own reason for fighting them. The main story is broadly the same for all heroes; small interactions, lines and reactions differ.
- Each hero has their own short starting zones (1–3) before the campaign converges.

**Open**
- The other heroes (concepts, origins, voices).

## 4. Hero 01: Torven

**Decided**
- Birth name **Torven**. Arena name **Hadran, the Gravekeeper**. Hadran stays.
- About 43 years old. Born in a small fishing settlement in the northern fjords. His father tended the burial grounds.
- His people resisted the Empire. He was captured as a child and taken south into slavery.
- He was put to work burying slaves. He found a **skill gem among the belongings of a dead slave**, hid it and taught himself death and bone magic. Nobody taught him.
- After using his magic to defend a fellow slave who was being beaten, he was sold to a gladiator school by **Cassian**. Cassian saw an investment, not a threat.
- Around 20 years in the arena. Feared and famous: the crowds can't stop watching, and fellow gladiators cheer his wins but keep their distance.
- Look: the existing gaunt, bearded mage with a hood and robes.
- Personality: **tired and blunt**, but also compassionate, pragmatic, quietly defiant, and capable of understated humour.
- He treats the dead he raises **with respect, and it bothers him**. "The dead are not his servants. They are his responsibility." What he raises, he lays back to rest. He does not apologize every time he casts.
- His magic rules: he conjures bone from energy, raises empty bodies (no souls recalled or trapped), and channels leftover spiritual energy. This separates him from the undead of true evil.
- He reclaims his name gradually: Hadran (Act I–II), Torven (Act III), Torven of the North (Act IV), and in full when he faces the Emperor (Act VII).
- He speaks at key story moments, plus short in-game lines: out of mana, full inventory, beating an intimidating enemy or a miniboss, and similar.

**Open**
- His full voice line list (the categories first, then the lines).
- Whether the magic rules hold up against the actual skills in the game.

## 5. Act I

**Decided**
- **The Refusal** is the canonical event that starts the uprising. Northern rebels are brought to the Grand Arena for execution, and Hadran is ordered to kill them. He recognizes his own people and refuses ("No."). A commander kills one prisoner. The dead man's body rises and kills the commander. This is retribution, not a celebration and not a new power. Torven never consciously decides to do it.
- For **other heroes**, Torven exists only as the spark of the uprising. They hear about it (a line like "the Gravekeeper has taken his freedom", wording to be written). After that he's gone from their story; he doesn't appear as an NPC.
- **Torven's first fight is story only.** The prisoners scatter and flee. The guards focus on Torven, and he makes quick work of them. There's no escort or defend mechanic.
- **The prisoners are gone for good.** They made the best of their chance and fled, and they don't come back later.
- The structure: each hero has 1–3 starting zones, then everyone converges at **the Underworks** (a junction where escapees gather) and shares the escape to **the Black Gate**.
- The escape is **improvised**, not planned in advance. Torven knows the tunnels from his years as a gravedigger.
- The act boss is Marius, the Black Jailer, unless something stronger comes up.

**Proposal (not agreed yet): Torven's zone order**
1. The Grand Arena: the Refusal and the first fight. *(Torven only)*
2. The Burial Grounds: his old workplace, and his route down. *(Torven only)*
3. The Underworks: the convergence point, possibly with Varro.
4. The Service Passages.
5. The Beast Pens: miniboss the Ivory Tusk.
6. The Execution Yard: miniboss Brakk or Septor.
7. The Abandoned Tunnels: the first signs of true evil.
8. The Old Aqueduct: undead beneath the capital.
9. The Imperial Checkpoints: miniboss Septor or Brakk.
10. The Black Gate: act boss Marius.

**Open**
- The zone order above, and whether to add optional subzones to bring it toward 12.
- Brakk and Septor were arena champions in v0.1. In an escape, they could be loyal gladiators who hunt the escapees for the Empire. Is that what they become?
- Varro's role at the Underworks (mentor to Torven, a stranger to other heroes?).
- How other heroes reach the Underworks, if the Burial Grounds is Torven's own route.

## 6. Dialogue and scenes

**Decided**
- No real cinematics. Everything happens **in the world**: interactable, but skippable.
- Forms used:
  - **Barks:** short lines in passing.
  - **Talk scenes:** walk to an NPC; a panel with portrait, name and line; tap to advance; can be skipped.
  - **Staged scenes:** the camera and characters act out key moments; skippable.
  - **Lore objects:** notes, plaques and statues to read or listen to.
- No text cards between zones.
- Whether the world pauses during a scene is decided per scene.
- Voice on key lines, plus whatever fits the moment, decided case by case. Dialogue stays short.

## 7. Other open points

- A new name for the Pontiff (v0.1's "Hadrian" is too close to Hadran).
- "Forsaken Explorers" is the name of a gameplay proposal (wandering rival NPCs). It clashes with the title and needs another name or a story role.
- Many v0.1 names are real Roman names (Cassian, Marius, Hadrian, Magnus, Severin). A naming pass is needed later.
- Act V's jump to a tropical island needs a reason the Empire is there.

## 8. Scope

One developer, working as a hobby. Keep it achievable: reuse and tweak existing bosses, enemies and environments wherever possible. Act I is the test of whether this approach holds up.
