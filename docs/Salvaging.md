# Salvaging

Salvaging destroys a pickup lying on the ground and gives you [crystals](Crystals.md) for it, about two thirds of its shop price.

You hold the Salvage key on a pickup, for example an item in an open [chest](Chests.md). From a reward chest you either take one item **or** salvage one.

## Salvage reward

Every pickup gets its salvage value when it is created:

`reward = ceil(0.66 × P × level) + ceil(0.66 × P_e) for each enhancement`

- `P` = the [shop](Shop.md#prices) price of the item's [rarity](Rarity.md) at the island where the pickup was created (Greed counts as Epic).
- `level` = the pickup's level (1 for chest items; dropped items keep their level).
- `P_e` = the shop price of each [enhancement](Enhancements.md)'s rarity.

So salvaging gives **66% of the shop price** per level.

| Island | Common | Epic / Greed | Legendary | Common lvl 3 | Legendary lvl 3 |
|---|---|---|---|---|---|
| 1 | 175 | 437 | 1,222 | 523 | 3,665 |
| 5 | 216 | 540 | 1,510 | 648 | 4,529 |
| 10 | 283 | 707 | 1,977 | 848 | 5,931 |
| 15 | 365 | 913 | 2,554 | 1,095 | 7,661 |
| 20 | 464 | 1,159 | 3,245 | 1,390 | 9,734 |
| 28 | 660 | 1,650 | 4,619 | 1,981 | 13,855 |
| 29 (loop 1) | 1,803 | 4,507 | 12,619 | 5,408 | 37,856 |

The level 1 values were checked in real runs: about 190 items on islands 1 to 30 all matched. With Ultra Chaos the values are doubled, like the prices.

## What can be salvaged

A pickup can be salvaged only if:

- it belongs to you or to nobody (you can't salvage a teammate's chest items),
- you don't have [Hoarder Backpack](Hoarder_Backpack.md),
- it is **not a weapon, ability or melee weapon** (they are worth 0),
- it is **not a [Crystal Bundle](Crystal_Bundle.md)** (worth 0) and **not a [key](Keys.md)**,
- it is **free** (shop items with a price can't be salvaged),
- it has not been picked up yet.

[Armor](Armor.md) can be salvaged (Common value). Greed items can be salvaged too.

## What happens

- You get the crystals, the pickup disappears, and the rest of the chest disappears as with a normal pick.
- Your "times salvaged" counter goes up (challenge: "Salvage 100 pickups in a single run").
- [Nourishing Salvage](Nourishing_Salvage.md): +1 armor plate per salvage ("Nourishing Salvage increased armor by 1 plate").
- After salvaging from the reward chest, the [portals](Portals.md) appear (tested in game).

To salvage an item you own, first drop it from the [inventory](Inventory.md); it lands as a pickup that keeps its level and enhancements, so its salvage value includes them.

[Auto Loot](Auto_Loot.md) salvages the rarest item of a chest when nothing fits in your inventory.

## See also

- [Crystals](Crystals.md)
- [Inventory](Inventory.md)
- [Auto Loot](Auto_Loot.md)
- [Chests](Chests.md)
- [Shop](Shop.md)

<details><summary>Sources</summary>

- Pickup init `0x140d22380`: `SalvageReward` (pickup+0x2C0) = `ceil(0.66 × price × level)` at `0x140d225ab`, plus `ceil(0.66 × price)` per enhancement (the folded constant is 1.32, see [Shop](Shop.md) sources; `0x140d22615`, enhancement rarity from `0x140d14140`); pickup types Weapon/Ability/Melee → 0; Crystal Bundle → amount 2 × price, reward 0 (`0x140d22528`).
- CanSalvage `0x140d20610`: owner check, Hoarder Backpack relic 0x4f, Key consumable type 3, `Cost < 1`, reward > 0, not yet picked up.
- DoSalvage `0x140d222f0`; server `0x140cfd190` (Nourishing Salvage armor). Counter `PS.NumTimesSalvaged`.

</details>
