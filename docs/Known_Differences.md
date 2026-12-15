# Known Differences

The game's item texts are short, and some of them don't match what the game really does. This page lists every mismatch found so far, likely bugs, and content that is in the game files but can't be reached.

How sure each entry is:

- **Tested**: measured in a real run or seen in the running game.
- **Code**: the rule was read in the game code.
- **Code, untested**: read in the code, but worth confirming by playing.
- **Unverified**: a reasoned guess. Part of it could not be followed in the code.

Numbers are for level 1 unless a level is given.

## Text and game disagree

### Damage, crits and elements

| Item | Text says | Game does | Sure? | Page |
|---|---|---|---|---|
| Time Ring | Damage over time +250% | The delayed 95% of the hit is x2.5 (that is +150%). A whole time hit deals x2.425, not x3.5. Measured: 1,111 damage without the ring, 2,692 with it. | Tested | [Time Ring](Time_Ring.md) |
| Critical Blast | Explosion deals 35 per level | 40 per level | Code | [Critical Blast](Critical_Blast.md) |
| Lightning Aura | 50 lightning stacks per level | 200 per level. The other auras do apply 50. | Code | [Lightning Aura](Lightning_Aura.md) |
| Shockwave | Hits all **visible** enemies | Hits every enemy within 200 m, also behind walls | Code | [Shockwave](Shockwave.md) |
| AOE Ring | Affects all damage sources | Only your own area damage, and not Hazard damage (such as explosive barrels) | Code | [AOE Ring](AOE_Ring.md) |
| Ring Of Luck | All chance-based perks and totems | Only 12 perks and 3 totems. Not [Driller](Driller.md), [Scavenger](Scavenger.md) or [Streamer Loot](Streamer_Loot.md). | Code | [Ring Of Luck](Ring_Of_Luck.md) |

### Weapons and shots

| Item | Text says | Game does | Sure? | Page |
|---|---|---|---|---|
| Fast Shot | +25% falloff range per level | x1.17, x1.32, x1.46, x1.58, x1.70 at levels 1-5. It also adds 25% gravity per level, which the text leaves out. | Code | [Fast Shot](Fast_Shot.md) |
| Knockback Shot | Knockback +100% per level | Adds a flat 500 + 100 x level x your weapon's [trigger multiplier](Weapon_Mods.md#trigger-chances), then x2.5 if that multiplier is above 5 | Code | [Knockback Shot](Knockback_Shot.md) |
| Big Shot | +50% size per level | Each level adds less: +50%, +97%, +141%, +183%, +222% at levels 1-5. The damage bonus is right. | Code | [Big Shot](Big_Shot.md) |
| Big Ability | +50% size per level | Same shrinking curve as Big Shot. The damage bonus is right. | Code | [Big Ability](Big_Ability.md) |
| Ring Of Power | Fire rate -80% | Takes 0.8 off the sum of your fire-rate bonuses. With +100% fire rate you shoot at x1.2, not x0.4. | Code | [Ring Of Power](Ring_Of_Power.md) |
| Adrenaline Amulet | Fire rate and reload +25% for 6 s after a kill | Fire rate: as written. Reload: 25% faster **all the time**, no kill needed. | Code, untested | [Adrenaline Amulet](Adrenaline_Amulet.md) |
| Sonic Boom | Hits nearby enemies | Reaches 50 m | Code, untested | [Sonic Boom](Sonic_Boom.md) |
| Escalating Shot | Fire rate -33% | -34% (x0.66) | Code | [Escalating Shot](Escalating_Shot.md) |
| Burst Rifle | Heavy hitting | 3 damage per bullet | Data | [Burst Rifle](Burst_Rifle.md) |
| Katana | A forward slash | Hits everything around the blade, probably also enemies beside or behind you | Code, untested | [Katana](Katana.md) |
| Dagger | (one swing) | One swing hits **5 times** | Animation data, untested | [Dagger](Dagger.md) |
| Katana | (one swing) | One swing hits **4 times** | Animation data, untested | [Katana](Katana.md) |

### Defence, turrets and cooldowns

