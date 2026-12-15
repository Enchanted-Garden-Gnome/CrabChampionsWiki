# Chests

Chests are the main source of [loot](Loot.md): after you clear an island, reward chests appear, and each one lets you take one item.

Opening a chest shows several items ("loot choices"). You take **one** of them, or [salvage](Salvaging.md) one for [crystals](Crystals.md), and the rest disappear, unless [Faulty Chests](Faulty_Chests.md) or [Hoarder Backpack](Hoarder_Backpack.md) keeps them.

## All chests

"Choices" is the base number of items. "Min. rarity" is the lowest [rarity](Rarity.md) an item in it can have.

| Chest | Loot pool | Min. rarity | Choices | Cost | Game text |
|---|---|---|---|---|---|
| Damage | Damage | Common | 3 | free | |
| Critical | Critical | Common | 3 | free | |
| Elemental | Elemental | Common | 3 | free | |
| Speed | Speed | Common | 3 | free | |
| Luck | Luck | Common | 3 | free | |
| Health | Health | Common | 3 | free | |
| Economy | Economy | Common | 3 | free | |
| Skill | Skill | Common | 3 | free | |
| Greed | Greed | Greed | **1** | free | |
| Upgrade | Upgrade | Common | **2** | free | "A chest containing upgrades to your existing loot" |
| Random | Random | Common | 3 | free | "A chest containing random upgrades" |
| Relic | Relic chest | Common | 3 | free | "A chest containing relics" |
| Spiked | Spiked chest | **Epic** | 3 | **25% of base max health** | "A chest that contains Epic loot but costs 25% of your base max health to open" |
| Epic | Epic chest | **Epic** | 3 | free | |
| Legendary | Legendary chest | **Legendary** | **4** | free | |
| Regeneration | Regeneration chest | Common | **2** | free | healing items |
| Key | Key chest | Common | **1** | free | keys |
| Secret | Lesser | Common | **1** | free | named "Secret Chest" |

- **Upgrade chest**: only items you already own (never relics), so taking one always levels an item up.
- **Epic, Legendary and Spiked chests** roll from all pools (like Random), but never contain consumables.
- **Regeneration chest**: only items with the Healing tag, plus [Liquid Core](Liquid_Core.md).
- **Key chest**: [Key](Key.md) (Common), [Double Key](Double_Key.md) (Epic) or [Quad Key](Quad_Key.md) (Legendary). With normal luck: about 98% Key, 1.87% Double Key, 0.125% Quad Key. See [Keys](Keys.md).
- **Secret chest** (Lesser pool): one Common item from any pool, with no luck upgrade. It has no owner.

## Number of choices

When a chest is opened:

`choices = base choices + round(Big Chests − Limited Loot) + 1 (Coral Amulet) − 2 (Upgrade Ring)`

then **×2** for a Big chest and **×4** for a Gigantic chest, and never fewer than 1.

- [Big Chests](Big_Chests.md): +1 per level. [Limited Loot](Limited_Loot.md): −1 per level.
- [Coral Amulet](Coral_Amulet.md): +1. [Upgrade Ring](Upgrade_Ring.md): −2.
- Example: a Damage chest with Big Chests level 2 that became Gigantic: (3 + 2) × 4 = 20 choices.

Items appear one at a time, **0.125 s apart**, so big chests take a few seconds to fill. When [Auto Loot](Auto_Loot.md) opens a chest, all items appear at once.

## Big and Gigantic chests

A chest has a size: Normal, Big (×2 choices) or Gigantic (×4 choices). Every reward chest is Normal unless you have [Quality Shipments](Quality_Shipments.md):

- Chance to become at least **Big** = the Quality Shipments value (12% at level 1, then less per extra level).
- If it became Big, a second roll with **one tenth** of that chance makes it **Gigantic**.
- Key chests are never upgraded.

The chest's name gets "Big " or "Gigantic " in front.

## Which chest appears after an island

The portal you chose decides the reward pool (see [Portals](Portals.md)). After the island is cleared, **each player** gets their own chests. They appear in a circle of 8 m (800 units) around the reward spot.

**Main chest** by reward pool: Damage, Critical, Elemental, Speed, Luck, Health, Economy, Skill, Greed, Upgrade, Random, Relic or Spiked chest. Special cases:

