# The Forsaken Ones
## Campaign Design Document — Draft v0.1

*They took your name. They took your childhood. They should have taken your life.*

**Purpose:** Standalone handoff for continued story development and implementation planning. This document consolidates the campaign proposal with the developer's supplied game context. All proposed names, lore, locations and encounters are provisional, not established canon. The developer's existing systems and explicit creative decisions take precedence.

## 0. Developer's brief and existing game

### Creative direction

- Working title: **The Forsaken Ones**.
- A Path of Exile-influenced ARPG, also influenced by Diablo II, with original setting, story, characters and assets.
- Setting: an original Roman-inspired fantasy world; recognizable Roman influences without reproducing historical Rome.
- Atmosphere: epic dark fantasy.
- Campaign length: five to ten acts, whichever best serves the story. The current proposal is seven.
- Each act should have 10–15 zones, sometimes with optional subzones for missions or minibosses.
- Player identity: different origins, shared enslavement. Children from all over the world are stolen by the Empire, made slaves and eventually gladiators. Gameplay begins with the adult protagonist.
- There are **no character classes**. Any character can use spellcasting, melee or bows. Weapons determine which skills can be used. Origins must never lock a character into an archetype.
- Act I: become a successful gladiator, gain notoriety and material comforts, but remain enslaved. Plan and execute an escape, achieving freedom at the end of the act.
- Two kinds of evil: the human Empire (including barbarian mercenaries who pursue the player), and true supernatural evil (undead, ghosts, demons, corrupted nature).
- During the campaign, true evil is an obstacle, not the primary target. After the Empire is defeated, it becomes the endgame focus, with remnants of the Empire still present.
- Character-driven storytelling, with short dialogue. The developer is working solo.
- Approved thematic idea: the Empire calls stolen children the Forsaken; eventually the name becomes the identity of the resistance, the Forsaken Ones.

### Existing and planned systems

| Area | Current status |
|---|---|
| Combat | Necromancy-themed spellcasting: auto-firing basic skill, special mana-cost skills, dash, life/mana flasks and portal. Support gems. |
| Planned combat | Bows, melee, elemental skills (fire, cold, earth, lightning). No classes. |
| Current monsters | Undead: ghouls, skeleton archers, leapers, lurkers and champions; normal, magic and rare variants. |
| Planned monsters | Humans, barbarians, beasts, demons, crystal creatures and constructs. |
| Existing boss | The Abbot. |
| Designed bosses | The Drowned Bishop, the Ossuary Engine and the Mother of Ash. Seven more boss concepts exist but were not yet supplied. |
| Environments | 18 zone types plus a crypt and hideout. Known examples: cursed tropical isle, flooded temple, drowned bog, jungle, frozen fjord, farmlands, pine forest, mushroom hollow, black cemetery, crystal cave, deep mine, frozen depths, sunken ruins and fallen city. Complete biome list not yet supplied. |
| Zone generation | Procedural layouts, randomly selected day/night and weather. |
| Towns/NPCs | One hideout with placeholder trader and gem NPC. No quest system yet. |
| Lore | No established lore beyond existing boss and unique item names, including Crown of the Uncounted, Red Rosary and Chainpriest's Mitts. |
| Progression | No character levels or XP yet. Gold purchases gem levels, passives and skill slots. Traditional leveling remains undecided. |
| Campaign rules | Checkpoints per zone; campaign death intended to be somewhat less punishing. |
| Endgame | Existing map device: select zone type, tier and modifiers; clear three zones and defeat a boss. Campaign minibosses return as map bosses. |
| Platform/scope | Currently a browser game for PC and phones, but platform may change. One developer; keep implementation achievable without artificially limiting the story. |

## 1. The foundation of the world

The world is dominated by the **Varellian Empire**, a military civilization that has conquered kingdoms, tribes and cultures over several centuries.

Its citizens enjoy paved roads, fortified cities, trade, public spectacles and relative security. Beyond that prosperity lies slavery, forced assimilation and the systematic destruction of conquered cultures.

Children taken from conquered territories are stripped of their names and heritage. They are entered into imperial records under a single designation:

