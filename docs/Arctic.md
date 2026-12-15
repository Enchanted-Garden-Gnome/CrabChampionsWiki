# Arctic

Arctic is the second biome. It has the smallest enemy pool: no basic Crabs, Ants, Grubs, Pufferfish, Limpets or Starfish, but ice enemies such as the [Ice Crab](Ice_Crab.md), [Ice Ant](Ice_Ant.md) and [Ice Pumpkin](Ice_Pumpkin.md).

## Overview

| | |
|---|---|
| Position in the biome order | second |
| Island numbers | 8-14 (36-42, ...) |
| Water | speed x0.75 |
| Combat hazards | Energy Ring Rock, Ice Rock |
| Physics props | Explosive Barrel, Chaotic Barrel |
| Reward rocks | crystals (medium, mega, challenge, mega challenge), Health Rock, Max Health Rock |

Like every [biome](Biomes.md#island-layout-inside-a-biome) it has 7 [islands](Islands.md): an Arena, three islands you choose, an Arena or [Gauntlet](Gauntlet.md), the [Shop](Shop.md), then an [elite](Elite_Enemies.md) island.

## Island maps

Map files: `Arctic_Arena_A` to `Arctic_Arena_K`, `Arctic_Elite_A`, `Arctic_Horde_A`, `Arctic_Horde_B`.

| Island type | Maps that can be picked (spawn weight 1 each) |
|---|---|
| Arena (also Demolition and Gauntlet) | `Arctic_Arena_A`, `Arctic_Arena_B`, `Arctic_Arena_C`, `Arctic_Arena_D`, `Arctic_Arena_E`, `Arctic_Arena_F`, `Arctic_Arena_G`, `Arctic_Arena_H`, `Arctic_Elite_A`, `Arctic_Horde_B`, `Arctic_Arena_I`, `Arctic_Arena_J`, `Arctic_Arena_K` |
| Horde | `Arctic_Horde_A`, `Arctic_Horde_B`, `Arctic_Arena_K` |
| Shop | `Tropical_Shop` |
| Elite / Boss (7th island) | `Arctic_Elite_A`, `Arctic_Arena_B` |

An early Elite island (island 2 or 4 of the biome) uses an Arena map; only the 7th island uses the Elite list. The game avoids repeating recently used maps.

## Enemies

These are the enemy types allowed in Arctic. Whether one actually appears also depends on its category, the island number and its spawn cost; see [Enemy Spawning](Enemy_Spawning.md). "(x2)" means the enemy is listed twice in the biome data; the second entry is ignored, so it changes nothing.

| Category | Types | Enemies |
|---|---|---|
| Easy | 3 | [Blocker Crab](Blocker_Crab.md), [Ice Crab](Ice_Crab.md), [Slug](Slug.md) |
| Medium | 5 | [Blocker Skull](Blocker_Skull.md), [Ice Pumpkin](Ice_Pumpkin.md), [Ice Slug](Ice_Slug.md), [Laser Skull](Laser_Skull.md), [Skull](Skull.md) |
| Hard | 13 | [Ancient Rock](Ancient_Rock.md), [Chaotic Grub](Chaotic_Grub.md), [Enraged Grub](Enraged_Grub.md), [Grenade Crab](Grenade_Crab.md), [Hammer Crab](Hammer_Crab.md), [Homing Grub](Homing_Grub.md), [Ice Ant](Ice_Ant.md), [Ice Skull](Ice_Skull.md), [Laser Crab](Laser_Crab.md), [Launcher Crab](Launcher_Crab.md), [Minigun Crab](Minigun_Crab.md), [Shotgun Crab](Shotgun_Crab.md), [Sniper Crab](Sniper_Crab.md) |
| Elite | 4 | [Elite Barrel Skull](Elite_Barrel_Skull.md), [Elite Beam Skull](Elite_Beam_Skull.md), [Elite Ice Skull](Elite_Ice_Skull.md), [Elite Lightning Crab](Elite_Lightning_Crab.md) |
| Boss | 2 | [Giant Ant](Giant_Ant.md), [King Skull](King_Skull.md) |

Elites appear on elite islands (one elite, more when [looping](Looping.md)) and in some challenge setups; see [Elite Enemies](Elite_Enemies.md).

Arctic has only 4 elite types, so its elite islands are less varied.

## See also
- [Biomes](Biomes.md)
- [Islands](Islands.md)
- [Runs](Runs.md)
- [Enemies](Enemies.md)
- [Destructibles](Destructibles.md)

<details><summary>Sources</summary>

- Maps, enemies, destructibles and water: data asset `DA_Biome_Arctic` (`data/biomes.json`).
- Map choice: `0x140cdacf0`. Biome order: `0x140cccf00`.
</details>
