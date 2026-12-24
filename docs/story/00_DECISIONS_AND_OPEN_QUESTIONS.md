# The Forsaken Ones: decisions so far and open questions

Status as of 24 December 2026, updated at the start of the detailed Act I implementation-design pass, after developing Marius and revising the Grand Arena opening. This is a handoff for continued story work. **Decided** means the developer (Marcel) chose it. **Open** means it still needs a decision. **Proposal** means a suggestion nobody has agreed to yet.

Earlier documents this builds on, and replaces where they differ:
- Campaign Design Document v0.1
- Torven Character Design
- Torven and Act I Narrative Update

The numbered earlier drafts are historical proposals. In particular, their descriptions of Torven rising to fame during Act I, the Grand Arena appearing late in the act, the planned escape, the non-playable opening fight, or Varro serving only as Torven’s mentor are superseded by this document. Older drafts that put a permanent hideout or map device in use during the campaign are also superseded: the hideout comes after the campaign. The other acts and their numbering remain provisional.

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
- **Writing rule for imperial antagonists:** opposition to the player does not automatically make a person evil. Many imperial soldiers, officers and allied gladiators believe they are doing the right thing or simply doing their job. Give them believable human motivations and dialogue; some may genuinely be cruel, but do not portray everyone that way. This does not excuse the Empire’s slavery or tyranny.

### The hidden purpose of the gladiators (author-facing lore; not known to the player at the start)

**Decided**
- The Empire has long known true evil exists. Throughout its history it has fought and contained these supernatural threats, keeping them at bay. It has long anticipated a time when they would grow too strong for its existing defenses.
- The gladiatorial schools and arenas have a secret purpose beyond public entertainment: to train fighters for the eventual war against true evil. The gladiators would be deployed against it when the time came and granted their freedom upon success.
- This is why even Torven, a famous veteran of roughly 20 years of arena fighting, was never released. Arena victories were not the condition for freedom; the impending fight against true evil was. The same hidden purpose applies to the other heroes.
- At the start of the campaign, true evil is growing stronger and containment is under strain. The Empire is approaching the time when it expects to call on its gladiators. Torven's uprising disrupts this plan at precisely the wrong time, costing the Empire the ability to rely on its trained gladiators.
- The Empire attempts to seal the lower tunnels to buy time against true evil. The fugitives sheltering in the Underworks are caught in the consequences. Torven is unaware of the hidden purpose and underlying threat; he initially only wants to live and escape.
- This explains the Empire's behavior but does **not** justify its tyranny, theft of children, or slavery. It has chosen to prepare a defense by denying other people freedom. Keep the two evils distinct; the Empire's human cruelty remains its own responsibility.
- The secret must be revealed later, not explained upfront. After the Empire has fallen, the formerly enslaved heroes confront the very supernatural evil they were trained to fight, now as free people making their own choice. That is the thematic bridge into the existing map-device endgame.

**Open / proposals**
- The timing and circumstances of the reveal, the extent of knowledge within the Empire, the original terms of the freedom promise and whether different leaders would actually honor it, what true evil is breaching, and the precise containment history.
- **Proposal:** public arena spectacles double as combat preparation. The Empire's leadership can assess fighters against different opponents and train them to adapt to unnatural threats. Quarantines, sealed ruins and lost expeditions are possible evidence of the longstanding containment effort; selection of captives from varied cultures for their combat and magical potential is a possible motivation, not an additional decided rule. Do not assume every soldier, overseer, spectator or gladiator knows the purpose.
- **Proposal:** around the middle of the campaign, possibly the imperial excavation/research chapter of v0.1, the hero discovers records exposing the real purpose of the arenas, including assessments under Torven's arena name Hadran. This is not a fixed chapter, cutscene or dialogue sequence. Aurel may later argue that his institutions were necessary to hold back darkness; no specific line is canon.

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
- **The hideout comes after the campaign.** It's the player's stable foothold against true evil in the endgame, not a base during the acts.
- **Every discovered town/safe place remains visitable throughout the campaign and endgame**, including the Underworks after Act I. Exact waypoint/portal/return mechanics remain open. No narrative event should permanently remove access to an established sanctuary merely to force progression.

**Open**
- With no hideout during the campaign, The Underworks is the working direction for the Act I return point/safe haven; later act sanctuaries and the exact town services (stash, trade, gem leveling, recovery, travel and return rules) remain open. Gold currently buys gem levels, passives and skill slots at hideout NPCs. Do not change these mechanics without approval.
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
- Each hero has their own short starting zones before the campaign converges. All heroes must have the **same number of zones, of roughly the same length**. Develop the other heroes’ specific routes when we get to them. Torven has two introductory zones and the current Act I outline has ten shared zones (12 total). Other heroes should have equivalent counts and length; their specific introductions remain for later design.

**Open**
- The other heroes (concepts, origins, voices).

## 4. Hero 01: Torven