**The Forsaken.**

Some become servants. Others become miners, soldiers or laborers. Those who demonstrate remarkable potential are sent to the gladiatorial schools.

You are one of them.

Years later, as an adult, you become a successful gladiator. You have wealth, recognition, access to weapons and the admiration of thousands.

Yet everything you possess can be taken from you. Your victories belong to the Empire. Your life belongs to your master.

Eventually, you decide that a life without freedom is not worth protecting.

### The two evils

| The Empire | True evil |
|---|---|
| Human cruelty | Supernatural corruption |
| Slavery and conquest | Undead and restless spirits |
| Imperial legions | Demonic entities |
| Barbarian mercenaries | Twisted nature |
| Religious persecution | Crystal creatures and ancient forces |
| Political and military power | Existential threats |

Neither evil needs to be responsible for the other. The Emperor should not secretly be a demon. The Empire should not be absolved of its crimes because it was manipulated by supernatural forces. Its tyranny is human.

What makes the setting interesting is that the Empire has occasionally managed to contain, exploit or suppress supernatural threats. Destroying its institutions has consequences, even when destroying them is justified.

That is where the endgame begins.

## 2. Main characters

A small cast of recurring characters supports character-driven storytelling without dozens of quest-givers.

- **Varro — The Old Gladiator:** Your mentor and fellow slave. He has survived the arena for decades and helps you plan your escape. He represents the life you might have lived had you accepted your chains. Visual direction: scarred older gladiator, weathered face and leather armor.
- **Maera — The Unbroken:** A former slave who runs a network of safe houses. She becomes the resistance's organizer and a recurring ally throughout the campaign. Visual direction: practical leather clothing and cloak.
- **Iolan — The Relic Keeper:** A scholar expelled from the imperial priesthood. He understands skill gems, supernatural corruption and ancient relics. He could become the existing gem NPC. Visual direction: elderly hooded occult scholar with relics.
- **Cassian — The Chainmaster:** The imperial officer responsible for recapturing escaped gladiators. He considers you stolen property and gradually becomes your personal nemesis. Visual direction: black steel armor, crimson cloak, stern middle-aged officer.
- **Emperor Aurel Voss — The Eternal Sovereign:** A charismatic, intelligent and ruthless ruler who genuinely believes that the Empire is the only thing preventing civilization from collapsing into barbarism. Visual direction: aging human ruler, black and gold armor, imperial laurel crown.

All names are working names. These characters would carry most of the campaign dialogue, reducing the number of NPCs needed.

## 3. Campaign overview

| Chapter | Title | Story progression |
|---|---|---|
| Act I — Enslavement | Chains of Glory | Fight for your life, become a champion and escape. |
| Act II — Survival | The Hunted | Escape the imperial manhunt and find sanctuary. |
| Act III — Awakening | The Forgotten Province | Discover the scale of imperial atrocities and join the resistance. |
| Act IV — Resistance | Oaths of Blood | Break the barbarian warlords' allegiance to the Empire. |
| Act V — Revelation | Beneath the Empire | Discover the ancient powers the Empire has exploited. |
| Act VI — Rebellion | An Empire Bleeds | Destroy the Empire's military infrastructure. |
| Act VII — Liberation | The Last Sovereign | Return to the capital and end the institution that enslaved you. |
| Endgame — Reckoning | Ashes of Dominion | Confront the horrors emerging from the fallen civilization. |

The scale increases naturally. At first, you fight for yourself. Then for those around you. Finally, for an entire civilization.

## 4. Detailed act and zone progression

These zone lists are designed around reusable environmental tilesets. A named zone does not necessarily require an entirely new biome.

### Act I — Chains of Glory

**Story:** Introduce the Empire through the eyes of someone who is simultaneously celebrated and owned.

The opening shows a brief memory of your capture as a child. The player's chosen background determines where they were taken from, but never restricts their abilities or weapons.

The playable story begins years later, with the adult protagonist about to enter their first major arena tournament.

**Visual direction:** Grand Roman-inspired gladiatorial arenas, torchlit underground prison cells, aqueducts and iron gates.