| Item | Text says | Game does | Sure? | Page |
|---|---|---|---|---|
| Ring Of Healthy Turrets | Turret health +200% | Health x2 (that is +100%). Turrets last about 16 s instead of 8 s. | Code, untested | [Ring Of Healthy Turrets](Ring_Of_Healthy_Turrets.md) |
| Armor | Each plate blocks one hit, whatever its size | A plate has 100 health. One huge hit is fully absorbed, but a plate can also absorb several small hits before it breaks. | Code | [Armor](Armor.md) |
| Ring Of Parrying | Heals when you parry with a dash | Also heals when your block chance blocks a hit | Code, untested | [Ring Of Parrying](Ring_Of_Parrying.md) |
| Ring Of Destruction | Resets all cooldowns | Resets ability, melee and reload. Not the dash, and not item cooldowns such as auras and storms. | Code | [Ring Of Destruction](Ring_Of_Destruction.md) |

### Loot, shops and portals

| Item | Text says | Game does | Sure? | Page |
|---|---|---|---|---|
| Snatcher | The ring around you shows 25 m | Kills count only within 20 m | Code | [Snatcher](Snatcher.md) |
| Quality Shipments | 12% for a Big chest and 1.2% for a Gigantic one | The 1.2% is rolled only after the 12% succeeded, so about 0.14% of chests become Gigantic | Code | [Quality Shipments](Quality_Shipments.md) |
| Blessed Ring | Blessings 250% more likely | Chance x2.5 (that is +150%) | Code | [Blessed Ring](Blessed_Ring.md) |
| Corrupt Stocktaker | Rerolls cost 5x more | Only the first reroll is x5. The second is about x2.7, the third about x2. | Code | [Corrupt Stocktaker](Corrupt_Stocktaker.md) |
| Portal Ring | Extra portal after each island | Only after islands 1-4 of each biome | Code | [Portal Ring](Portal_Ring.md) |
| Rush blessing | Eliminate **more than** the goal | Reaching the goal exactly is enough | Code | [Blessings](Blessings.md#rush-goal) |
| Contract totem | Pay to take on a random challenge | Does nothing (and never appears, see below) | Code | [Totems](Totems.md) |

### Difficulty

| Modifier | Text says | Game does | Sure? | Page |
|---|---|---|---|---|
| Nightmare | Enemy health and damage doubled | Both are about x2 on island 1, then about x1.5 to x1.7 for most of the first loop. They only pass x2 once you are [looping](Looping.md). Movement speed is doubled, as written. | Code | [Enemy Scaling](Enemy_Scaling.md#difficulty-modifiers) |

## Likely bugs

These were read in the code. None of them was seen going wrong in a real run yet.

| Where | What happens | Sure? |
|---|---|---|
| [Grave Dodger](Grave_Dodger.md) / [death protection](Health.md) | The text says it works once per island, but it works once per life: nothing in the code ever resets the "used" flag, and your crab keeps the same body on every island (that part was checked in a real run) | Code |
| [Bomb Shot](Bomb_Shot.md) | Its bombs have a 2.5 s fuse that starts when they land, but their 1 s lifetime always ends first, so the fuse is never used | Code |
| [Tasty Orange](Tasty_Orange.md) | After Continue Run the island's elimination count may start at 1 instead of 0 | Unverified |
| [Account Level](Account_Level.md) | XP from a run seems to **replace** your saved XP instead of adding to it, so short runs would not add up | Unverified |
| [Difficulty](Difficulty.md) | The **Bronze** rank can't be chosen: with no red modifiers the game already gives Silver | Code, untested |
| [Corrupt Stocktaker](Corrupt_Stocktaker.md) with [Ring Of Value](Ring_Of_Value.md) | After a reroll, the 99% discount lands on the same pedestal as the 75% one, so Ring Of Value is wasted | Code, untested |
| [Bribe](Bribe.md) with [Double Edged Sword](Double_Edged_Sword.md) | If their crystal losses add up to more than 100%, your crystal count could wrap around to a huge number | Unverified |
| [Ring Of Fury](Ring_Of_Fury.md), [All You Can Eat](All_You_Can_Eat.md) | In [multiplayer](Multiplayer.md) their kill timer may only be updated on a guest's own machine, not on the host | Unverified |
| [Targeting Explosion](Targeting_Explosion.md) | Projectiles made by your other ability mods, and turret shots, probably trigger it too | Unverified |
| [Streak Shot](Streak_Shot.md) | Shots that fly off into the sky probably don't break the streak | Unverified |
| [Spore Shot](Spore_Shot.md), [Spore Explosion](Spore_Explosion.md), [Ultra Mushroom](Ultra_Mushroom.md) | The mushrooms have no trigger, so they probably explode only when something destroys them | Unverified |

One more oddity, which may be on purpose: on the **first [shop](Shop.md)** of a run (island 6), luck can never turn an item Legendary. Later shops don't have this rule. See [Rarity](Rarity.md).

## Unused or unobtainable content

### Items missing from the loot list

The game has one master list of pickups. Your save's unlocked items, and so all [loot](Loot.md), come from it. These six normal items have finished effects but are not in that list, so they **never appear** in a run. This is confirmed in the running game's loot list, which holds 343 of the 349 mods, perks and relics:

| Item | Type |
|---|---|
| [Double Edged Sword](Double_Edged_Sword.md) | Greed perk |
| [Grave Dodger](Grave_Dodger.md) | Epic perk |
| [Aerial Shot](Aerial_Shot.md) | Common weapon mod |
| [Lucky Shot](Lucky_Shot.md) | Common weapon mod |
| [Uppercut](Uppercut.md) | Common weapon mod |
| [Ring Of Parrying](Ring_Of_Parrying.md) | Common relic |

### Weapons missing from the weapon list

Five weapons exist in the files but not in the game's list of weapons, so you can't get them (your unlocked weapons are built from that list, and nothing else refers to them): [SMG](SMG.md), [LMG](LMG.md), [Burst Rifle](Burst_Rifle.md), [Proc Generator](Proc_Generator.md) and [Shrapnel Shotgun](Shrapnel_Shotgun.md).

### Cut items

The game's code still has names for these items, but the items themselves are gone: no data, no text and no icon. What they did is unknown. Weapon mods and melee mods have no cut items.

| Type | Count | Names |
|---|---|---|
| [Perks](Perks.md) | 12 | Chain Reaction, Arcane Rift, Frostbite, Bubbling Acid, Turbo Turrets, Turret Friendship, Divine Blessing, Storm Cloud, Think Fast, Metal Claw, Untouchable, Flash Sale |
| [Relics](Relics.md) | 10 | Ring Of Revolution, Ruby Dice, Tonys Ring, Ring Of Chaos, Elemental Ring, Recursive Ring, Golden Arc, Gold Ring, Cursed Ring, Rushed Ring |
| [Ability Mods](Ability_Mods.md) | 16 | Light Explosion, Weak Explosion, Slow Explosion, Shrapnel Explosion, Elemental Explosion, Popcorn Explosion, Lightning Beam, Poison Vines, Toxic Cloud, Arcane Rift, Artillery Strike, Turret Explosion, Damaging Cast, Healing Cast, MOAB, Starfish Explosion |

### Other unused content

| Content | Why it is unused | Page |
|---|---|---|
| Parkour islands | No portal ever leads there, and every biome's list of Parkour maps is empty | [Parkour](Parkour.md) |
| Contract totem and contracts | Nothing spawns the totem, and using it does nothing | [Totems](Totems.md#contracts) |
| Weapon skins | The menu has a button for them, but the game has no weapon skins | [Cosmetics](Cosmetics.md) |
| Emotes | Two emote icons exist, but there is no emote system | [Cosmetics](Cosmetics.md#unused-content) |
| Opal medal | The icon exists, but there is no Opal rank | [Ranks](Ranks.md) |
| Weapon self-knockback | The rule exists, but its value is 0 on every weapon | [Shooting](Shooting.md) |
| Old difficulty counters | The save file still has Easy, Normal, Nightmare and Ultra Chaos counters that nothing updates | [Difficulty](Difficulty.md) |

Every [enemy](Enemies.md) in the files can appear somewhere, so there are no unused enemies.

## See also

- [Game Data Sources](Game_Data_Sources.md)
- [Glossary](Glossary.md)
- [Items](Items.md)
- [Loot](Loot.md)
- [Damage](Damage.md)

<details><summary>Sources</summary>

- Each item's page lists the code addresses behind its row.
- Loot list: `0x140cd6fb0` copies `AllUnlockedPickups` from the save's unlocked lists (`0x140d15240`, `0x140cd5870`); the save builds those from the `DA_Spawnables` arrays (`0x140caa700`, `0x140cb9570`). The six items and five weapons are missing from those arrays in `data/spawnables.json`.
- Run-save restore: `0x140d0a870`. Player state defaults: `0x140d0b800`.
- Nightmare: health `0x140cd0130` (constants re-read), damage `0x140cdc7e0`. Ratio with / without Nightmare, health and damage: island 1 2.0 / 2.0, island 10 1.7 / 1.6, island 28 1.7 / 1.7, island 42 2.1 / 2.5.
- First shop luck rule: `0x140cd06f0`.

</details>