**Decided**
- Birth name **Torven**. Arena name **Hadran, the Gravekeeper**. Hadran stays.
- About 43 years old. Born in a small fishing settlement in the northern fjords. His father tended the burial grounds.
- His people resisted the Empire. He was captured as a child and taken south into slavery.
- He was put to work burying slaves. He found a **skill gem among the belongings of a dead slave**, hid it and taught himself death and bone magic. Nobody taught him.
- After using his magic to defend a fellow slave who was being beaten, he was sold to a gladiator school by **Cassian**. Cassian saw an investment, not a threat.
- Around 20 years in the arena. Feared and famous: the crowds can't stop watching, and fellow gladiators cheer his wins but keep their distance. His freedom was withheld because the gladiators were being prepared for the Empire's eventual fight against true evil; he does not know this when he escapes (see the hidden purpose in section 1).
- Look: the existing gaunt, bearded mage with a hood and robes.
- Personality: **tired and blunt**, but also compassionate, pragmatic, quietly defiant, and capable of understated humour.
- He treats the dead he raises **with respect, and it bothers him**. "The dead are not his servants. They are his responsibility." What he raises, he lays back to rest. He does not apologize every time he casts.
- His magic rules: he conjures bone from energy, raises empty bodies (no souls recalled or trapped), and channels leftover spiritual energy. This separates him from the undead of true evil.
- When hostile undead stand in his way, he tries to do right by the deceased in the way he immediately knows how: putting their animated remains back to rest. He respects that they once lived. Fighting them is not contempt for the dead, nor does he know the exact cause of every form of undeath or whether it involves a soul. His own magic does not recall souls; raising remains even after defeating an undead is still morally uncomfortable rather than something to trivialize. He acts as best he can with incomplete knowledge. Keep any reaction brief and characterful; no repeated apologies or mandatory hesitation during normal combat.
- He reclaims his name gradually: Hadran (Act I–II), Torven (Act III), Torven of the North (Act IV), and in full when he faces the Emperor (Act VII).
- He speaks at key story moments, plus short in-game lines: out of mana, full inventory, beating an intimidating enemy or a miniboss, and similar.
- Timeline direction: he discovers the gem as a child and learns while growing up. He first uses it to defend himself and a fellow slave around age 18–22, trains to fight for 2–4 years and then spends roughly 20 years in the arena. The working example is age 12 for discovery, 20 for the incident, 23 for entering the arena and 43 at escape; exact ages other than the approximate present age are flexible.
- **Starting power:** he starts with one skill and one basic weapon. In the story this is the famous weapon he used as a gladiator; its white-tier beginner stats do not require a separate lore explanation. He retains his experience and finds stronger weapons as the game progresses. The rest of his gear and wealth are lost during Act I (see the Burial Grounds).
- A personal keepsake (not actual equippable gear) among his confiscated possessions can later return to him. It reminds him of his achievements and how far he has come, but also of the time, family and friends he has lost. He both wants to keep it and wants to get rid of it. Its loss on his escape is involuntary; a later reunion and dilemma over relinquishing it should bring this internal conflict to light.

**Open**
- His full voice line list (the categories first, then the lines).
- Whether the magic rules hold up against the actual skills in the game.
- The keepsake's exact identity, when and how he rediscovers it, and the circumstances of the later choice remain open. **Proposal:** a golden medallion awarded after his first major arena victory; Torven believes it was lost in the fire until he finds it again. He may have to surrender it to secure his survival, or choose to keep it and face a viable, more dangerous alternative. Neither choice should be morally superior. The developer suggested an optional outcome with a permanent character reward for either choice; the exact alternatives, rewards, balance and quest implementation are not decided. Candidate names: Unburdened (let go) and Unforgotten (keep). Safe passage from a smuggler is only an example, not canon.
- **Proposal:** some of his scattered former equipment could return as unique items, possibly an endgame set. Whether this is a formal item set, the specific items and bonuses remain open.

## 5. Act I

**Decided**
- **The Refusal** is the canonical event that starts the uprising. Northern rebels are brought to the Grand Arena for execution, and Hadran is ordered to kill them. He recognizes his own people and refuses ("No."). A commander kills one prisoner. The dead man's body rises and kills the commander. This is retribution, not a celebration and not a new power. Torven never consciously decides to do it.
- For **other heroes**, Torven exists only as the spark of the uprising. They hear about it (a line like "the Gravekeeper has taken his freedom", wording to be written). After that he's gone from their story; he doesn't appear as an NPC.
- **Torven’s first fight is playable.** The staged scene ends immediately after the commander dies, and the player takes control as the guards turn toward Torven. The prisoners scatter and flee. The first task is to kill the guards; a short voice line plays afterward, then the player moves to the Burial Grounds. There is no escort or defend mechanic. The fight is short and primarily serves the story and opening gameplay.
- The prisoners scatter and flee during the Grand Arena fight; they are not escorted or recruited as companions. **Updated:** the developer's later outline has some of the northern prisoners recaptured and executed by Marius in the Execution Yard. This supersedes the earlier 'gone for good' decision. Which/how many escape or are recaptured and the exact scene remain open.
- The structure: each hero has their own short introduction, then everyone converges at **the Underworks** (a junction where escapees gather) and shares the escape to **the Black Gate**. Each hero must have the same number of zones and roughly equivalent zone length; Torven’s two introduction zones are the reference.
- The escape is **improvised**, not planned in advance. Torven knows some of the tunnels from his years as a gravedigger, but stumbles into the forgotten lower Underworks by accident; he has not planned to use it as an escape route.
- The act boss is Marius, the Black Jailer. The latest outline introduces him in the Execution Yard, has him withdraw to the Black Gate, and ends with the hero taking his keys after defeating him.
- Varro is a respected veteran among the enslaved people, not exclusively Torven’s mentor. At the Underworks he helps organize the fugitives and establish a way out. He is familiar to Torven and may be a stranger to another hero; shared function, personalized dialogue. His exact dialogue, relationship details and encounter mechanics remain open.
- Keep the opening predominantly human. The Burial Grounds is quiet and not itself supernatural. The first external true-evil enemies appear in the pre-imperial ruins reached through the newly exposed passage at the Beast Pens (Zone 06). They are relatively harmless/easy encounters, an understated transition. The old mine's accidental supernatural breach is still the origin of the local threat; how the ruins and mine connect, and the precise location of the breach, remain open.

### Zone 01 — The Grand Arena (Torven only)

**Decided**
- A short, mostly scripted introduction with a playable first fight and short exit, not an ordinary full explorable combat zone.
- The northern prisoners are brought in for execution and curse Hadran in his native tongue. He gradually realizes what is happening and publicly refuses an arena order for the first time.
- The commander is **unnamed**, a supporting character who triggers the story. He enters with guards, who surround the prisoners. Torven warns him to leave them alone. The commander belittles his people and mocks his refusal, calls him weak, kills a prisoner and orders the others executed.
- Without consciously deciding, Torven uses the fallen prisoner's remains to kill the commander immediately. No new power, no celebration, no soul recalled. This is retribution: the body of the life the commander took becomes the instrument of his death. The previous staging had the body rise; the latest implementation-oriented direction is a bone spear from the fallen man (see below; exact visual still open).
- The guards turn on Torven and the player takes control immediately. The prisoners scatter and flee; there is no escort. Some are later recaptured in the Execution Yard. Kill the guards, hear a short closing bark, leave the arena for the Burial Grounds.

