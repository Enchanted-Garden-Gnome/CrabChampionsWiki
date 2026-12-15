# Rarity

Every item has a rarity, **Common**, **Epic**, **Legendary** or **Greed**, which decides how often it shows up and how much it is worth.

Rarity sets the item's price in the [Shop](Shop.md), how many [crystals](Crystals.md) it gives when [salvaged](Salvaging.md), and what an Upgrade Totem charges (see [Totems](Totems.md)).

| Rarity | Items in loot | Notes |
|---|---|---|
| Common | 140 | most loot |
| Epic | 109 | |
| Legendary | 76 | |
| Greed | 23 | strong items with a downside, see [below](#greed) |

Counts are the 343 mods, perks and relics in the running game's loot list plus the 5 consumables. Six finished items are not in that list and can't be found (see [Known Differences](Known_Differences.md#items-missing-from-the-loot-list)). [Weapons](Weapons.md), [abilities](Abilities.md) and [melee weapons](Melee_Weapons.md) are also marked Greed in the data, but they are never rolled as loot.

The rarity colours are set in the game's interface files, which are not part of the data read for this wiki, so they are not listed here.

## How rarity is rolled

Every chest has a **minimum rarity**: Common for most chests, Epic for the Epic and Spiked chests, Legendary for the Legendary chest, Greed for the Greed chest. Each item in the chest starts at that rarity and can then be **upgraded** by luck:

- **Legendary** if a random number from 0 to 100 is below `luck × 0.25`.
- Otherwise **Epic** if a random number from 0 to 100 is below `luck × 3.75`.

An upgrade only happens if the result is higher than the minimum rarity, and only if an item of that rarity exists in the pool. If Legendary was rolled but no Legendary is possible, the item stays at its base rarity (it does not fall back to Epic).

**Only one item per chest can be upgraded.** Once one item of a chest was upgraded (by luck or by Streamer Loot), the remaining items of that chest roll with luck 0. Shops don't have this limit.

### Luck

`luck = 0.5 + 0.125 × (number of red difficulty modifiers) + 2 (Gilded blessing)`

- The red [difficulty modifiers](Difficulty_Modifiers.md) are the first eight: Nightmare, Ultra Chaos, Ambushing Elites, Buffed Enemies, Locked Slots, Unfair Bosses, No Safety Net, Slow Recovery. Each adds 0.125 luck.
- The **Gilded** [blessing](Blessings.md) ("Higher rarity loot drops are much more likely on this island") adds 2. It counts during the Gilded island and for the reward chests you get after it.
- Greed chests and Key chests always use luck 0.5.
- **Island 6** (the first [shop](Shop.md) of a run): luck can never give a Legendary there.

| Situation | Luck | Legendary per item | Epic per item |
|---|---|---|---|
| Normal | 0.5 | 0.125% | 1.875% |
| All 8 red modifiers | 1.5 | 0.375% | 5.625% |
| Gilded blessing | 2.5 | 0.625% | 9.375% |
| Gilded + all 8 red modifiers | 3.5 | 0.875% | 13.125% |

![Rarity upgrade chance per chest item](img/economy_rarity_luck.svg)

### Things that change the odds

- **[Lucky Lock](Lucky_Lock.md)**: the luck roll is done **twice** and the better result is kept, so a chance `p` becomes `1 − (1 − p)²`. When the second roll helped, the chest opens with a special effect ("Lucky Lock upgraded a loot drop in this chest to a higher rarity!"). It does nothing for Greed chests, Key chests, Lesser rolls (Secret chest, totems, enemy drops) and in the shop.
- **[Streamer Loot](Streamer_Loot.md)**: a separate roll per item: Epic with a chance equal to its value (4% at level 1, then less per level), Legendary with one fifth of that. It works even when luck is 0, but not in the shop. The item is marked as a "Streamer Loot upgrade".
- **[Skill Ring](Skill_Ring.md)**: turns an Epic reward chest into a Legendary chest after a flawless island.
- **[Ring Of Potential](Ring_Of_Potential.md)**: 33% for a Secret chest to become a Legendary chest.
- **[Shop](Shop.md)**: on shop islands 60% of rolls use luck = min(1.25 × island, 200), so shop items get much better later in a run.

## Greed

Greed items are powerful items with a big downside, for example [Bribe](Bribe.md), [High Roller](High_Roller.md) or [Hoarder Backpack](Hoarder_Backpack.md). There are 13 Greed perks, 9 Greed relics and 1 Greed melee mod to find, all in the **Greed** loot pool. (A 14th perk, [Double Edged Sword](Double_Edged_Sword.md), is not in the loot list.)

You can get Greed items from:

- The **Greed chest** (1 item, always Greed).
- The **Greed Totem** (a random Greed perk or relic, put straight into your inventory; see [Totems](Totems.md)).
- **Shop islands**: every Greed item has a 5% chance to be added to the list of possible pedestal items.
- The **Key Totem** (about 7% of its item rolls ask for a Greed item; see [Keys](Keys.md)).

Rules for Greed items:

- You **can't drop** them ("CAN'T DROP GREED LOOT!").
- [Auto Loot](Auto_Loot.md) never takes a Greed item you don't own yet. It only takes one to level up a Greed mod or perk you already have, and it salvages Greed items last.
- They are priced like Epic items in the shop and when salvaged.
- [Level Up](Level_Up.md) never picks them.

The Endangering [enhancement](Enhancements.md) also has Greed rarity.

## Rarity and prices

Each rarity multiplies the island's price base (see [Shop](Shop.md#prices)) by a fixed factor.

| | Common | Epic | Greed | Legendary |
|---|---|---|---|---|
| Price factor | 90 | 225 | 225 | 630 |
| Price at island 1 | 264 | 661 | 661 | 1,851 |
| Price in keys (unused) | 2 | 5 | 5 | 15 |
| Salvage (level 1) | 66% of price | 66% | 66% | 66% |

See [Shop](Shop.md) for the full price formula and [Salvaging](Salvaging.md).

## See also

- [Loot](Loot.md)
- [Chests](Chests.md)
- [Shop](Shop.md)
- [Enhancements](Enhancements.md)
- [Difficulty](Difficulty.md)

<details><summary>Sources</summary>

- Rarity enum `ECrabRarity` (None 0, Common 1, Epic 2, Legendary 3, Greed 4); item rarity = DA+0x62.
- Rarity roll in the loot function `0x140d167b0`: luck setup `0x140d175f0`..`0x140d176c5` (base 0.5 + `0x140cd1080`; Greed (9) and Key chest (18) pools skip the bonus and Lucky Lock; Lesser pool luck 0; shop `0x140d17629`); Streamer Loot `0x140d17715` (perk 0x3c, Epic = buff, Legendary = buff × 0.2, skipped on shop islands); luck Legendary `0x140d177b5`, island-6 clear `0x140d177e9` -> `0x140cd06f0` (`CurrentIsland == 6`); luck Epic `0x140d177fb`; candidate search Legendary `0x140d17883`, Epic `0x140d17a23`; "upgraded" flag `[rsp+0x40]` -> luck 0 at `0x140d176c5`.
- Luck bonus `0x140cd1080`: 0.125 × modifiers with value < 8, +2 if `GS+0x301` (blessing) or `GS+0x300` (previous blessing, set by `0x140cd30a0` when reward chests spawn) is Gilded (4).
- Lucky Lock: relic 0x12, roll count `0x140d1769d`.
- Greed drop block: inventory UI `0x140d3f9a0` (`0x140d40a2e`). Level Up skips Greed `0x140d0bb00`. Auto Loot lists `0x140cf3ae7`.
- Prices `0x140cd13b0` (rarity 2 and 4 share the same factor; the code shows 180 / 450 / 1260 because the x2 of the rounding is folded in).

</details>
