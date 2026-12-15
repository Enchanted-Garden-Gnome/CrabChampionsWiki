# Loot

Loot is every item you can pick up in a run, and one shared "loot roll" decides which items you are offered.

The items are [weapon mods](Weapon_Mods.md), [ability mods](Ability_Mods.md), [melee mods](Melee_Mods.md), [perks](Perks.md), [relics](Relics.md) and [consumables](Consumables.md). The same roll fills [chests](Chests.md), the [shop](Shop.md), [totems](Totems.md), the Key Totem (see [Keys](Keys.md)) and enemy loot drops.

## The short version

For every item it has to pick, the game:

1. Makes a list of all items you have unlocked (see [Unlocks](Unlocks.md)).
2. Throws out items that don't fit: wrong loot pool, maxed out, relics you already own, and so on.
3. Rolls the [rarity](Rarity.md). It starts at the chest's rarity and luck can raise it.
4. Sometimes forces an item you already own, so it levels up.
5. Picks one item from what is left. Items with a higher spawn weight are picked more often.

## Loot pools

Every item belongs to one **loot pool** (a theme group such as Damage or Health). A chest or shop pedestal asks for one pool, and only items of that pool can come out, except for the pools marked "any pool" below.

| Pool | Used by | What it gives |
|---|---|---|
| Damage, Critical, Elemental, Speed, Luck, Health, Economy, Skill | the matching [chest](Chests.md) | items of that pool |
| Greed | Greed chest | Greed items (see [Rarity](Rarity.md#greed)) |
| Upgrade | Upgrade chest | only items **you already own** (any pool, any rarity, never relics) |
| Random | Random chest, shop pedestals | any pool |
| Anvil | Anvil reward | no items: you get [anvils](Enhancements.md#anvils) instead |
| Relic chest | Relic chest | relics only, any pool |
| Spiked chest, Epic chest, Legendary chest | those chests | any pool (treated as Random) |
| Regeneration chest | Regeneration chest | only items with the Healing tag, plus [Liquid Core](Liquid_Core.md) |
| Key chest | Key chest | [Key](Key.md), [Double Key](Double_Key.md), [Quad Key](Quad_Key.md) |
| Lesser | Secret chest, most totems, enemy loot drops | any pool, and **no luck upgrades** |
| No relics or consumables | infinite shop pedestal, Gold totem | any pool, but no relics and no consumables |

### What each pool holds

Counted from the running game's loot list: 343 mods, perks and relics, plus the 5 consumables. Six finished items are **not** in that list, so they never drop (see [Known Differences](Known_Differences.md#items-missing-from-the-loot-list)).

| Pool | Weapon mods | Ability mods | Melee mods | Perks | Relics | Consumables | Common | Epic | Legendary | Greed | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Damage | 47 | 23 | 4 | 21 | 3 | 0 | 42 | 39 | 17 | 0 | 98 |
| Critical | 1 | 0 | 0 | 9 | 2 | 0 | 7 | 4 | 1 | 0 | 12 |
| Elemental | 17 | 6 | 7 | 20 | 7 | 0 | 16 | 17 | 24 | 0 | 57 |
| Speed | 6 | 2 | 1 | 6 | 8 | 0 | 13 | 6 | 4 | 0 | 23 |
| Luck | 12 | 3 | 0 | 11 | 4 | 0 | 12 | 9 | 9 | 0 | 30 |
| Health | 1 | 0 | 1 | 18 | 14 | 1 ([Armor](Armor.md)) | 22 | 11 | 2 | 0 | 35 |
| Economy | 1 | 0 | 1 | 8 | 5 | 1 ([Crystal Bundle](Crystal_Bundle.md)) | 8 | 6 | 2 | 0 | 16 |
| Skill | 8 | 11 | 2 | 10 | 20 | 0 | 19 | 16 | 16 | 0 | 51 |
| Greed | 0 | 0 | 1 | 13 | 9 | 0 | 0 | 0 | 0 | 23 | 23 |
| Key chest | 0 | 0 | 0 | 0 | 0 | 3 | 1 | 1 | 1 | 0 | 3 |

![Items in each loot pool, by rarity](img/economy_loot_pools.svg)

[Weapons](Weapons.md), [abilities](Abilities.md) and [melee weapons](Melee_Weapons.md) have no loot pool: they never come from chests.

### Consumables in pools

Consumables join the list by their own rules:

- **[Armor](Armor.md)** can appear in Health chests, Random chests, shop pedestals and Lesser rolls (Secret chest, totems, enemy drops).
- **[Crystal Bundle](Crystal_Bundle.md)** only appears in Economy chests, and never on a shop island.
- **Keys** only come from the Key chest.
- Relic, Spiked, Epic, Legendary and Regeneration chests, the infinite pedestal and the Gold totem never contain consumables.

## What is thrown out first

Before rolling, these items are removed from the list:

- Items you have not unlocked yet.
- **Maxed items**: an item whose value has a 100% cap (for example a chance) and is already at 100%.
- **Relics you already own.** You can hold only one of each relic.
- Items already rolled for the same chest: a chest never shows the same item twice.
- [Steady Shot](Steady_Shot.md) and [Full Focus](Full_Focus.md) if your weapon is dual-wielded.
- [Golden Hammer](Golden_Hammer.md), [Blacksmith Amulet](Blacksmith_Amulet.md), [Blacksmith Ring](Blacksmith_Ring.md) and [Ring Of Favoritism](Ring_Of_Favoritism.md) if none of your items can take another [enhancement](Enhancements.md).
- [Anti Crit](Anti_Crit.md) once your [critical hit](Critical_Hits.md) chance is above the base 1%.
- **Tagged support items** (35 items, for example the elemental rings): they only appear if you already own an item with the same **pickup tag** (a label such as Fire, Ice, Turret, Critical or Healing). This stops support items from showing up before you have something they support. The full list is [below](#pickup-tags-which-items-unlock-which).

### Pickup tags: which items unlock which

35 support items only show up in loot after you own **at least one** item with the same tag. Owning another support item with that tag counts too.

| Tag | These appear only if ... | ... you own one of these |
|---|---|---|
| **Arcane** (`Arcane`) | [Arcane Ring](Arcane_Ring.md), [Potent Magic](Potent_Magic.md) | [Arcane Claws](Arcane_Claws.md), [Arcane Shot](Arcane_Shot.md) |
| **Armor** (`Armor`) | [Power Armor](Power_Armor.md), [Tempered](Tempered.md) | [Ethereal Armor](Ethereal_Armor.md), [Nourishing Salvage](Nourishing_Salvage.md), [Ring Of Armor](Ring_Of_Armor.md), [Ring Of Regenerating Armor](Ring_Of_Regenerating_Armor.md) |
| **Aura Shot** (`AuraShot`) | [Aura Shot](Aura_Shot.md) | [Glue Shot](Glue_Shot.md), [Orbiting Shot](Orbiting_Shot.md) |
| **Block** (`Block`) | [Ring Of Confidence](Ring_Of_Confidence.md) | [Bulletproof](Bulletproof.md), [Ring Of Deflection](Ring_Of_Deflection.md), [Survivor](Survivor.md) |
| **Bounce** (`Bounce`) | [Heavy Shot](Heavy_Shot.md) | [Bouncing Shot](Bouncing_Shot.md) |
| **Charger** (`Charger`) | [Overcharge Ring](Overcharge_Ring.md) | [Charger](Charger.md) |
| **Combo** (`Combo`) | [Combo Ring](Combo_Ring.md) | [Crystal Combo](Crystal_Combo.md), [Damage Combo](Damage_Combo.md) |
| **Critical** (`Critical`) | [Critical Arrow](Critical_Arrow.md), [Critical Blast](Critical_Blast.md), [Critical Lightning](Critical_Lightning.md), [Critical Thinking](Critical_Thinking.md), [Mega Crit](Mega_Crit.md), [Overspill Goblet](Overspill_Goblet.md), [Power Punch](Power_Punch.md), [Ring Of Precision](Ring_Of_Precision.md) | [Full Focus](Full_Focus.md), [Hot Shot](Hot_Shot.md), [Ring Of Wisdom](Ring_Of_Wisdom.md), [Sharpshooter](Sharpshooter.md) |
| **Damage Over Time** (`DamageOverTime`) | [Time Ring](Time_Ring.md) | [Time Bolt](Time_Bolt.md), [Time Claws](Time_Claws.md), [Time Explosion](Time_Explosion.md), [Time Shot](Time_Shot.md) |
| **Fire** (`Fire`) | [Fire Ring](Fire_Ring.md), [Firestarter](Firestarter.md), [Hot Steam](Hot_Steam.md) | [Fire Aura](Fire_Aura.md), [Fire Claws](Fire_Claws.md), [Fire Explosion](Fire_Explosion.md), [Fire Shot](Fire_Shot.md), [Fire Storm](Fire_Storm.md), [Fire Strike](Fire_Strike.md), [Fireball Shot](Fireball_Shot.md), [Fireslide](Fireslide.md), [Flammable Armor](Flammable_Armor.md), [Flammable Enemies](Flammable_Enemies.md) |
| **Healing** (`Healing`) | [Amber Resin](Amber_Resin.md) | [Endurance](Endurance.md), [Grim Reaper](Grim_Reaper.md), [Health Shot](Health_Shot.md), [Regenerator](Regenerator.md), [Ring Of Healing](Ring_Of_Healing.md), [Ring Of Parrying](Ring_Of_Parrying.md), [Scavenger](Scavenger.md), [Vampire](Vampire.md) |
| **High Health** (`HighHealth`) | [Ring Of Deceit](Ring_Of_Deceit.md) | [Crushing Blow](Crushing_Blow.md), [Liquid Core](Liquid_Core.md), [Vitality](Vitality.md) |
| **Ice** (`Ice`) | [Ice Cold](Ice_Cold.md), [Ice Ring](Ice_Ring.md), [Icebreaker](Icebreaker.md) | [Freezing Enemies](Freezing_Enemies.md), [Ice Aura](Ice_Aura.md), [Ice Claws](Ice_Claws.md), [Ice Dash](Ice_Dash.md), [Ice Explosion](Ice_Explosion.md), [Ice Shot](Ice_Shot.md), [Ice Storm](Ice_Storm.md), [Ice Strike](Ice_Strike.md) |
| **Lightning** (`Lightning`) | [High Voltage](High_Voltage.md), [Lightning Ring](Lightning_Ring.md) | [Electric Enemies](Electric_Enemies.md), [Lightning Aura](Lightning_Aura.md), [Lightning Claws](Lightning_Claws.md), [Lightning Dash](Lightning_Dash.md), [Lightning Explosion](Lightning_Explosion.md), [Lightning Shot](Lightning_Shot.md), [Lightning Storm](Lightning_Storm.md), [Lightning Strike](Lightning_Strike.md) |
| **Poison** (`Poison`) | [Lingering Fumes](Lingering_Fumes.md), [Poison Ring](Poison_Ring.md), [Toxic](Toxic.md) | [Poison Aura](Poison_Aura.md), [Poison Claws](Poison_Claws.md), [Poison Explosion](Poison_Explosion.md), [Poison Shot](Poison_Shot.md), [Poison Storm](Poison_Storm.md), [Poison Strike](Poison_Strike.md), [Poisonous Armor](Poisonous_Armor.md), [Poisonous Enemies](Poisonous_Enemies.md) |
| **Speed** (`Speed`) | [Speed Is Power](Speed_Is_Power.md) | [Ring Of Swiftness](Ring_Of_Swiftness.md), [Speed Demon](Speed_Demon.md) |
| **Turret** (`Turret`) | [Enhanced Turrets](Enhanced_Turrets.md), [Ring Of Healthy Turrets](Ring_Of_Healthy_Turrets.md), [Twin Ring](Twin_Ring.md) | [Beam Turret](Beam_Turret.md), [Mortar Turret](Mortar_Turret.md), [Sentry Turret](Sentry_Turret.md), [Sniper Turret](Sniper_Turret.md), [Wave Turret](Wave_Turret.md) |

## Rarity roll

Each item starts at the chest's minimum rarity (Common for most chests, Epic for Epic and Spiked chests, Legendary for the Legendary chest). Luck can then **upgrade** it. The full odds are on [Rarity](Rarity.md). Key points:

- Normal chance per item: **0.125%** to become Legendary, **1.875%** to become Epic.
- Only **one item per chest** can be upgraded. After one item was upgraded, the rest of that chest rolls with no luck. (This limit does not apply in the shop.)
- An upgrade only happens if an item of the higher rarity exists in that pool. If Legendary was rolled but none is possible, the item stays at its base rarity (it does not fall back to Epic).
- [Lucky Lock](Lucky_Lock.md) rolls the luck twice and keeps the better result.
- [Streamer Loot](Streamer_Loot.md) gives its own extra chance to upgrade.

## Owned-item bias (levelling up)

Picking up an item you already own raises its level (see [Inventory](Inventory.md)). The game helps this happen: before the normal pick, it may **force an item you already own** (same pool and rarity, not already in this chest).

The chance, in percent:

`chance = bias × 0.5 × R / (n + 1)`

- `R` = 1 for Common, 0.66 for Epic, 0.33 for Legendary.
- `n` = how many items of this chest were already forced this way. The second forced item is half as likely, the third a third, and so on (never below 1% of the first value).
- `bias` depends on the source:

| Source | bias | Common chance at island 1 / 10 / 30+ |
|---|---|---|
| Chests | min(island + 7.5, 75) | 4.25% / 8.75% / 18.75% (max 37.5%) |
| Chests with [Upgrade Ring](Upgrade_Ring.md) | 1,000,000,000 | always, if you own a matching item |
| Shop | min(island + 7.5, 75), but 0 on island 6 (the first shop) | same as chests |
| Totems and enemy loot drops | 20 | 10% |
| Key Totem | 0 | never |

If you own nothing that matches, the normal pick happens. The owned item must be from the same pool, or the pool must be Random, so Relic chests, the infinite pedestal and the Gold totem never force owned items.

## Picking the item

From what is left, one item is picked at random, weighted by its **spawn weight**. Most items have weight 1; rarer ones have less.

| Spawn weight | Number of items | Examples |
|---|---|---|
| 3 | 3 | [Banana](Banana.md), [Mango](Mango.md), [Tempered](Tempered.md) |
| 1.5 | 16 | [Armor](Armor.md) and others |
| 1 | 202 | most items |
| 0.75 | 62 | |
| 0.5 | 9 | the elemental rings, [Charger](Charger.md), [Icebreaker](Icebreaker.md) |
| 0.3 | 54 | most relics |
| 0.25 | 1 | [Escalating Shot](Escalating_Shot.md) |
| 0.05 | 1 | [Portal Amulet](Portal_Amulet.md) |

- [Ability Specialist](Ability_Specialist.md): ability mods get **×15** weight.
- [Melee Specialist](Melee_Specialist.md): melee mods get **×15** weight.

## Shop islands

On a [shop](Shop.md) island the roll is different:

- 60% of the time luck is min(1.25 × island, 200) instead of 0.5, so shop items get better the deeper you are.
- Every Greed item has a 5% chance to be added to the list, so Greed items can appear on pedestals.
- Lucky Lock and Streamer Loot do nothing there.
- Crystal Bundles and keys can't appear.

## Other loot sources

- [Chests](Chests.md) after clearing an island (the main source).
- The [Shop](Shop.md).
- [Totems](Totems.md): Loot, Gold, Chance, Gamble, Glass, Fuse and Greed totems.
- Enemy loot drops: [Rare Treasure](Rare_Treasure.md), [Bounty Hunter](Bounty_Hunter.md) (Hard enemies and stronger) and the Bountiful [blessing](Blessings.md) (3% per kill) drop one Common item from the Lesser pool. On Horde islands only 25% of kills can drop loot at all.
- Charge zones from [Charger](Charger.md), [Crystal Asteroids](Crystal_Asteroids.md) and challenge crystals (see [Destructibles](Destructibles.md)).
- [Gauntlet](Gauntlet.md) rewards.

## Multiplayer

Every player gets their own reward chests, and only the owner can open them ("ONLY %s CAN OPEN THIS CHEST"). The roll uses the opener's inventory. Secret chests have no owner. See [Multiplayer](Multiplayer.md).

## See also

- [Rarity](Rarity.md)
- [Chests](Chests.md)
- [Shop](Shop.md)
- [Inventory](Inventory.md)
- [Unlocks](Unlocks.md)
- [Auto Loot](Auto_Loot.md)
- [Totems](Totems.md)

<details><summary>Sources</summary>

- Loot roll: `0x140d167b0` (`RollLoot(ctx, pool, minRarity, players, count, ownedBias, out)`). Candidate list = `LM.AllUnlockedPickups` (`0x140cd9c90`). Pool enum `ECrabLootPool`.
- Pool special cases: Relic chest `0x140d16996`; Spiked/Epic/Legendary -> Random `0x140d16ac8`; Regeneration chest (PickupTag Healing or name "Liquid Core") `0x140d16ad5`; Key chest `0x140d16bdf`; No relics or consumables `0x140d16c72`; consumables added for other pools `0x140d16d76` (Crystal-type and Key-type consumables only if the pool matches and the island is not a shop).
- Removals: maxed `bLimited` items via CanPickUp `0x140d04bf0`/`0x140d049c0`/`0x140d04a60`/`0x140d04b00`; enhancement items `0x140d17038`; Anti Crit `0x140d1714e` (crit chance from `0x140d04e90` > 1); `bRequiresMatchingPickupTag` + `PickupTag` (DA+0x64 / +0x63) `0x140d178fe`.
- Rarity roll: `0x140d17604`..`0x140d1785b` (see [Rarity](Rarity.md) sources). Island-6 check `0x140cd06f0` (`CurrentIsland == 6`).
- Owned-item bias: `0x140d179d4` (`max(1/(n+1), 0.01)`, x0.66 / x0.33, x bias x 0.5); owned-pool match `0x140d17b38`. Bias values: chests `0x140c8c81f`, Upgrade Ring `0x140c8c838`, drops `0x140ce1b40` (20), Key Totem `0x140ceaba7` (0).
- Weighted pick `0x140d15990`; SpawnWeight = DA+0x68; Specialist relics x15 `0x140d17db0` / `0x140d17de6`.
- Shop island Greed 5%: `0x140d17cec`.
- Enemy drops: `0x140c8171f` (100% gate, 25% on Horde; Bounty Hunter for category >= Hard, else Rare Treasure, else Bountiful 3%) -> `0x140ce1b40` with pool Lesser, Common.

</details>