**Latest decisions / direction for the detailed implementation pass**
- Prefer the opening to start in the hallway connected to the arena, if scripted walking can be implemented reliably. The herald announces Hadran, and Torven walks onto the field as part of the staged scene; player control begins after the commander falls. Use the existing in-world, skippable staged scene approach rather than a separate cinematic.
- The dialogue must make Torven's specific reason for refusing immediately understandable to a new player: the condemned prisoners are his own people from the North. The herald can reveal both Torven's northern origins and the prisoners' identity, allowing both sides to realize the significance. The prisoners curse him in their native tongue; how to present/voice/subtitle this is open.
- Bone Spear is the current intended starting skill. The developer visual reference is an elongated, bone-shaped magical projectile, inspired by Diablo II's general skill archetype, not a requirement to reproduce its assets. In the Refusal, Torven instinctively summons the spear from the slain prisoner's remains to kill the commander, making the player's first combat power and the retribution connect. Exact scripted animation is open.
- **Unresolved magic question:** ordinary Bone Spear was previously defined as conjured bone from energy, without requiring a corpse. The latest narrative retribution uses the slain man's remains/death energy. Proposed solution: corpse-sourced spear in the staged scene only; normal gameplay skill usable without a corpse. This has not been approved by the developer. Do not silently change the magic rules or implement a corpse requirement before discussing it.

**Latest candidate script (all wording provisional)**
1. Hallway, crowd audible; herald announces: “Twenty years of victories! Born among the northern clans, raised to glory by our Empire! Hadran, the Gravekeeper!” Torven walks into the arena.
2. Prisoners arrive; herald: “Today, our champion delivers imperial justice to those who would defy us. Rebels from the northern fjords!” Torven recognizes them; they recognize his origin and speak in their native tongue: “A son of the North. Killing his own for their amusement.” / “Have you no shame?”
3. Commander: “Carry out the sentence, Gravekeeper.” Torven: “No.” Commander: “What did you say?” Torven: “I won't kill my own people.”
4. Commander and guards enter, surround prisoners. Preserve Torven's warning to leave them alone (exact words open). Commander: “Twenty years of service, and you're still one of them.” The commander kills one and orders “Execute the others.”
5. The bone spear forms from the fallen prisoner's remains and strikes the commander before he can react. Torven acts on instinct, no elaborate incantation, no celebration, no soul recalled. Guards turn, surviving prisoners scatter, player control begins immediately.
6. Short playable fight against ordinary imperial guards, followed by a closing bark and exit to Burial Grounds. Candidate: “The burial grounds. My things are still there.”

**Open / implementation proposals:** full final dialogue, exact scene and hallway staging, guard count (4–6 suggested only), compact fixed arena layout, duration, tutorial integration, audio and whether/how music is used. Skipping the staged scene should not skip the playable guards encounter (proposed). The introductory combat should be manageable; starting equipment is one basic weapon and one skill. Suggested sound cues: crowd, herald projection, chains/footsteps, gradual silence at refusal, brief magical impact, guard shouts, alarm bells and fading panic toward the quiet Burial Grounds. No escort mechanics or extra waves required. The player must understand the refusal before combat begins.

### Zone 02 — The Burial Grounds (Torven only)

**Decided**
- Torven returns to his former workplace. The cemetery is quiet: footsteps, rustling leaves and a very distant echo of the arena panic. No immediate combat or supernatural disturbance.
- His immediate goal is to retrieve weapons, armour, money and other valuables stored in his old gravedigger’s shed. The quest directs him to the shed, rather than an arbitrary point in the cemetery.
- Imperial authorities anticipated his route; the escape from the arena took time, and they knew his history and where he kept his belongings. They confiscated his possessions before he arrived and set an ambush.
- Soldiers attack from multiple sides as he approaches the shed’s door. **He never gains entry.** During the encounter a scripted volley of arrows sets the building on fire. Torven believes his possessions were destroyed. The proposed reveal is to withhold the fact that the shed was already empty from the player until later.
- After the ambush, Torven takes the path out of the cemetery, fighting imperial enemies along the way. While fleeing pursuing guards, he stumbles into a side passage and falls down into the forgotten lower Underworks; the guards consider the job done (see Zone 03). There is no requirement to recover gear from the burning building.
- His belongings are scattered across the world through sale, theft, dumping and people claiming them. They are not destroyed in the fire. The confiscated keepsake can later resurface (see Torven’s section).

**Open:** final quest names and voice lines, encounter layout and implementation (including the scripted fire), and whether any optional objects or tutorials are included. Suggested objective sequence: reach the shed, defeat the ambush, escape the cemetery, enter the Underworks. “Recover Your Belongings” and “Nothing Left to Lose” are candidate quest names only.

### Zone 03 — The Underworks (shared campaign convergence)

**Decided**
- Torven discovers the Underworks accidentally. While escaping the guards, he stumbles and falls down a side passage into the lower regions of the tunnels. The pursuing soldiers consider their job done (whether they explicitly assume he died is a proposed scene detail). His former work gave him knowledge of some passages, not this escape route.
- The Underworks is a forgotten, extensive network far below the more familiar passages, connected to many places and stretching wide beneath the capital. The Empire does not normally search it because it is a neglected and largely forgotten place. This explains why other heroes' different routes can converge here and why the fugitives can take refuge.
- Parts of the lower network were formerly mines. Somewhere in those old workings, an opening was accidentally created into true evil. Who opened it and when remain open; do not assume Torven's fall itself causes the breach. The player's first actual encounter with true evil is now placed in the pre-imperial ruins (Zone 06) connected to this lower network, rather than necessarily at the breach itself. The peaceful Burial Grounds and initial gathering place remain free of supernatural enemies. The Empire has long known about true evil; this is a discovery for the player, not for imperial leadership.
- The Underworks is the shared place where the escapees gather and the campaigns converge. It serves as the first shared temporary sanctuary/return point in Act I, distinct from the permanent hideout after the campaign. Varro helps organize the fugitives here; he is a respected veteran, not necessarily every hero's mentor.
- There are sick and wounded people sheltering here, with inadequate supplies. The shared community principle is **carry your weight where others cannot**: help according to ability. The hero can venture into unsafe passages when others cannot. Sanctuary must not be conditional on payment, combat ability or earning the right to exist there; the hero earns the community's respect through helping. The first shared quest direction is a medicine run, see Zone 04.
- Toward the end of Act I, imperial efforts to seal the lower tunnels threaten the sanctuary. The Empire is trying to buy time against growing true evil after the uprising disrupted its expected use of the gladiators. Torven does not know this underlying motive. The hero disrupts the broad sealing operation at the Old Aqueduct, and the Empire subsequently shifts to a narrower containment plan after finding the hero's trail through the cleared Old Mines (see the containment resolution below). The Underworks remains intact/visitable, while defeating the act boss grants escape through the Black Gate. The Empire need not discover the specific gathering chamber for the original broad closure to threaten it.

