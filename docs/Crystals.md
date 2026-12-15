# Crystals

Crystals are the money of a run: enemies drop them, and you spend them in the shop, on totems and on locked inventory slots.

You spend them in the [Shop](Shop.md), on [totems](Totems.md) and on locked [inventory](Inventory.md) slots. They reset at the start of every run. Your crystal count is a whole number up to 4,294,967,295; gains past that are simply cut off.

## Where crystals come from

### Enemies

Every enemy you eliminate drops crystals. The amount grows with the island:

`V = (c1 + c0 × L) × (1 + (0.05 × I)^1.2)`

`I` = island number, `L` = loop number = floor((I − 1) / 28) (see [Looping](Looping.md)), `c0, c1` = 1.125, 2.25 (loops 0-1) or 6.75, 13.5 (loop 2 and later).

`crystals = round(V × size)`, then `× 0.5` on Horde islands.

| Enemy category | Size | Drop look | Island 1 | Island 10 | Island 20 | Island 28 | Island 29 |
|---|---|---|---|---|---|---|---|
| Easy | 1 | Small | 2 | 3 | 5 | 6 | 9 |
| Medium | 3 | Medium | 7 | 10 | 14 | 17 | 26 |
| Hard | 15 | Large | 35 | 48 | 68 | 84 | 130 |
| [Elite](Elite_Enemies.md) | 125 | Gigantic | 289 | 404 | 563 | 702 | 1,081 |
| [Boss](Bosses.md) | 250 | Gigantic | 578 | 807 | 1,125 | 1,405 | 2,162 |

Checked in real runs: the elites of islands 7, 9, 14 and 21 paid exactly 361, 389, 465 and 579 crystals, the boss of island 28 exactly 1,405. Ultra Chaos doubles shop prices but **not** these drops.

![Crystal value of one Easy enemy (before bonuses)](img/economy_crystal_value.svg)

Lesser enemies (summons) drop no crystals.

**Bonus crystals** are added on top: `bonus = ceil(crystals × (multiplier − 1))`. The multiplier is fixed at the moment the enemy dies:

`multiplier = 1 + Crystal Combo × combo + Bonus Crystals + Workaholic + Rising Star + Limited Loot (+ Crystal Claws if you hit it in melee in the last 3 s) (+ Snatcher if it died within 20 m / 2000 units of you)`

| Item | Bonus per level |
|---|---|
| [Crystal Combo](Crystal_Combo.md) | +15% per [combo](Combo.md) level |
| [Bonus Crystals](Bonus_Crystals.md) | +75% |
| [Workaholic](Workaholic.md) | +125% |
| [Rising Star](Rising_Star.md) | +125% |
| [Limited Loot](Limited_Loot.md) | +125% |
| [Crystal Claws](Crystal_Claws.md) | +75% (melee hit in the last 3 s) |
| [Snatcher](Snatcher.md) | +75% (within 20 m) |

The drop's look only shows how big it is (1, 3, 12 or 32 shards for Small, Medium, Large, Gigantic), and drops with bonus crystals have their own look (`SmallWithBonus`, `MediumWithBonus`, `LargeWithBonus`, `GiganticWithBonus`).

### Collecting

Crystals fly to you by themselves. With the **Manual Collection** [difficulty modifier](Difficulty_Modifiers.md) you have to walk near them ("Crystals must be manually collected by moving near them before they expire"); the pickup radius is 17.5 m (1,750 units) and they last 8 s.

In [multiplayer](Multiplayer.md) **every player** gets crystals from each drop:

`each player gets max(1, round(floor(total / players) × (1 + 0.4 × (players − 1))))`

| Players | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Share of the drop each player gets | 100% | 70% | 60% | 55% |

So the team gets more crystals in total, but each player gets less.

### Other sources

