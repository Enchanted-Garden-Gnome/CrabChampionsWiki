# Enhancements

Enhancements are extra effects forged onto an item, such as "Bouncing", "Homing" or "Doubling"; you get them from anvils and the Enhancement Totem.

Most enhancements change the [projectiles](Projectiles.md) the item creates. See [Anvils](#anvils) and the Enhancement [Totem](Totems.md) for how you get them.

## Which items can be enhanced

Only items marked enhanceable in the data can take them:

| Type | Meaning | Items |
|---|---|---|
| Not enhanceable | can't be enhanced | everything else |
| Enhanceable | any enhancement | 17 weapon mods, 10 ability mods, 2 perks ([Dagger Dash](Dagger_Dash.md), [Orbiting Scythes](Orbiting_Scythes.md)) |
| Enhanceable, non-elemental | no elemental enhancements from Random | [Arcane Blast](Arcane_Blast.md), [Fireball Shot](Fireball_Shot.md) |
| Enhanceable, non-homing | never Homing from Random | [Drill Shot](Drill_Shot.md), [Homing Blades](Homing_Blades.md), [Link Shot](Link_Shot.md), [Proximity Barrage](Proximity_Barrage.md), [Thorn Shot](Thorn_Shot.md), [Torpedo Shot](Torpedo_Shot.md), [Spinning Blade](Spinning_Blade.md), [Thorn Explosion](Thorn_Explosion.md) |

The inventory shows an "enhanceable" icon on these items. An item can hold at most **8 enhancements** ("NOT ENHANCEABLE: AT MAX ENHANCEMENTS"). No melee mod or relic is enhanceable in the current data (the code could enhance melee mods, but none is marked). Enhancements stay on the item when you drop it, and add to its [salvage](Salvaging.md) value.

## All enhancements

The rarity sets the anvil odds and the [salvage](Salvaging.md) value. Descriptions are the game's own text.

| # | Enhancement | Rarity | Game description |
|---|---|---|---|
| 1 | Bouncing | Common | Adds 3 bounces and increases damage by 100% after each bounce |
| 2 | Accelerating | Common | Increases damage by 50% but starts slow and accelerates over time |
| 3 | Zigging | Common | Increases damage by 50% but moves in zig zag patterns |
| 4 | Spiraling | Common | Increases damage by 50% but moves in spiral patterns |
| 5 | Snaking | Common | Increases damage by 50% but moves in a snakelike pattern |
| 6 | Returning | Common | Increases damage by 50% and flies back towards the spawn point after a short delay |
| 7 | Orbiting | Common | Increases damage by 50% but orbits around the spawn point |
| 8 | Chipping | Common | Increases damage by 50% but damage is dealt over time |
| 9 | Sticky | Common | Sticks to enemies and increases damage by 50% |
| 10 | Growing | Common | Increases size and damage by 50% but reduces speed by 20% |
| 11 | Freezing | Common | Applies 50 ice stacks when dealing damage |
| 12 | Flaming | Common | Applies 50 fire stacks when dealing damage |
| 13 | Electrifying | Common | Applies 50 lightning stacks when dealing damage |
| 14 | Toxifying | Common | Applies 50 poison stacks when dealing damage |
| 15 | Arcanifying | Common | Applies 50 arcane stacks when dealing damage |
| 16 | Persisting | Common | Increases projectile lifetime by 1 second |
| 17 | Repeating | Common | 50% chance for this projectile to explode twice; several copies each roll 50% until one succeeds |
| 18 | Doubling | Epic | Fires an extra projectile |
| 19 | Targeting | Epic | Copies of this projectile target nearby enemies on impact |
| 20 | Damaging | Epic | Increases damage by 100% |
| 21 | Booming | Epic | Increases damage radius by 100% |
| 22 | Tripling | Legendary | Fires an extra 2 projectiles |
| 23 | Splitting | Legendary | Splits into 2 smaller projectiles while in the air |
| 24 | Scattering | Legendary | Scatters into 2 smaller projectiles on impact |
| 25 | Expanding | Legendary | Spawns a circle of projectiles when expiring |
| 26 | Homing | Legendary | Homes to nearby enemies |
| 27 | Endangering | Greed | Increases damage by 250% but it can also damage you |
| 28 | Random | - | turns into a random enhancement when applied |

On [Shotgun Blast](Shotgun_Blast.md) pellets the elemental enhancements give only half the stacks (25 instead of 50).

Elemental stacks are explained on [Status Effects](Status_Effects.md); projectile behaviour on [Projectiles](Projectiles.md).

## Anvils

Anvils appear:

- as the island reward when you chose an **Anvil** portal (see [Portals](Portals.md)): **3 anvils**, or **5** with [Blacksmith Amulet](Blacksmith_Amulet.md), in a 6 m circle. If you have no item that can take another enhancement, you get a Random [chest](Chests.md) instead.
- one bonus anvil next to your reward chests with the **Forged** [blessing](Blessings.md).

Each anvil shows one enhancement. Rules:

- Only the owner can use it ("ONLY %s CAN USE THIS ANVIL").
- You may use **one** anvil per island, or **two** with [Blacksmith Ring](Blacksmith_Ring.md) ("YOU HAVE ALREADY CHOSEN AN ANVIL!").
- Using an anvil opens the inventory: you pick an enhanceable item with fewer than 8 enhancements, and the anvil's enhancement is added. It is free.

### Anvil odds

Each anvil's enhancement is picked from types 1-27 by weight, and anvils on the same island never repeat a type:

| Rarity | Weight each | Types | Chance (first anvil) | With Golden Hammer lvl 1 |
|---|---|---|---|---|
| Common | 1 | 17 | 90.4% | 86.5% |
| Epic | 0.3 × G | 4 | 6.4% | 9.2% |
| Legendary | 0.1 × G | 5 | 2.7% | 3.8% |
| Greed (Endangering) | 0.1 | 1 | 0.5% | 0.5% |

`G = 1 + Golden Hammer value` ([Golden Hammer](Golden_Hammer.md): +50% per level).

## Random enhancement

The Enhancement Totem always adds the **Random** type. When it is applied, it becomes one of types 1-27, weighted like an anvil (no Golden Hammer), except:

- never Returning, Orbiting or Endangering;
- if the item already has an elemental enhancement (Freezing ... Arcanifying), only that same element can be picked again;
- non-elemental items get no elemental enhancement;
- non-homing items never get Homing.

Duplicates of other types are allowed (stacking the same enhancement).

The Enhancement Totem picks the item for you: a random item with a free enhancement slot, looking at weapon mods first, then ability mods, melee mods, perks. It costs round(0.6 × Epic shop price) crystals: 518 at the first shop (see [Totems](Totems.md)).

## See also

- [Totems](Totems.md)
- [Projectiles](Projectiles.md)
- [Inventory](Inventory.md)
- [Salvaging](Salvaging.md)
- [Golden Hammer](Golden_Hammer.md)

<details><summary>Sources</summary>

- Enums: `ECrabEnhanceableType` (NotEnhanceable 0, Enhanceable 1, EnhanceableNonElemental 2, EnhanceableNonHoming 3), `ECrabEnhancementType` (1-28 as in the table). Anvil actor `BP_Anvil`.
- Enhancement rarity `0x140d14140` (1-17 Common, 18-21 Epic, 22-26 Legendary, 27+ Greed).
- Anvil weights `0x140d15830` (Common 1, Epic 0.3 × G, Legendary 0.1 × G, Greed 0.1; G = 1 + Golden Hammer).
- Anvil checks `0x140c8b560` / `0x140c8ac60` (owner; chosen anvils < 1 + Blacksmith Ring); apply `0x140cfc0c0`; add enhancement to weapon mod / ability mod / melee mod / perk `0x140d02d60` / `0x140d01a60` / `0x140d01e10` / `0x140d02210`; "has an item with < 8 enhancements" `0x140d04790`.
- Random enhancement resolve `0x140d07a00`. Enhancement Totem: `0x140c93250` (item search order), cost `0x140c952b3` (`round(0.6 × Epic price)`, the folded constant is 1.2).
- Anvil reward count and Random-chest fallback: `0x140ce1cb0`.

</details>