| Zone | Purpose |
|---|---|
| 1. The Slave Quarters | Introduction, trader and basic equipment. |
| 2. The Proving Grounds | Combat tutorial against arena opponents. |
| 3. The Pit | Your first official gladiatorial victory. |
| 4. The Beast Pens | Fight captured creatures. |
| 5. The Execution Yard | Survive a staged execution spectacle. |
| 6. The Grand Arena | Establish your reputation as a champion. |
| 7. The Gilded Cage | Return to your quarters and discover your fate. |
| 8. The Underworks | Begin the escape through restricted tunnels. |
| 9. The Old Aqueduct | Encounter undead beneath the capital. |
| 10. The Black Gate | Fight your way out of imperial territory. |

The arena fights take place over a period of months, indicated through short transitions. This avoids making the player's rise to fame feel as though it happened in a single afternoon.

**Minibosses**

- **Brakk, the Pit Hound** — A heavily scarred gladiator using a hooked weapon, lunging attacks and pulls.
- **The Ivory Tusk** — A monstrous armored boar with telegraphed charges and sweeping attacks.
- **Septor, the Gilded Champion** — An undefeated gladiator whose fighting style combines blocks, rapid counterattacks and aggressive melee combinations.

**Act boss: Marius, the Black Jailer**

The commander responsible for preventing escaped slaves from leaving the capital.

- Combat style: Heavy chain mace, sweeping attacks, ground slams and summoned imperial guards.
- Arena: A fortified gatehouse surrounded by iron cages.
- Visual direction: Black iron heavy armor and enormous chained mace.

> "You mistake applause for freedom."

After defeating him, the player steps beyond the city walls. For the first time since childhood, nobody owns them.

**Scope consideration:** The arena zones can share a single tileset with different layouts, enemies and encounter rules. The Slave Quarters and Gilded Cage could also be the same physical hub at different points in the chapter.

### Act II — The Hunted

**Story:** Freedom is obtained, but not yet secured. The Empire dispatches mercenary hunters to recapture its famous gladiator.

**Visual direction:** Misty pine forests, ruined roadside watchtowers, moonlit cemeteries and crypts.

| Zone | Purpose |
|---|---|
| 1. The Outer Marches | Escape the immediate vicinity of the capital. |
| 2. The King's Road | Evade imperial patrols. |
| 3. The Whispering Pines | Fight hunting parties and wild beasts. |
| 4. The Abandoned Watchtower | Discover a warrant for your capture. |
| 5. The Black Cemetery | Encounter significant undead activity. |
| 6. The Forgotten Crypt | Optional investigation into the restless dead. |
| 7. The Mushroom Hollow | Cross a corrupted natural environment. |
| 8. The Broken Crossing | Fight mercenary forces securing a river crossing. |
| 9. The Hunters' Encampment | Destroy the main pursuit operation. |
| 10. The Hidden Vale | Reach Maera's sanctuary. |

**Minibosses**

- **Korr, the Wolfmaster** — Barbarian tracker accompanied by hunting beasts. Commands them to surround and pursue the player.
- **The Abbot** — Existing boss, appearing in a crypt or ruined religious site. His lore could connect him to a disgraced religious order, provided that suits his existing design.
- **Veyra, the Thorn Widow** — A nature-corrupted creature that summons grasping roots and poisonous growths.

**Act boss: Hrold, the Iron Hound**

An imperial mercenary commander promised a fortune for bringing you back alive.

- Combat style: Sweeping axe attacks, charges, summoned hunting beasts and an enraged final phase.
- Arena: A fortified woodland encampment encountered before reaching sanctuary.
- Visual direction: Massive barbarian, iron armor, wolf fur cloak, two-handed axe.

**Story revelation:** You find imperial documents showing that the pursuit extends beyond you. Entire settlements have been ordered to surrender runaway slaves or face punishment. Your freedom has a cost that others are paying.

### Act III — The Forgotten Province

**Story:** Maera introduces you to the resistance. You intend to disappear, but witnessing the suffering of other Forsaken changes your mind.