| Source | Amount |
|---|---|
| Crystal rocks ([Destructibles](Destructibles.md)) | `ceil(common price × rock size × 0.1)`: a Medium Crystal (size 1) gives 10% of the common price (27 crystals on island 1, 100 on island 28), a Mega Crystal (size 10) gives the full common price |
| [Crystal Bundle](Crystal_Bundle.md) | 2 × the common price of the island where it was rolled (528 on island 1) |
| [Salvaging](Salvaging.md) an item | 66% of its price × level |
| Crystal Totem | 0.75 × common price, costs 50% of your max health (see [Totems](Totems.md)) |
| [Paycheck](Paycheck.md) | 25% of the common price per level after each Arena island (66 on island 1) |
| [Slippery Slope](Slippery_Slope.md) | 80% of the common price per level at the start of each island (211 on island 1) |
| [Ring Of Dividends](Ring_Of_Dividends.md) | a % of your crystals after each island |
| [Gold Coating](Gold_Coating.md) | crystals from healing |
| [Money Shot](Money_Shot.md), [Double Edged Sword](Double_Edged_Sword.md) and other items | see their pages |
| Harvest [blessing](Blessings.md) | standing in a capture zone (15 m radius) gives each player inside 2.5% of the common price every 0.1 s, 20 times: about half a common price per zone |
| Crystallized [blessing](Blessings.md) | 10 more crystal rocks |

"Common price" means the Common shop price at the current island (see [Shop](Shop.md#prices)).

## How much you earn in a run

Crystals from a real solo run with no difficulty modifiers, no crystal items, nothing salvaged and nothing bought. Every kill is counted; most islands were Arena islands.

| Up to | Crystals from kills | Common price there |
|---|---|---|
| Shop on island 6 | 344 | 345 |
| Shop on island 13 | 1,583 | 500 |
| Shop on island 20 | 2,944 | 702 |
| Shop on island 27 | 4,803 | 958 |
| End of island 28 (boss) | 6,208 | 1,000 |

So kills alone pay for about **one Common item** at the first shop. [Salvaging](Salvaging.md) one chest item instead of taking it gives 175 (island 1) to 660 (island 28) crystals for a Common.

## What crystals buy

- Shop items (see [Shop](Shop.md) for prices).
- Shop rerolls.
- Totems: Gamble, Enhancement, Upgrade and Reroll totems (see [Totems](Totems.md)).
- Locked inventory slots (only with the Locked Slots modifier, see [Inventory](Inventory.md)).

You can also **drop crystals** from the inventory screen; they appear as a Crystal Bundle that a teammate can pick up.

Items that make you lose crystals: [Bribe](Bribe.md) and [Double Edged Sword](Double_Edged_Sword.md) (a % of your crystals when hit). Items that use your crystal total: [Money Is Power](Money_Is_Power.md).

## See also

- [Shop](Shop.md)
- [Salvaging](Salvaging.md)
- [Totems](Totems.md)
- [Keys](Keys.md)
- [Multiplayer](Multiplayer.md)

<details><summary>Sources</summary>

- Crystal value `V`: `0x140ccfa60`. Enemy drop: `0x140c81330` (size by `ECrabEnemyCategory` at enemy+0x790: 1/3/15/125/250 at `0x140c81626`; Horde ×0.5 `0x140c8167e`; bonus `ceil(crystals × enemy+0x974)` at `0x140c816be`, where +0x974 = multiplier − 1 set at `0x140c81590`). Drop look enum `ECrabCrystalDropType` (Small 1 … Gigantic 4, WithBonus 5-8).
- Multiplier: `0x140d050a0` (perks), Crystal Claws / Snatcher added in the enemy damage handler `0x140c85540`.
- Pickup collected: `0x140d1efe0` (integer division `0x140d1f066`, player multiplier `0x140cd1390`, min 1). Add / overflow: `0x140d02830`. Manual Collection `0x140d1f267`.
- Crystal rocks: destructible destroyed `0x140ca0bb0` (folded constant 0.2 = × 0.1). Crystal Bundle amount: pickup init `0x140d22380` (2 × price of its rarity). Crystal Totem `0x140c95226` (folded 1.5 = × 0.75) / `0x140c93722` (50% max health damage). Paycheck `0x140cd1330`, Slippery Slope `0x140cd1b00`.
- Harvest zone tick `0x140cd4830`: `max(1, round(0.025 × C))` per player inside (`0x140cd4ace`); `BP_HarvestArea_TEST`: 20 ticks, every 0.1 s, radius 1500.

</details>