**Working direction / proposals**
- A secluded abandoned chamber in the extensive lower network is used as a temporary non-combat town. Varro, fleeing slaves, gladiators and possibly wounded refugees gather here. Returning to the sanctuary should not require fighting or escorting the refugees.
- The exact geography is open. One useful model: capital above, active upper service/drainage passages below, forgotten lower Underworks, and old mine workings with a supernatural breach deeper in or adjoining the network. Mines and later zones can be reached through different connections; the gathering chamber itself stays safe until threatened near the finale.
- A trader salvaging supplies, gem NPC, stash, recovery and quest/checkpoint functions are possible, but service availability, NPC identities, return travel and integration with existing mechanics are **open**.
- Optional scene/atmosphere: Torven sees firelight and hears people after the fall, follows them and meets Varro. The sanctuary may gain refugees and makeshift supplies over Act I through simple NPC/prop changes, not a town-building system.
- **Proposed, not final dialogue:** guard assumes Torven died in the fall; Torven dryly remarks “That'll hurt tomorrow.” On meeting Varro: “Hadran? How in the gods' names did you get down here?” / “Not the way I'd intended.”
- Exact location of the old mine breach remains open; it could be in or reached through the proposed Abandoned Tunnels, or a connected subzone. The mine breach predates the hero's arrival. The first true-evil enemies can be encountered in the connected pre-imperial ruins before the player reaches the breach; do not introduce supernatural enemies in the Burial Grounds or the safe gathering chamber.
- Exact act boss orders, Marius's knowledge of the hidden gladiator purpose, and physical means of sealing the tunnels remain open. Torven only knows that the people in the Underworks are endangered. The broad sealing operation is interrupted in Zone 08 and abandoned when imperial reinforcements can use narrower containment points (see below). A narrative threat rather than a real-time deadline or complex destruction system is a proposal; no actual timer has been agreed.
- The role of the selected hero in opening/clearing a route for other fugitives, and the fate of the group beyond Act I, are open. Avoid assuming escort or companion mechanics.

### Zone 04 — The Service Passages (first shared quest)

**Decided narrative and gameplay direction**
- Varro/the sanctuary asks the player to look for medicine and supplies for the sick and wounded. The lower passages contain old hiding places that people once lived in before collapses, being overrun or other unsafe conditions forced them to abandon the camps.
- The hero's first shared contribution is to retrieve supplies where others cannot safely go. This expresses mutual responsibility rather than a demand to earn shelter. This quest works for all heroes regardless of build, background or relationship with Varro.
- Include the approved atmospheric encounter: **a group of imperial guards stationed outside a seemingly insignificant sealed doorway**, not just one or two soldiers. Their audible conversation plays until the player gets too close or attacks, at which point it can be interrupted as they turn hostile. The door cannot be opened by the player; it is not a quest gate or a hidden-key puzzle. The player can wonder why it is guarded and continue onward. The exact detection, dialogue trigger and enemy count are open.
- The player encounters an imperial camp with supplies before reaching the abandoned shelter. In the expected story sequence, the hero initially avoids the camp to minimize exposure and continues to the old hiding place Varro indicated. That place is empty: no usable medicine remains. The hero reflects on the situation and decides not to return empty-handed to the sick and wounded who are waiting.
- The player returns to the camp, fights the soldiers and takes the medical supplies found there, hoping they will be sufficient. The supplies turn out to be more than enough when brought back to the Underworks.
- **Trader unlock:** the player can already sell loot to the sanctuary trader before this quest, but the trader is not willing to sell their own stock to the hero yet. The medicine run demonstrates that the hero is a worthwhile person to invest resources in. Completing it unlocks buying from the first vendor. The hero's former fame alone does not earn this trust. The exact stock, further rewards and merchant dialogue are open.
- **Early completion is explicitly supported.** Experienced players can attack the camp and recover the medicine before visiting the abandoned shelter, saving the detour and several minutes. Quest progression must recognize this and allow them to proceed with the recovered medicine without a forced visit to the empty shelter. First-time players following the proposed route get the full narrative discovery; veterans are rewarded for knowledge and exploration. Use short contextual dialogue for the early route, not a separate campaign or elaborate branching system.

**Working proposals / open**
- Expected objective sequence: speak to Varro about the medicine; explore the Service Passages; locate the abandoned shelter; investigate the camp after finding nothing; recover the medicine; return to the Underworks. The early route skips the empty-shelter requirement. “What Little Remains” is only a working quest name.
- Where the guarded doorway sits relative to the camp (same military presence or a separate nearby group) and the precise zone layout remain open. After the doorway encounter the player can move on; the medicine comes from the camp. Imperial patrols and ordinary scavenging beasts are possible; no true-evil enemies before the mine breach. No reputation gate to sanctuary, escort mechanic, medicine timer or detailed wounded-NPC simulation is required.
- Environmental details: old beds, cooking pots, empty supply crates, makeshift shelters, children's drawings and partially collapsed chambers. The clues may imply that people sheltered here before Torven's uprising; exact props and placement are open.
- **Preserve this dialogue idea for the guarded doorway; final wording not locked:** one soldier asks “Anything from below?”; another answers “Not since yesterday.”; the first replies “Good. Let's keep it that way.” This should be a short overheard exchange rather than an exposition scene. It belongs to the hidden-war clues below.
- Possible Torven barks (not finalized): avoiding camp, “No reason to stir up that lot”; finding the empty shelter, “Can't go back with nothing”; finding the medicine, “Hope that's enough”; early retrieval, “This should save me a trip.” Return dialogue may briefly acknowledge that the amount is sufficient, without unnecessary celebration.
- Emotional contrast: Torven was once applauded for taking lives; here a handful of people appreciate him for helping preserve them. His own people need not all be his literal northern kin; they are his fellow fugitives, and the same quest applies to other heroes. Keep the hero's decision to help character-driven. Final dialogue, exact quest NPCs, any extra reward and implementation remain open.