- **Anvil** reward: you get [anvils](Enhancements.md#anvils) instead (3, or 5 with [Blacksmith Amulet](Blacksmith_Amulet.md)). If you have nothing that can take an enhancement, you get a Random chest instead.
- **Elite island**: Epic chest. **Boss island**: Legendary chest.
- **[Parkour](Parkour.md) island** (unused content): depends on how well you did: Secret chest (worst), Random, Epic or Legendary chest (best).
- [Skill Ring](Skill_Ring.md): an Epic chest becomes Legendary if you took no damage on the island.

**Extra chests** (copies of the main chest unless noted):

| Source | Extra |
|---|---|
| Island 1 of a run | + Regeneration chest |
| Elite or Boss island at the end of a biome (7th island) | + Health chest |
| Elite island at the end of a biome, in the first four [loops](Looping.md) (islands 1-112) | + Key chest |
| The island had [challenge modifiers](Challenge_Modifiers.md) | +1 (not with Death Wish if 10 or fewer modifiers; not for the modifiers Impossible Mode III adds on Elite/Boss islands) |
| Flawless blessing and no damage taken | +1 |
| Rush blessing goal reached | +1 |
| Death Wish blessing | + Legendary chest |
| [Duplication Ring](Duplication_Ring.md), Elite/Boss island, no damage taken | +1 |
| [Performance Bonus](Performance_Bonus.md), no damage taken | +1 with its chance |
| [Bonus Chests](Bonus_Chests.md) | +1 per level for every 250 eliminations (the count carries over between islands) |
| [Care Package](Care_Package.md) | +1 per level after every 4th island you clear; shops don't count (real run: islands 4, 9, 14, 18, 23, 28) |
| XL Totem | +1 per XL level |
| [Double Vision](Double_Vision.md) | its chance to double all chests |
| [High Roller](High_Roller.md) | 33.33%: double all; 33.33%: nothing; 33.33%: remove all |

Bonus, XL and Performance chests are added in the order above, so Double Vision and High Roller double (or remove) everything before them. Blessings are explained on [Blessings](Blessings.md).

If the reward is Anvil or Spiked, or High Roller removed all chests, the island ends right away. Otherwise the [portals](Portals.md) appear only after you took or salvaged an item from the reward chest (tested in game).

### Checked in a real run

A solo run over islands 1 to 30 matched these rules (not counting the extra chests from its Care Package):

- Island 1 gave the main chest plus a Regeneration chest (2 items).
- The Elite islands 7, 14 and 21 gave Epic + Health + Key chest. The boss island 28 gave Legendary (4 items) + Health, and no Key chest.
- An Elite island in the middle of a biome (island 9) gave only Epic chests.
- Every other island gave one chest of the pool the portal had shown, with 3 items. Shop islands gave none.

## Spiked chest

The Spiked chest costs health instead of crystals. Opening it lowers your **base max health** by 25% of your base max health (base 250 plus [Mango](Mango.md) and [Ring Of Tankiness](Ring_Of_Tankiness.md) bonuses). Message: "Base max health reduced by X". You need enough max health to open it. It is optional: the next portals appear without opening it. See [Health](Health.md).

Chests can in general cost crystals, keys, health or max health; only the Spiked chest has a cost in the current data.

## Secret chests

Each island has a **12.5%** chance to spawn a Secret chest at a hidden spot. It holds one Common item (Lesser pool). Each player with [Ring Of Potential](Ring_Of_Potential.md) gets a 33% roll to turn it into a Legendary chest (4 Legendary items). Secret chests have no owner and are skipped by [Auto Loot](Auto_Loot.md) (tested in game).

## Opening and owners

- Only the owner can open a reward chest ("ONLY %s CAN OPEN THIS CHEST"). See [Multiplayer](Multiplayer.md).
- Taking an item from a chest makes the others vanish. See [Loot](Loot.md) for how the items are chosen.
- [Faulty Chests](Faulty_Chests.md): a chance per pick that the other items stay.
- [Hoarder Backpack](Hoarder_Backpack.md): you can take every item in a chest.

## See also

- [Loot](Loot.md)
- [Rarity](Rarity.md)
- [Auto Loot](Auto_Loot.md)
- [Salvaging](Salvaging.md)
- [Islands](Islands.md)
- [Keys](Keys.md)

<details><summary>Sources</summary>

- Chest data: `data/chests.json` (`NumPickupsToSpawn`, `LootPool`, `MinRarity`, `CurrencyType`, `Cost`). Chest size enum `ECrabChestType` (None 0, Normal 1, Big 2, Gigantic 3).
- Chest open `0x140c8c710`: choices `0x140c8c7c7` (Big Chests perk 0x5a buff − Limited Loot perk 0x81 debuff, rounded; Coral Amulet relic 0x11; Upgrade Ring relic 0x50); size multiplier `0x140c8c85f`; owned bias `min(CurrentIsland + 7.5, 75)` or 1e9. Loot roll `0x140d167b0`.
- Pickups spawn one by one `0x140c8ddc0` (0.125 s timer, instant when auto-looted). After a pick: Faulty Chests / Hoarder Backpack `0x140c8dc70`.
- Reward chests `0x140ce1cb0`: ring radius 800; Regeneration chest when `CurrentIsland == 1` (`0x140ce2a77`); Health chest for Elite/Boss with island-in-biome 7 (`0x140ce2ab1`); Key chest for Elite, `GetLoopNumber < 4`, island-in-biome 7 (`0x140ce34af`); High Roller 33.33 / 66.66 rolls.
- Secret chest `0x140ce4230` (12.5%; Ring of Potential relic 0x38, 33% per owner).

</details>