**Visual direction:** Occupied farmlands, ruined villages, flooded temples and a burning provincial city.

| Zone | Purpose |
|---|---|
| 1. The Occupied Farmlands | Witness forced labor and military requisitions. |
| 2. The Ashen Hamlet | Discover a settlement destroyed for sheltering fugitives. |
| 3. The Tribute Road | Intercept imperial supplies. |
| 4. The Drowned Bog | Traverse a dangerous supernatural region. |
| 5. The Flooded Temple | Encounter the Drowned Bishop. |
| 6. The Refugee Hollow | Discover hidden survivors. |
| 7. The Slave Market | Attack an imperial trafficking outpost. |
| 8. The Provincial Prison | Free captured members of the resistance. |
| 9. The Occupied City | Fight through the governor's forces. |
| 10. The Governor's Citadel | End imperial rule over the province. |

**Minibosses**

- **Lucera, the Collector** — An imperial tax enforcer with shield-bearing soldiers, explosive projectiles and coordinated attack formations.
- **The Drowned Bishop** — Existing designed boss. His encounter becomes a supernatural obstacle on the route through submerged ruins, rather than the primary objective of the act.
- **Brennus, the Brandmaster** — A cruel overseer using heated iron weapons and fire-based attacks.

**Act boss: Governor Tiber Malrec**

An imperial governor who views the lives of his subjects as an accounting exercise.

- Combat style: Sword and shield, elite soldiers, volleys and area-denial attacks.
- Arena: The governor's fortified administrative palace.
- Visual direction: Ornate red and black armor, elite bodyguards.

Following his defeat, Maera begins calling the growing rebellion **the Forsaken Ones**.

The name spreads through the newly liberated province.

> "Let them remember what they called us."

### Act IV — Oaths of Blood

**Story:** The Empire relies on northern barbarian tribes for some of its most feared soldiers. You travel north to break that alliance.

Avoid portraying the barbarians as inherently evil. Their people were conquered generations ago, and their warlords gained privileges by offering soldiers to the Empire. The northern tribes are divided between those who support this arrangement and those who despise it.

**Visual direction:** Frozen fjords, burial mounds, icy underground ruins, mountain fortresses and barbarian war camps.

| Zone | Purpose |
|---|---|
| 1. The Northern Pines | Enter the barbarian territories. |
| 2. The Frozen Fjord | Fight coastal raiding parties. |
| 3. The Ravaged Village | Discover the consequences of tribal infighting. |
| 4. The Clansmen's Pass | Battle warriors loyal to the Empire. |
| 5. The Burial Mounds | Encounter ancestral spirits. |
| 6. The Frozen Depths | Navigate ancient ice-covered ruins. |
| 7. The Bloodstone Caverns | Encounter crystal creatures. |
| 8. The War Camps | Destroy mercenary recruitment camps. |
| 9. The Ironhold | Siege the warlord's stronghold. |
| 10. The Hall of Oaths | Confront the high warlord. |

**Minibosses**

- **Skarn, the Bonebreaker** — A barbarian berserker wielding two axes. Becomes faster as his health decreases.
- **The Pale Ancestor** — A restless spirit alternating between spectral melee attacks and waves of freezing energy.
- **The Shardheart** — A crystal creature that launches crystalline projectiles and grows dangerous formations across the arena.

**Act boss: Ragnor, the Oathbound**

A northern warlord who sacrificed his people's independence in exchange for imperial wealth and authority.

- Combat style: Two-handed warhammer, shockwaves, frost-infused attacks and alternating defensive and aggressive phases.
- Arena: A great timber-and-stone hall displaying the banners of defeated clans.
- Visual direction: Layered iron armor, fur mantle, colossal warhammer.

Following his defeat, the northern clans withdraw their support from the Empire. Some join the Forsaken Ones; others simply reclaim their independence. The rebellion is no longer a local problem.

### Act V — Beneath the Empire

**Story:** The Empire possesses enchanted weapons, animated constructs and unnatural sources of power. Iolan wants to discover where these come from.

The investigation takes you to a remote imperial excavation built upon the ruins of a civilization that existed long before the Empire.