### Zone 05 — The Beast Pens (shared campaign)

**Decided narrative and gameplay direction**
- The fugitives cannot remain indefinitely in the Underworks because the danger is increasing. There are rumours/promises of rebel encampments beyond the capital, and the main story objective is to find safe passage out to reach them. The Beast Pens are believed to contain an exit from the tunnels (an access route used to bring animals in from outside is the working explanation).
- **Food and provisions are a separate optional quest.** The player is asked to help with supplies, but need not accept or complete this quest to progress. The main escape-route investigation brings them into the Beast Pens anyway. Food/provisions can be gathered in the zone (hunting animals and taking supplies are the suggested means), then handed in for a simple gold reward. No additional reward, reputation requirement, cooking system or food timer is implied.
- The player unknowingly enters the den of the **Ivory Tusk**, an enraged beast. Its awakening and charge close the pen's gate and trap the hero, forcing the first mandatory miniboss fight. The hero regrets having disturbed it but must fight to survive. It is not true evil or a malicious human antagonist; it is a distressed, dangerous animal.
- The fight itself destroys the potential exit. The player discovers a viable route, but the beast's rampage damages it and renders it unusable. This supersedes the earlier suggestion of discovering the exit already too heavily guarded. The setback is accidental, not a result of a player failure or a puzzle which could have been solved to avoid the main fight.
- During the Ivory Tusk's rampage, an old passage is also accidentally revealed, leading deeper/further into the caves. This becomes a new route to explore after the fight, rather than requiring the hero to abandon exploration and return to the sanctuary immediately. It did not create the mine breach or unleash true evil; that danger already existed. How the player returns to the Underworks and hands in the optional quest/reward is open. The player later learns that the Ivory Tusk was the Emperor's pet/prized beast.
- The reward for defeating the Ivory Tusk and reporting back is a choice of a skill gem or support gem from a small selection, offered with the sentiment that the hero likely has more use for it. The player can decline/skip the choice without special dialogue for acceptance or refusal. The exact giver, selection, timing and interface are open. Gold is the reward for the separate optional supply quest.
- The failed exit makes looking for another way out the next main-story goal.

**Working direction / open**
- The arena/beast holding areas may include escaped beasts, handlers, imperial soldiers, cages and provision stores. Beast combat is ordinary animal combat, not supernatural corruption. The Ivory Tusk being a great pale boar with charges and tusk sweeps is the earlier proposed design; precise model and mechanics remain open.
- Suggested staging: the potential exit is visible across the beast enclosure; Ivory Tusk's charge drops the entrance gate. During a scripted fight beat another charge damages a weakened support and the exit collapses. The player can return through the original or a smaller handler's passage after victory. No required dynamic destruction or alternate quest states. Exact staging, layout and combat timing remain open.
- No need to make the food objective necessary for the gem reward or main quest continuation. Optional quest mechanics, quantity of supplies, quest names and return/hand-in details remain open.
- Source of knowledge about the exit (e.g. escaped animal handler), the gem reward giver (e.g. someone who salvaged gems, possibly Iolan), how the beast's owner is revealed, and all final dialogue remain open.
- Example barks only: “Easy. I don't want this either.” / “Well. There goes that idea.” A hero may recognize the parallel between their captivity and the animal's; do not make explicit moral commentary mandatory for every hero.

### Zone 06 — The Abandoned Tunnels (working name; shared transitional zone)

**Decided narrative direction**
- The passage revealed during the Ivory Tusk fight leads deeper into the lower caves and tunnels, into ancient structures that predate the Empire as the hero knows it.
- In the first part of the zone, the player encounters clearly older architecture, skeletons/remains, ancient armour and ancient writing. The civilization, date, exact symbols, and meaning of the ruins remain unknown. Do not explain the entire history or reveal the hidden gladiator purpose here.
- The first actual external true-evil enemies appear here. These are relatively harmless/easy encounters rather than a dramatic new threat, and the player should not need to think twice about their power. Existing low-tier undead (especially skeletons; possible ghouls) are natural candidates. The zone is a transition, giving breathing room after the Ivory Tusk, not another major boss encounter.
- The hero's immediate goal is still finding a way out; the ancient ruins and undead are discovered along the way rather than becoming a mandatory lore investigation.
- Torven respects the deceased and tries to do right by them as best he knows how. He does not wish to harm the people they once were; putting hostile animated remains back to rest is the practical act of compassion available to him. He does not know what animates every form of undeath. Other heroes may interpret the beast and undead differently, with character-specific barks/reactions rather than altered combat mechanics.

**Open / proposals**
- Exact second part of the zone and connection to old mining infrastructure; possible next distinct zone is the old mines, but exact route, placement of the breach, and later zone order remain open. No decision that Torven or the Ivory Tusk opened the original supernatural breach.
- Exact enemy packs/layout and whether any optional lore objects are included. Keep this zone low-intensity, with no proposed required miniboss. Ancient statues, degraded stonework and newer imperial repairs layered over the old ruins are optional visual ideas.
- First undead encounter voice lines remain unfinalized. Candidate: “Who's keeping you from your rest?” Other possible short lines: “That's not my doing.” / “Rest now.” Do not repeat these after every undead kill; acknowledge his relationship briefly without impeding combat.
- Other heroes can have individual interpretations of the same scenes: some may view the Ivory Tusk as an obstacle with no regret, others may fear or be curious about undead. Torven's compassion is his own, not a requirement for every hero.

### Zone 07 — The Old Mines (working name; shared campaign)

**Decided narrative and gameplay direction**
- The next zone after the pre-imperial ruins is the Old Mines. Rather than being entirely abandoned, it contains scattered imperial personnel attempting to contain the danger below the capital.
- Personnel are guarding doors. Some call out and ask the hero to stop; others simply see an approaching fugitive as another threat and turn hostile. Their behavior should reflect the human-antagonist writing rule: they are performing a duty in a dangerous situation, not necessarily acting out of cruelty. Exact warning barks, detection and combat triggers are open.
- Unlike the inaccessible guarded doorway in the Service Passages, the guarded doors in the Old Mines **can be opened by the player**. One leads to the exit into the next zone; the others contain enemies that the imperial guards were trying to keep in. The rooms make the Empire's containment efforts apparent through gameplay without an explicit explanation of the hidden gladiator purpose.
- The hero is still seeking a route out, not undertaking a separate mission to fight true evil. This is a local discovery of an escalating problem, not a revelation of the full supernatural crisis or the Empire's secret preparations.

