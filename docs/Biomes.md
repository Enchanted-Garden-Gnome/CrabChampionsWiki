# Biomes

A biome is a themed group of 7 [islands](Islands.md). A normal [run](Runs.md) goes through 4 biomes, so one loop is 28 islands. Each biome has its own island maps, enemy list, destructibles and music.

## The four biomes

| Order | Biome | Islands (first loop) | Shop map | Water |
|---|---|---|---|---|
| 1 | [Tropical](Tropical.md) | 1-7 | `Tropical_Shop` | slows you to 75% speed |
| 2 | [Arctic](Arctic.md) | 8-14 | `Tropical_Shop` | slows you to 75% speed |
| 3 | [Desert](Desert.md) | 15-21 | `Tropical_Shop` | slows you to 75% speed |
| 4 | [Volcanic](Volcanic.md) | 22-28 | `Tropical_Shop` | slows you to 75% speed **and** gives 15 [Fire](Status_Effects.md#fire) stacks |

- **Order:** always Tropical -> Arctic -> Desert -> Volcanic. The only exception: if **all 16** [difficulty modifiers](Difficulty_Modifiers.md) are turned on (all 8 red ones and all 8 flex ones), the order is shuffled at the start of the run and at every [loop](Looping.md).
- **Moving on:** after island 7 of a biome you get a single **Biome** [portal](Portals.md). It takes you to island 1 of the next biome in the order.
- **Last biome:** the 4th biome of each loop ends with a [boss](Bosses.md) island instead of an elite island.
- Every biome uses the same shop map (`Tropical_Shop`).

## Island layout inside a biome

| Position | Island | Notes |
|---|---|---|
| 1 | Arena | Always an Arena (you arrive through the New Run, Biome or Loop portal). |
| 2-5 | your choice | Usually 3 portals: Arena, Horde, Demolition, sometimes Elite or Gauntlet. See [Portals](Portals.md). |
| 6 | Shop | [Tony's shop](Shop.md). |
| 7 | Elite | One [elite enemy](Elite_Enemies.md) (boss in the 4th biome). Plays the boss music. |

## What a biome defines

Each biome sets:

- **Island lists** - which maps can be picked for Arena, Horde, Shop and Elite islands. Each map has a spawn weight (all are 1). The Parkour lists are empty in every biome.
- **Enemies** - the enemy types that may spawn there. Which of them really spawn also depends on the enemy's own rules (category, start island, spawn cost); see [Enemy Spawning](Enemy_Spawning.md).
- **Destructibles** - combat hazards (rocks, cacti...), reward rocks (crystals, health rocks) and physics props (barrels, pots); see [Destructibles](Destructibles.md).
- **Water** - speed multiplier and an optional status effect while underwater.
- Ambience, music and shop music.

## Comparison

| | Tropical | Arctic | Desert | Volcanic |
|---|---|---|---|---|
| Arena maps | 13 | 13 | 15 | 13 |
| Horde maps | 4 | 3 | 3 | 2 |
| Elite maps | 2 | 2 | 2 | 3 |
| Enemy types (unique) | 47 | 27 | 50 | 48 |
| Elite types | 8 | 4 | 9 | 9 |
| Combat hazards | Energy Ring Rock, Fire Rock | Energy Ring Rock, Ice Rock | Cactus, Resin Hornet nest, Lightning Rock | Black Hole Rock, Energy Ring Rock, Fire Rock |
| Underwater effect | none | none | none | 15 Fire stacks |

Some maps are shared between lists (for example a Horde map that is also in the Arena list), and Volcanic borrows `Desert_Arena_N`. Tropical, Desert and Volcanic list [Fire Slug](Fire_Slug.md) and [Fire Crab](Fire_Crab.md) twice. The second entry is ignored, so it changes nothing.

Arctic is the most different biome: it has no basic [Crab](Crab_Enemy.md), [Ant](Ant.md), [Grub](Grub.md), [Pufferfish](Pufferfish.md), [Limpet](Limpet.md) or [Starfish](Starfish.md), and uses [Ice Crab](Ice_Crab.md) and ice enemies instead.

## Bosses

Both [bosses](Bosses.md), [Giant Ant](Giant_Ant.md) and [King Skull](King_Skull.md), are in every biome's enemy list. A boss island picks one of them at random.

## See also
- [Runs](Runs.md)
- [Islands](Islands.md)
- [Portals](Portals.md)
- [Looping](Looping.md)
- [Enemy Spawning](Enemy_Spawning.md)
- [Destructibles](Destructibles.md)

<details><summary>Sources</summary>

- Biome data assets `DA_Biome_*` (`data/biomes.json`).
- Biome order (shuffled only if all 8 red and all 8 flex modifiers are on, `0x140cd05a0`): `0x140cccf00`. Next biome: `0x140ccead0`.
- Duplicate enemies are skipped when the wave's type list is built: `0x140cd9813`.
- Map choice: `0x140cdacf0`. Elite / boss pick (weighted random): `0x140ce5700`, `0x140cda4f0`.
</details>