**Visual direction:** Cursed tropical island, dense jungle, submerged ruins, mines and ancient crystal-powered mechanisms.

| Zone | Purpose |
|---|---|
| 1. The Forsaken Coast | Arrive at a remote imperial territory. |
| 2. The Cursed Isle | Encounter aggressive wildlife and corruption. |
| 3. The Hollow Jungle | Discover abandoned excavation camps. |
| 4. The Sunken Ruins | Explore remnants of the ancient civilization. |
| 5. The Excavation Site | Fight imperial researchers and guards. |
| 6. The Crystal Cave | Encounter concentrated crystal corruption. |
| 7. The Deep Mine | Follow imperial supply tunnels underground. |
| 8. The Boneworks | Discover the Empire's artificial guardians. |
| 9. The Sealed Sanctum | Find evidence of ancient containment systems. |
| 10. The Chamber of Command | Stop the imperial extraction operation. |

**Minibosses**

- **The Verdant Maw** — A massive jungle creature using poisonous spores, roots and summoned beasts.
- **The Ossuary Engine** — Existing designed boss. It guards the Boneworks, where an imperial expedition has attempted to manipulate ancient magic.
- **The Faceless Custodian** — An ancient construct that uses rotating energy attacks, geometric hazards and protective shields.

**Act boss: Severin, the Imperial Arcanist**

The architect of the Empire's supernatural weapons program.

- Combat style: Lightning, animated constructs, crystal barriers and unstable magical attacks.
- Arena: An ancient power chamber retrofitted with imperial machinery.
- Visual direction: Ornate black robes, gold detailing and a crystal staff.

**Endgame revelation:** The ancient civilization constructed a network of devices capable of opening passages to distant, forgotten and corrupted places.

The Empire discovered how to operate this network, but never fully understood it.

Iolan salvages a dormant device and brings it to your hideout. **This becomes the existing map device.**

It could remain inaccessible until the campaign ends, or serve as the introduction to a small number of optional encounters before then.

### Act VI — An Empire Bleeds

**Story:** With its northern mercenaries gone and its supernatural weapons program damaged, the Empire is vulnerable.

The Forsaken Ones launch an offensive against the imperial heartlands. Your role is not to command thousands of soldiers through complicated military systems, but to break the strongholds preventing the rebellion from advancing.

**Visual direction:** Scorched farmlands, smoky battlefields, burning fortresses, foundries and a fallen city.

| Zone | Purpose |
|---|---|
| 1. The Scorched Farmlands | Enter the war-torn heartlands. |
| 2. The Broken Legion | Fight surviving imperial formations. |
| 3. The Supply Depot | Destroy the army's provisions. |
| 4. The Field of Ash | Encounter the supernatural consequences of war. |
| 5. The Burned Sanctuary | Investigate a spreading corruption. |
| 6. The Imperial Foundry | Destroy weapons manufacturing. |
| 7. The Siegeworks | Battle constructs and engineers. |
| 8. The Fallen City | Liberate an occupied urban district. |
| 9. The Crimson Fortress | Assault the imperial command center. |
| 10. The War Chamber | Defeat the Empire's supreme general. |

**Minibosses**

- **Decima, the Siege Artisan** — An engineer commanding defensive artillery and mechanical constructs.
- **The Mother of Ash** — Existing designed boss. An encounter that demonstrates how supernatural horrors thrive in regions devastated by human warfare.
- **Vorak, the Last Mercenary** — A barbarian champion who refuses to abandon the Empire even after the collapse of his warlord's alliance.

**Act boss: General Cassian, the Chainmaster**

The officer responsible for the Empire's attempts to recapture you since Act I.

- Combat style: Spear thrusts, shield charges, ranged soldier formations and a relentless final duel.
- Arena: An imperial war chamber overlooking the battlefield.
- Visual direction: Blackened plate armor, red cloak, spear and shield.

Cassian has despised the player throughout the campaign. His hatred has nothing to do with prophecy or magic. You humiliated him. A slave escaped his authority and inspired an uprising that shook the Empire.