**Working direction / open**
- The old mining infrastructure could include mining tools, abandoned carts, old timber supports, lanterns and evidence of recent imperial activity. Ancient seals maintained with newer imperial materials and evidence of disturbances may appear here; exact placement of previously approved atmospheric clues remains open.
- The exact relationship between the doors, the accidental mining breach and older ruins remains open. Do not assume Torven or the player creates the original breach. Door encounters, enemy families/amounts, layout, whether the exit door is identifiable, optional rooms and any miniboss remain open. No need to impose a new lockdown timer, compulsory clearing of every room or companion AI.
- A candidate exit leads toward an old drainage system/the Old Aqueduct. The specific destination, zone order and passage geometry are not decided.
- Possible guard barks (not finalized): “Stop! You don't know what's in there.” / “Keep away from that door!” Some guards may be more worried about the threat behind them than the hero. Use this to pay off the earlier approved atmospheric clue without long dialogue.

### Zone 08 — The Old Aqueduct (shared campaign)

**Decided narrative direction**
- From the Old Mines the hero emerges into higher passages and reaches the Old Aqueduct. The aqueduct remains in use and heavily guarded because it supplies the capital with water.
- The hero initially searches for a way out of the capital, but the inhospitable mountains prevent meaningful passage. Reasoning that the guards must come from somewhere, the hero follows the old path beneath the aqueduct back in the other direction.
- The hero discovers a cohort of imperial soldiers with carts full of wood and pickaxes, preparing to seal the lower tunnels. Overheard lines such as “We have to seal these tunnels before it's too late” establish the danger. Keep final wording open.
- The hero understands that sealing those tunnels threatens the Underworks, not that the Empire is trying to contain true evil. The hero prevents this work party from carrying out the operation and reports back to the Underworks.
- The hero identifies the route the soldiers used as a way down from the hillside, and subsequently follows it toward the Execution Yard.

**Open / proposals:** exact geography, encounter mechanics (e.g. combat and interruption of the work party), return-to-sanctuary travel and quest objectives. Possible extra guard exchange: “What about the men still down there?” / “We've our orders.” The player should not be told the full strategic reason yet.

### Zone 09 — The Execution Yard (shared campaign)

**Decided narrative direction**
- The hero follows the road down the hillside and encounters Marius, who mercilessly executes recovered prisoners. For Torven, these are northern kin from the Grand Arena, whom he refused to execute. The earlier rule that all the prisoners disappear permanently is superseded; some were recaptured. Their precise number, identities and the fate of those who escaped remain open.
- Torven becomes angry at the execution, slips up and alerts Marius to his presence. Marius escapes/withdraws before the hero can confront him. The pursuit leads through the Outer District and Imperial Checkpoints to the Black Gate.
- The shared route should work for other heroes, but their reactions and motivations need not match Torven's personal grief or anger. How the execution is staged for other heroes is open; northern kin refers to Torven's people, not necessarily immediate family.

**Decided miniboss direction — Brakk, the Pit Hound (working name/title)**
- Brakk is the second mandatory miniboss of Act I, encountered in the Execution Yard after Marius is alerted and escapes. The encounter gives the hero a human combat milestone between the Ivory Tusk (Zone 05) and Marius (Zone 12).
- Brakk is a trained gladiator who remains loyal out of honour and conviction, not inherent cruelty. He believes continued service and fulfilling his obligations are the right way forward, possibly his best chance of eventually earning freedom.
- Marius brought Brakk to help confront what he believes is a growing true-evil emergency and promised Brakk freedom upon success. The working direction is that Marius told him part of the underlying truth to secure his service. Marius leaves Brakk to deal with the hero because he is not convinced the uprising alone explains the tunnel losses and has broader responsibilities for the capital's defense. Brakk does not expect to be left behind, but his sense of honour binds him to his duty. The precise truth disclosed, terms of the freedom promise, exact orders and whether Brakk initially realizes he has been abandoned are open. Do not reveal the full gladiator program to the player in Act I.
- The fight reflects two responses to the same enslavement: Torven refuses to wait for freedom, Brakk holds to his word. His motivation must remain credible even for other playable heroes who may not personally know him.
- **The confrontation is unavoidable and fatal.** Brakk cannot let the hero go: doing so would forsake his duty, and he believes he will surely die at the Empire's hands if he fails. No matter their shared past or mutual respect, only one of them can leave the field. This is a tragic clash of incompatible needs, not a recruit/spare/negotiation branch. The selected hero must defeat Brakk to continue. Convey the sense that circumstances have brought them here almost as if by fate, not that literal prophecy or divine destiny predetermined the fight.
- **Working age/history proposal:** Brakk could be an older veteran (around 45–50) who has shared years of captivity and combat with Torven. His honour may be the last thing he considers his own. Exact age, shared history and individual dialogue are still open; a younger ambitious gladiator could be a different character later.

**Open / proposals:** exact staged scene and dialogue, how the alert occurs without frustrating player agency, the rest of the zone's enemies, precise miniboss mechanics/weapon, death staging and any post-fight dialogue. The fatal outcome is established; do not make a spare option available merely to undercut the encounter's narrative premise. Combat ideas: deliberate heavy weapon attacks, sweeping strikes, defensive stances/counterattacks and aggressive final phase; no supernatural transformation. Marius understands himself as responsible for the capital's defense; his withdrawal reflects the wider emergency described in his character section, not necessarily fear of the hero. Exact orders and dialogue remain open. No dialogue is finalized.

### Zone 10 — The Outer District (shared campaign)

**Decided:** part of the pursuit of Marius toward the Black Gate.

**Proposal:** give the player a first view of the capital as a place where ordinary people live, not just an arena or military complex. Markets, barricades, homes and citizens frightened by unrest could show that not all imperial citizens view the escaped gladiators as liberators. Exact layout, encounters, objectives and dialogue remain open.

### Zone 11 — The Imperial Checkpoints (shared campaign)

**Decided:** the pursuit continues through the imperial checkpoints toward the Black Gate.

**Proposal:** increasingly organized resistance. With Brakk in Zone 09, a second loyal-gladiator fight here is not currently planned; Septor could be saved for a later act (not decided). Exact checkpoints, objectives, enemy groups and whether any optional encounter belongs here are open.

