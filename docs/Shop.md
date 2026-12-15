# Shop

Shop islands sell [loot](Loot.md) for [crystals](Crystals.md); every biome has one, as its 6th island.

There are no enemies to fight (only a [Target Dummy](Target_Dummy.md)), so a shop island never counts as "cleared" (tested in game); you leave through the [portals](Portals.md). Shops are islands 6, 13, 20, 27 of the first loop, then every 7 islands.

## Layout

When the shop island starts, the game places a number of spots in a circle of 7.5 m (750 units) around the shop centre:

`spots = 7 + for each player: (2 + Special Delivery level + 4 if they have Tony's Amulet)`

| Spot | What it is |
|---|---|
| first | **Reroll Totem** (see [below](#rerolls)) |
| last | [Target Dummy](Target_Dummy.md) |
| second to last | **Infinite pedestal** |
| all others | normal **shop pedestals** |

Solo with no items: 9 spots = 1 Reroll Totem, **6 pedestals**, 1 infinite pedestal, 1 dummy (checked in a real run).

- [Special Delivery](Special_Delivery.md): +1 pedestal per level. [Tony's Amulet](Tonys_Amulet.md): +4 pedestals.
- Shop islands also always spawn a few [totems](Totems.md) from the shop totem list.

## What is for sale

- **Normal pedestals** (Random pool): 1 item each, from any pool. Can include relics and [Armor](Armor.md), never Crystal Bundles or keys.
- **Infinite pedestal**: one item you can buy again and again (up to 255 times). No relics, no consumables. Each purchase makes the next one **15% of the base price more expensive**, and it never gets a discount.
- Every pedestal starts at Common. Shop luck is much higher than chest luck: for each item, 60% of the time luck = min(1.25 × island, 200), else the normal 0.5. Each pedestal rolls on its own, so several can be upgraded.
- Every Greed item has a 5% chance to join the list, so Greed items can show up (a real run had one on the first shop).
- The owned-item bias also works here (min(island + 7.5, 75); see [Loot](Loot.md#owned-item-bias-levelling-up)).
- **Island 6, the first shop**, is special: luck can't make Legendary items there, and the owned-item bias is off.

Chance for one normal pedestal to be each rarity:

| Shop island | Legendary | Epic | Common |
|---|---|---|---|
| 6 (first shop) | 0% | 17.6% | 82.4% |
| 13 | 2.5% | 35.8% | 61.7% |
| 20 | 3.8% | 53.5% | 42.7% |
| 27 | 5.1% | 55.7% | 39.2% |
| 34 (first loop) | 6.4% | 54.4% | 39.2% |
| 55 | 10.4% | 50.4% | 39.2% |
| 111 | 20.9% | 39.9% | 39.2% |

From island 22 on, the high-luck roll always gives at least Epic, so Common stays at 39.2%. Legendary keeps rising until luck reaches its cap of 200 at island 160 (30.0% Legendary).

![Rarity of one shop pedestal](img/economy_shop_rarity.svg)

## Prices

All prices come from one formula. `I` = island number, `L` = loop number = floor((I − 1) / 28) (0 for islands 1-28, see [Looping](Looping.md)).

```
base = 1.0165^I × (c1 + c0 × L) × (1 + (0.05 × I)^1.2) × (1 + 0.25 × L)^2.5
c0, c1 = 1.40625, 2.8125   (loop 0 and 1)
c0, c1 = 8.4375, 16.875    (loop 2 and later)
base × 2 with the Ultra Chaos difficulty modifier (not in Arcade/Holdout)

price = round(base × 90)    Common
price = round(base × 225)   Epic or Greed
price = round(base × 630)   Legendary
```

| Island | Common | Epic / Greed | Legendary |
|---|---|---|---|
| 1 | 264 | 661 | 1,851 |
| 6 (1st shop) | 345 | 863 | 2,416 |
| 13 (2nd shop) | 500 | 1,250 | 3,499 |
| 20 (3rd shop) | 702 | 1,756 | 4,916 |
| 27 (4th shop) | 958 | 2,396 | 6,708 |
| 28 | 1,000 | 2,499 | 6,997 |
| 29 (loop 1) | 2,731 | 6,828 | 19,119 |
| 42 | 4,532 | 11,329 | 31,721 |
| 56 | 7,364 | 18,410 | 51,549 |
| 57 (loop 2) | 96,036 | 240,091 | 672,255 |

Checked in real runs: all 35 items on sale on islands 6, 13, 20 and 27 had exactly these prices (with Ultra Chaos exactly double), or 25% less when on sale.

![Shop price by island (no discount)](img/economy_shop_prices.svg)

The same "common price" (`C` below and on other pages) is used all over the economy: [Crystal Bundle](Crystal_Bundle.md) value, [salvage](Salvaging.md) rewards, totem costs, [Paycheck](Paycheck.md) and crystal rocks.

Items can in principle also be priced in keys (Common 2, Epic/Greed 5, Legendary 15) or health (island × 15 / 40 / 120), but shops use crystals.

## Discounts

Each normal pedestal gets a discount `D` (in %) when the shop is filled:

1. Start with the **Tony's Black Card** value: the sum over all players of [Tony's Black Card](Tonys_Black_Card.md) (10% at level 1, less for each extra level), divided by `1 + 0.5 × (players − 1)`.
2. **Sale**: each pedestal has a 15% chance to get +25 (seen in real runs: a 345-crystal item for 259).
3. **[Ring Of Value](Ring_Of_Value.md)**: one pedestal per owner is set to 75.
4. The discount is capped at **75**.
5. **[Corrupt Stocktaker](Corrupt_Stocktaker.md)**: after a reroll (not on the first stocking), two pedestals per owner are set to **99**.

The pedestals are shuffled first, so which ones get the special discounts is random. Ring Of Value and Corrupt Stocktaker start at the same pedestal, so after a reroll the 99% overwrites the 75% one. The infinite pedestal never gets a discount.

Final price: `price − round(price × (D − 15 × times bought) / 100)`, at least 0. ("Times bought" only matters for the infinite pedestal.)

## Buying

When you buy an item:

- Your crystals go down by the price, and your shop purchase counter goes up.
- [Barter Ring](Barter_Ring.md): 20% chance the purchase is free ("Barter Ring gave you the purchase for free!").
- [Valued Customer](Valued_Customer.md): +30 base max health per level on every purchase.
- The item goes into your inventory like any pickup (see [Inventory](Inventory.md)).

## Rerolls

The **Reroll Totem** ("COSTS %d CRYSTALS TO REROLL ALL SHOP PEDESTALS") rolls new items and new discounts for the pedestals. With `n` = the number of this reroll (1 for the first) and `C` = the common price:

`cost = round(0.08 × C × (n × (1 + 0.15 × (n − 1)) + 4 × number of Corrupt Stocktaker owners))`

| Reroll | Cost (× common price) | Island 6 | Island 13 | With 1 Corrupt Stocktaker |
|---|---|---|---|---|
| 1st | 0.08 | 28 | 40 | 0.4 (5×) |
| 2nd | 0.184 | 63 | 92 | 0.504 (2.7×) |
| 3rd | 0.312 | 108 | 156 | 0.632 (2×) |
| 4th | 0.464 | 160 | 232 | 0.784 (1.7×) |
| 5th | 0.64 | 221 | 320 | 0.96 (1.5×) |

The first reroll was checked in a real run: 28, 40, 56 and 77 crystals on islands 6, 13, 20 and 27.

- [Corrupt Stocktaker](Corrupt_Stocktaker.md) adds 0.32 × C to every reroll. Its text says "5x more", which is only true for the first reroll.
- The Reroll Totem can explode like other totems (33% per use, see [Totems](Totems.md#explosion)).

## See also

- [Crystals](Crystals.md)
- [Totems](Totems.md)
- [Loot](Loot.md)
- [Rarity](Rarity.md)
- [Islands](Islands.md)

<details><summary>Sources</summary>

- Shop setup `0x140ce4bb0` (`bInitial` in r15b): pedestal count and layout (radius 750), goods rolled by `0x140ce4580` (pool Random for the normal pedestals, pool NoRelicsOrConsumables for the infinite one, `0x140ce5486`), shuffle `0x140ce54c0`, discounts `0x140ce5568`..`0x140ce5637` (15% sale +25; Ring of Value relic 0x37 sets 75; cap 75; Corrupt Stocktaker relic 0x47 sets 99, counted only when not initial `0x140ce5179`); infinite pedestal skipped.
- Black Card `0x140cd1b70`. Price `0x140cd13b0` (the code shows 180 / 450 / 1260 because the x2 of the engine's round-to-int is folded into the constant; the real factors are half of that, confirmed by real runs). Pedestal price `0x140c91380` / `0x140c91660` (`D − 15 × bought`, `× 0.01`, min 0). Infinite pedestal `MaxPickups` 255.
- Shop luck `0x140d17629` (60% → `min(1.25 × CurrentIsland, 200)`); first-shop rule `0x140cd06f0` (`CurrentIsland == 6`).
- Buy `0x140d20f60` (Barter Ring relic 0x46, Valued Customer perk 4 `0x140d211b1`).
- Reroll cost `0x140c951a0` (Reroll branch `0x140c95314`); use counter `Totem+0x2D4` starts at 1 in the totem constructor `0x140c92020` and goes up after each use (`0x140c93f18`); reroll action `0x140c93e25` → shop reroll `0x140cdcb40`; shop reroll counter PS+0x468.

</details>