> Cassian: "You were given everything."
>
> Player: "Everything except a choice."

His death breaks the Empire's remaining organized military resistance. The road to the capital is open.

### Act VII — The Last Sovereign

**Story:** Return to the city where your enslavement began.

The capital should feel familiar. Areas from Act I can be reused with destroyed architecture, barricades, different enemies and a completely different emotional meaning.

**Visual direction:** Monumental burning capital, abandoned arena, black marble, gold and crimson imperial throne room.

| Zone | Purpose |
|---|---|
| 1. The Black Gate | Return through the gate you escaped. |
| 2. The Outer District | Fight the Empire's remaining loyalists. |
| 3. The Burning Forum | Witness the collapse of imperial authority. |
| 4. The Slave Quarters | Free those still held captive. |
| 5. The Fallen Arena | Return to the site of your former glory. |
| 6. The Temple of Dominion | Confront the imperial priesthood. |
| 7. The Noble District | Break through the loyalist defenses. |
| 8. The Palace Gardens | Fight corrupted guardians and royal soldiers. |
| 9. The Eternal Palace | Defeat the Emperor's personal guard. |
| 10. The Throne of Varellia | Confront the Emperor. |

**Minibosses**

- **Magnus, the Last Champion** — A celebrated gladiator who chose loyalty to the Empire over freedom. A mechanically fair duel reflecting your own journey.
- **Pontiff Hadrian, the Crown's Voice** — The leader of the imperial priesthood. Uses sacred fire, protective wards and summoned guardians.
- **The Golden Sentinel** — An ancient construct adapted to guard the imperial palace. Uses powerful physical attacks combined with beams of magical energy.

**Final campaign boss: Aurel Voss, the Eternal Sovereign**

Aurel's strength comes from a lifetime of military experience, enchanted equipment and access to ancient imperial relics.

He is not a demon. He is not under possession. He is a man who believes his actions were necessary.

- **Phase 1 — The Sovereign:** Calculated sword attacks, defensive magic and powerful counterattacks.
- **Phase 2 — The Empire:** Ancient artifacts empower his attacks, accompanied by the last members of his imperial guard.
- **Phase 3 — The Man:** His magical defenses collapse. Cornered, wounded and unable to rely on his institutions, he fights a desperate final duel.

His final words:

> "Without us, there will be nothing but darkness."

He dies. The throne stands empty. The Forsaken Ones have won.

For the first time, you possess the freedom to decide what comes next.

## 5. Endgame — Ashes of Dominion

The defeat of the Empire does not end the game. It changes what the game is about.

The campaign was a struggle for freedom. The endgame is a struggle to preserve it.

### The aftermath

Three major developments occur following the Emperor's death:

- **Imperial remnants:** Surviving generals, nobles and religious leaders establish their own territories, each claiming to be the legitimate successor to the Empire.
- **Failing containment:** Ancient wards and sanctuaries maintained or exploited by the Empire begin to fail.
- **The spreading darkness:** Demons, undead, spirits and corrupted nature expand into territories devastated by the war.

Importantly, these supernatural forces are not all servants of a single greater villain. They have their own origins, motivations and territories. This gives the developer freedom to introduce new endgame content without constantly rewriting the mythology.

### The map device — The Meridian

The ancient device recovered in Act V can locate regions affected by intense supernatural disturbances and open passages into them.

Iolan repairs it and installs it within your hideout after the campaign.

The existing three-zone progression fits perfectly:

1. **The Meridian:** Select zone type, tier and modifiers.
2. **Zone 1 — The Outskirts:** Enter the affected region and clear its inhabitants.
3. **Zone 2 — The Infestation:** Encounter stronger monsters and greater corruption.
4. **Zone 3 — The Source:** Confront the manifestation responsible for the disturbance.
5. **Map boss:** Rewards, higher-tier progression and rare encounter opportunities.

There is no need to change the existing system. This simply gives it a narrative purpose.

### Endgame factions and threats