### Zone 12 — The Black Gate (shared campaign finale)

**Decided narrative direction**
- The hero corners Marius and defeats him at the Black Gate. The hero searches his body and takes his keys.
- The keys allow the hero and anyone else seeking freedom to leave the capital. They are a practical means of freedom, not a magical artifact. Exact implementation and how other fugitives use them are open; do not assume an escort system is required.
- The player achieves freedom at the end of Act I. The Underworks is also preserved through the containment resolution below, independently of Marius's death alone. All discovered sanctuaries remain visitable after their acts.

**Open / proposals:** precise act boss combat implementation, staging, final gate interaction, other fugitives' subsequent movements, Torven's final bark, scenery outside the gate, and transition into Act II. The boss's established character and combat direction are below.

### Marius, the Black Jailer — Act I boss

**Decided character direction**
- Marius is approximately **55–60 years old**: wise, disciplined and loyal, slower than many of his men but highly experienced and adaptive. His strength comes from knowing how to disrupt an opponent rather than overwhelming them through speed or constant offense.
- He comes from an important **royal bloodline** whose family has long fought and bled in service to the Empire. He was formally trained for military service and his defensive/control-focused magic from a young age. Serving the Empire is all he has ever known; age and experience taught him to adapt those trained abilities rather than depend on physical speed or aggression.
- Marius is the last in his family line. By defeating him at the Black Gate, the hero ends that bloodline and its long tradition of service. The exact family name, relation (if any) to the reigning imperial dynasty, reasons he is the last heir, and how the player learns this history are open. Do not equate important ancestry with a divine calling, magical genetic superiority, or an excuse for his actions unless separately established.
- The thematic contrast is with Torven: both have spent most of their lives being trained to serve the Empire, but Torven was enslaved and self-taught in magic, while Marius was raised within an important ruling family and formally trained to fulfill a lifelong duty. They are not morally equivalent; the difference in power and circumstances matters.
- He is the figure entrusted with sole responsibility for the defense of the capital, and by extension a crucial part of the Empire's defense. His fall causes a gradual deterioration in coordination and order, not an instantaneous collapse of the entire Empire or a guarantee that every imperial soldier stops following orders.
- He is particularly aware of the supernatural dangers facing the capital. The information he has during this crisis is that the hero escaped and his soldiers in the tunnels have been defeated. He suspects that true evil is responsible for at least some of the unfolding disaster; he is not convinced the hero is its entire cause. **He is unaware of the Underworks' existence.** The exact timing of reports/what he knows about the secret gladiator program beyond the necessary threat awareness remains open.
- He brought Brakk as part of his response to the suspected true-evil threat and promised him freedom upon success. He leaves Brakk behind to deal with the hero because he still believes a wider danger requires his attention. The promise's exact conditions and sincerity, and what he told Brakk, remain open. This is a strategic decision consistent with his belief that the capital must be defended, not necessarily a knowingly cruel betrayal for its own sake.
- He executes the recaptured prisoners without mercy in the Execution Yard and withdraws toward the Black Gate. His defense of civilization does not excuse the lives taken or the Empire's treatment of slaves. Do not write him as a possessed villain or a generic sadist.

**Decided combat identity**
- A patient, controlling, attritional boss. His tactical philosophy is to use the opponent's power against them, disrupt attacks, force the opponent to defend or reposition, and whittle them down instead of chaining brute-force attacks.
- He creates/spawns shields that reflect projectiles or block the hero from closing in on him. He uses area-of-effect attacks around himself that force the hero to keep their distance, and can pull the hero closer when he chooses. This applies to every hero and weapon archetype, not a bespoke anti-necromancer encounter.

**Open / design safeguards (proposals):** precise abilities, visuals, timers, damage, telegraphs, counterplay, phases and arena layout. Reflected attacks should be avoidable/readable rather than arbitrary one-shot punishment; shields should have meaningful gaps, durations or other counterplay for melee, bow and spellcasting. Pull/push/area attacks should create short repositioning decisions with attack windows, not indefinite denial of movement or damage. His magic was formally taught from youth as part of imperial service; the specific skill gems/relics or other means of channeling it, weapon/style and any summoned guards remain open. No supernatural transformation is required. Final dialogue and death scene remain open.

### Resolution — why the Underworks survives (author-facing lore, decided)

- The Empire initially intends a broad sealing operation because it cannot safely reach/contain the threat at its source in the lower mine network. It is trying to buy time as the supernatural threat grows and the expected gladiatorial forces are disrupted.
- The hero interrupts the work party in Zone 08, but that interruption alone is temporary. Do not depict the Empire as forgetting to send reinforcements or as permanently defeated by losing one party or Marius.
- When reinforcements investigate, they discover the remains of the imperial guards, opened containment doors, defeated undead and the hero's trail through the Old Mines. The trail reveals a traversable route and chambers previously too dangerous to reach. It is the hero's trail; the precise interpretation and evidence the soldiers find remain flexible.
- Because the hero has cleared enough of the immediate supernatural resistance, the imperial personnel can now access deeper, more targeted containment points and seal the affected sections. This story outcome must work with normal required progression, even if the player skips optional mine chambers; the exact necessary cleared route is an open encounter-design question. They abandon the original broad sealing plan in favour of containing the actual mine threat. The Underworks is not sealed, destroyed, or opened to an unrestricted supernatural incursion. No additional undocumented passage to true evil is needed to justify its continued accessibility.
- The hero does not intend to assist the Empire and does not initially know the hidden purpose of the gladiators. The irony is that, by fighting for their escape, the hero has done exactly what they were trained for: overcome a manifestation of true evil that ordinary imperial soldiers could not safely reach. Their actions inadvertently enable the Empire to contain it while preserving the fugitives' sanctuary. The event is not the final defeat of true evil.
- The Underworks remains a safe, visitable place throughout the rest of the game; exact long-term travel and how the isolation is maintained are implementation/design questions. The Black Gate keys secure freedom and escape, not a magical or absolute stop to the sealing operation.

**Open / proposals:** precise timing of the reinforcement investigation (including whether the information reaches Marius before his defeat; he does not know about the Underworks), the physical seals/doors and mine geography, how/when the player learns that the broad sealing work stopped, and whether an imperial report discovered later reveals the real reason. No required timer, additional emergency, or new mandatory gameplay system. Preserve the irony without explaining the gladiator secret in Act I.