| Faction | Lore and enemy families |
|---|---|
| **The Restless Dead** | Undead armies gathering around ancient burial grounds, abandoned settlements and battlefields. Ghouls, skeletons, champions, leapers and lurkers. |
| **The Infernal Host** | Demonic entities drawn to regions of suffering, destruction and unstable magic. Demons, hellbeasts and possessed creatures. |
| **The Wild Rot** | Nature reclaiming civilization through unchecked supernatural growth. Corrupted beasts, plants, fungal creatures and living roots. |
| **The Awakened** | Ancient constructs and crystalline organisms emerging from forgotten ruins. Constructs, crystal creatures and sentinels. |
| **The Broken Legions** | Imperial survivors attempting to reclaim their former power. Some resort to forbidden magic, while others simply continue their conquest. Legionaries, mercenaries, deserters and imperial sorcerers. |

### Example map modifiers

| Modifier | Effect |
|---|---|
| The Unburied | Additional undead monsters. |
| Imperial Remnants | Additional human and barbarian encounters. |
| Blood Oath | Rare monsters become enraged when nearby allies die. |
| Restless Soil | Slain monsters can spawn hostile spirits. |
| Infernal Breach | Demonic reinforcements appear. |
| Encroaching Wilds | Additional hostile plants and beasts. |
| Crystal Infestation | Monsters generate dangerous crystal formations. |
| Unhallowed Ground | Reduced player recovery. |
| Echoes of War | Additional elite encounters. |
| Crown's Wrath | Map bosses gain additional abilities. |

These are proposed modifiers, not requirements. Start with straightforward statistical modifiers and introduce more complex ones over time.

### Returning campaign bosses

Reusing act minibosses as map bosses is excellent for development efficiency.

For supernatural bosses, the Meridian could reach places where lingering magical impressions manifest as physical creatures. Iolan calls these manifestations **Echoes**.

For human bosses, some map encounters could feature successors, survivors or supernatural echoes rather than suggesting that every person you killed inexplicably returned to life.

Higher-tier variants could include:

- The Abbot → **The Unhallowed Abbot**
- The Drowned Bishop → **The Bishop of the Sunken Throne**
- The Ossuary Engine → **The Ascended Ossuary**
- The Mother of Ash → **The Ever-Burning Mother**
- Hrold, the Iron Hound → **The Hound of the Fallen Crown**

Reuse the original boss models, but introduce new attacks, modifiers, additional phases or combinations of existing mechanics.

### Pinnacle endgame bosses

Eventually, the player could discover the sources behind the different supernatural threats.

- **The King Beneath:** An ancient dead monarch whose kingdom was buried beneath the foundations of human civilization. Visual direction: skeletal monarch, enormous crown, necropolis.
- **Malzareth, the First Flame:** A demonic entity that feeds upon the destruction of civilizations. Visual direction: colossal obsidian demon with wings and molten fire.
- **The Root Sovereign:** A primordial intelligence that considers civilization a disease. Visual direction: colossal corrupted tree creature, antlers and roots.
- **The Architect of Glass:** A surviving creation of the civilization responsible for the Meridian network. Visual direction: ancient geometric crystalline construct with a magical core.

These need not all be available at launch. Each could serve as the foundation for a future content update, with its own map modifiers, monsters, unique items and boss progression.

## 6. Connecting existing systems to the story

### Character origins

Because the game is classless, separate character origin entirely from character power.

Possible backgrounds:

- **The Highland Child** — Taken from a conquered northern tribe.
- **The Island Child** — Taken from a coastal settlement during imperial expansion.
- **The Farmer's Child** — Enslaved after their village failed to pay imperial tribute.
- **The Nomad's Child** — Captured during a campaign against wandering peoples.
- **The Noble's Child** — Taken after their family resisted imperial rule.

Each origin could receive a short introductory text and occasional personalized dialogue.

No exclusive skills. No attribute restrictions. No forced archetypes.

### Skill gems

Skill gems could be crystallized remnants of ancient magic, discovered by the Empire during its excavations. Different weapons allow the wielder to channel different forms of that magic.

This accommodates the weapon-dependent system and gives a believable reason why a former gladiator can become a powerful necromancer, warrior or elemental spellcaster.