### Act I atmosphere — foreshadow the hidden war (decided direction)

Do not reveal the gladiators' secret purpose or the full scale of the supernatural danger in Act I. Let the player encounter evidence of an organized response that does not make sense until later. These **five atmospheric clues are specifically approved and must be retained for later zone-by-zone writing**:

- Imperial soldiers guarding passages that appear to have no strategic importance. **Approved specific instance for Zone 04:** soldiers guarding an apparently insignificant sealed doorway, with a brief overheard exchange about unexplained activity below that stops when the player approaches too close or initiates combat. The doorway cannot be opened (see the Service Passages).
- Warnings about disturbances beneath the capital.
- Ancient seals maintained with surprisingly modern (imperial-era) equipment.
- Military orders referring to deployments that have been indefinitely postponed.
- Soldiers who are more frightened of what's beneath them than of the escaped gladiators. **Approved instance for Zone 07:** scattered imperial personnel guard openable doors containing threats; some warn the hero to stop, others react as to an additional threat. One door leads onward, others to contained enemies.

The exact placement, frequency and presentation of each clue remain open. Use environmental details, barks, orders, warnings, notes, props and enemy behavior; do not explain the mystery through long dialogue. The first actual encounter with true evil now takes place in the connected pre-imperial ruins (Zone 06), before the player necessarily discovers the old mine breach itself. Ordinary imperial enemies can show fear and uncertainty without becoming incompetent or knowing the full secret.

**Example, not locked dialogue:** Marius: “You have no idea what you're interfering with.” Torven: “I know what you're going to do.” The line should still make sense to a player on their first run; the later revelation can change how a returning player understands it.

**Current Act I outline (12 zones; narrative beats established, details still open)**

1. The Grand Arena: the Refusal and the first playable fight. *(Torven only)*
2. The Burial Grounds: recover his belongings, ambush, burning shed and escape. *(Torven only)*
3. The Underworks: the convergence point with Varro.
4. The Service Passages: first shared medicine-run quest; abandoned shelters and the approved guarded-doorway clue.
5. The Beast Pens: try an exit, mandatory Ivory Tusk encounter accidentally destroys it and exposes a deeper passage; optional food quest, gem choice reward.
6. The Abandoned Tunnels (working name): pre-imperial ruins and the first, easy undead encounters; transition deeper.
7. The Old Mines (working name): scattered imperial personnel trying to contain threats behind openable doors; find the door that leads onward.

8. The Old Aqueduct: mountains block escape; disrupt the sealing work party, report back and find the road down.
9. The Execution Yard: Marius executes recaptured prisoners; the hero alerts him and he withdraws, leaving Brakk (second mandatory miniboss) behind.
10. The Outer District: pursue Marius through the capital.
11. The Imperial Checkpoints: fight through organized resistance toward the gate.
12. The Black Gate: defeat Marius, take his keys, and open the way to freedom. The Underworks survives through the revised imperial containment plan.

**Human miniboss direction:** Brakk is established in the Execution Yard as a loyal, honour-bound gladiator. Septor, who may be protecting the life and status his arena career has earned him, remains a proposal for a later encounter. Do not portray either as inherently evil; exact characterization, combat and dialogue remain open.

**Open**
- Refine the established 12-zone outline, individual lengths and optional subzones; keep equivalent totals for every hero.
- Refine Brakk's exact knowledge, orders, motivations, combat and dialogue; decide whether/where Septor appears later. Do not treat either as inherently evil.
- Flesh out Varro’s role and dialogue, available services and exact sanctuary layout in the Underworks; finalize how it transitions into the Service Passages.
- Place the five atmospheric clues along the Act I route without prematurely revealing the secret. Decide the mine breach's exact geography, the physical targeted sealing method, Marius's specific orders/knowledge and how/when the containment resolution becomes apparent.
- How other heroes reach the Underworks, since the Burial Grounds is Torven’s own route.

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
- **Item lore is an approved recurring storytelling technique**, especially on unique items. Use short flavor texts to convey optional world history, character insights and connections without interrupting combat or requiring lengthy exposition. Existing lore-bearing items should be preserved and built upon. Marius's signet ring (family lineage) and Torven's recovered possessions are proposals; exact items, effects, names, flavor text and availability remain open.

## 7. Other open points

- A new name for the Pontiff (v0.1's "Hadrian" is too close to Hadran).
- "Forsaken Explorers" is the name of a gameplay proposal (wandering rival NPCs). It clashes with the title and needs another name or a story role.
- Many v0.1 names are real Roman names (Cassian, Marius, Hadrian, Magnus, Severin). A naming pass is needed later.
- Act V's jump to a tropical island needs a reason the Empire is there.

## 8. Scope

One developer, working as a hobby. Keep it achievable: reuse and tweak existing bosses, enemies and environments wherever possible. Act I is the test of whether this approach holds up.

**Agreed narrative workflow:** develop Act I one zone at a time: purpose, atmosphere, encounters, objectives, NPC dialogue and transition (only where relevant). Confirm the zone progression, flesh out enemies/minibosses and act boss, develop the staged scenes and objectives/dialogue triggers, then define voice-line categories and write/refine the actual lines. All twelve Act I zones now have a narrative direction, with varying detail. Marius's identity, royal lineage and combat direction are established; Brakk and Ivory Tusk are the two mandatory minibosses. The agreed next phase is an implementation-oriented pass through the twelve zones rather than outlining Act II before Act I is tested. For each zone, refine narrative, environment/props, enemy encounters, mandatory/optional quests and triggers, rewards, dialogue/staged scenes, environmental/item lore, checkpoints, entrance/exit conditions and audio where appropriate; resolve open decisions before building. **Current stopping point:** Zone 01 Grand Arena detailed scene draft, after the developer requested clearer northern kin recognition, hallway entrance and Bone Spear as the first skill. Next resolve the corpse-source versus ordinary gameplay Bone Spear distinction, settle dialogue/staging and then advance to Zone 02. The Underworks' exact services, the Service Passages implementation, Beast Pens fight details and final five zone encounters remain to be refined. Don't interrupt the ARPG with unnecessary exposition.