The Empire prizes magical gladiators because their abilities make for spectacular entertainment.

### Gold-based progression

There are thematic implications of not having traditional character experience levels.

As a slave, your winnings buy you better equipment and training, but they cannot purchase freedom. Once you escape, those resources become your means of deciding your own future.

The entire campaign can be written around this progression without committing to whether traditional levels will be introduced later.

Zone difficulty could be based on campaign progression, while map tiers determine endgame scaling.

### Existing unique items

Give important unique items short flavor texts that reveal something about the world.

**Crown of the Uncounted**

*They recorded every coin, every blade and every acre of land. They never recorded the names of those who built their empire.*

**Red Rosary**

*One bead for every prayer. One prayer for every soul the gods had abandoned.*

**Chainpriest's Mitts**

*The priest blessed the chains before fastening them. Such was the mercy of the Empire.*

Unique items can become one of the primary storytelling tools without requiring cinematics, extensive dialogue or additional zones.

## 7. Keeping development achievable

Treat each named zone as a combination of existing components rather than an entirely new environment.

| Content | Proposed scope |
|---|---:|
| Campaign acts | 7 |
| Named campaign zones | 70 |
| Campaign miniboss encounters | 21 |
| Major act bosses | 7 |
| Pinnacle endgame bosses | 4 initially envisioned |
| Core recurring NPCs | 5 |
| Persistent hideout | 1 |

Several encounters could share enemy models, animations and abilities. The existing Abbot, Drowned Bishop, Ossuary Engine and Mother of Ash are included within the proposed campaign, rather than being additional bosses on top of it.

Recommendations:

- **One persistent hideout** that gains new NPCs and changes visually as the campaign progresses.
- **One main quest per act**, divided into objectives completed through zone progression.
- **Optional subzones** containing minibosses, lore, unique rewards or rescued NPCs.
- **Short conversations** at important milestones, typically two to six lines.
- **Text and environmental storytelling** instead of expensive cinematics.
- **Biome reuse with meaningful changes**, especially when revisiting the capital.
- **Random weather and time of day** retained in most zones, with fixed conditions only for a few important narrative encounters.

You also don't need to implement all seven acts at once. The first two acts could already deliver a satisfying miniature story: enslavement, escape, pursuit and sanctuary.

## 8. The narrative identity

Five creative rules:

1. The player is not a chosen one. They become extraordinary through their own actions.
2. The Empire's cruelty is human, not the result of demonic possession.
3. Freedom is the central motivation for the campaign.
4. The supernatural world is older and larger than the Empire.
5. The Forsaken Ones begins as a designation of shame and ends as a name of defiance.

The emotional journey:

| Chapter | Motivation |
|---|---|
| Act I | I want my freedom. |
| Act II | I want to survive. |
| Act III | Others deserve freedom too. |
| Act IV | We are not alone. |
| Act V | The Empire has secrets. |
| Act VI | The Empire can fall. |
| Act VII | We will never kneel again. |
| Endgame | We must protect what we fought for. |

## 9. Next steps and open decisions

This is Campaign Draft v0.1, not established canon.

The proposal takes creative liberties with the Empire's name, the characters, the ancient civilization, the seven-act structure and the placement of existing bosses. Their actual appearances, abilities and designs were not yet provided. Those roles can easily be adjusted.

Before further refining the campaign, obtain from the developer:

- The Abbot's appearance and combat mechanics.
- Designs for the Drowned Bishop, Ossuary Engine and Mother of Ash.
- The seven other boss concepts.
- The complete list of 18 existing zone types.
- Screenshots or a snapshot of the game, if available.
- Any additional project constraints or established decisions.

Review the existing project and refine this campaign around its assets rather than inventing things that unnecessarily increase the workload. Preserve the existing game mechanics unless the developer explicitly approves changes.

Then develop Act I in full: the opening story, gladiatorial progression, zone connections, quests, NPC dialogue, boss encounters and escape.

The Forsaken Ones can establish its own identity within the ARPG genre because the player does not begin as a hero destined to save humanity.

**They begin as someone who simply refuses to be owned.**
