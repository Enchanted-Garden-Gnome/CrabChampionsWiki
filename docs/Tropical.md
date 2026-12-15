# Tropical

Tropical is the first biome of every run and every loop (unless the biome order is shuffled). Beaches, palm trees and the basic enemies.

## Overview

| | |
|---|---|
| Position in the biome order | first |
| Island numbers | 1-7 (29-35, 57-63, ... on later loops) |
| Water | speed x0.75 |
| Combat hazards | Energy Ring Rock, Fire Rock |
| Physics props | Explosive Barrel, Chaotic Barrel |
| Reward rocks | crystals (medium, mega, challenge, mega challenge), Health Rock, Max Health Rock |

Like every [biome](Biomes.md#island-layout-inside-a-biome) it has 7 [islands](Islands.md): an Arena, three islands you choose, an Arena or [Gauntlet](Gauntlet.md), the [Shop](Shop.md), then an [elite](Elite_Enemies.md) island.

## Island maps

Map files: `Tropical_Arena_A` to `Tropical_Arena_L`, `Tropical_Elite_A`, `Tropical_Horde_A` to `_C`, `Tropical_Shop` (used by every biome) and `Tropical_Parkour_A` (unused, see [Parkour](Parkour.md)).

| Island type | Maps that can be picked (spawn weight 1 each) |
|---|---|
| Arena (also Demolition and Gauntlet) | `Tropical_Arena_A`, `Tropical_Arena_B`, `Tropical_Arena_C`, `Tropical_Arena_D`, `Tropical_Arena_E`, `Tropical_Arena_F`, `Tropical_Arena_G`, `Tropical_Arena_H`, `Tropical_Arena_I`, `Tropical_Arena_J`, `Tropical_Arena_K`, `Tropical_Arena_L`, `Tropical_Horde_C` |
| Horde | `Tropical_Horde_A`, `Tropical_Horde_B`, `Tropical_Horde_C`, `Tropical_Arena_K` |
| Shop | `Tropical_Shop` |
| Elite / Boss (7th island) | `Tropical_Elite_A`, `Tropical_Arena_B` |

An early Elite island (island 2 or 4 of the biome) uses an Arena map; only the 7th island uses the Elite list. The game avoids repeating recently used maps.

## Enemies

These are the enemy types allowed in Tropical. Whether one actually appears also depends on its category, the island number and its spawn cost; see [Enemy Spawning](Enemy_Spawning.md). "(x2)" means the enemy is listed twice in the biome data; the second entry is ignored, so it changes nothing.

| Category | Types | Enemies |
|---|---|---|
| Easy | 4 | [Blocker Crab](Blocker_Crab.md), [Crab](Crab_Enemy.md), [Lightning Slug](Lightning_Slug.md), [Slug](Slug.md) |
| Medium | 13 | [Ant](Ant.md), [Blocker Skull](Blocker_Skull.md), [Fire Slug](Fire_Slug.md) (x2), [Floating Skull](Floating_Skull.md), [Grub](Grub.md), [Laser Skull](Laser_Skull.md), [Limpet](Limpet.md), [Poison Ant](Poison_Ant.md), [Poison Slug](Poison_Slug.md), [Pufferfish](Pufferfish.md), [Pumpkin](Pumpkin.md), [Skull](Skull.md), [Starfish](Starfish.md) |
| Hard | 20 | [Ancient Rock](Ancient_Rock.md), [Barrage Skull](Barrage_Skull.md), [Chaotic Grub](Chaotic_Grub.md), [Enraged Grub](Enraged_Grub.md), [Fire Ant](Fire_Ant.md), [Fire Crab](Fire_Crab.md) (x2), [Fire Skull](Fire_Skull.md), [Grenade Crab](Grenade_Crab.md), [Hammer Crab](Hammer_Crab.md), [Homing Grub](Homing_Grub.md), [Laser Crab](Laser_Crab.md), [Launcher Crab](Launcher_Crab.md), [Lightning Ant](Lightning_Ant.md), [Lightning Crab](Lightning_Crab.md), [Lightning Skull](Lightning_Skull.md), [Minigun Crab](Minigun_Crab.md), [Poison Crab](Poison_Crab.md), [Poison Skull](Poison_Skull.md), [Shotgun Crab](Shotgun_Crab.md), [Sniper Crab](Sniper_Crab.md) |
| Elite | 8 | [Elite Barrel Skull](Elite_Barrel_Skull.md), [Elite Beam Skull](Elite_Beam_Skull.md), [Elite Fire Crab](Elite_Fire_Crab.md), [Elite Fire Skull](Elite_Fire_Skull.md), [Elite Landmine Limpet](Elite_Landmine_Limpet.md), [Elite Lightning Crab](Elite_Lightning_Crab.md), [Elite Poison Grub](Elite_Poison_Grub.md), [Elite Ramming Grub](Elite_Ramming_Grub.md) |
| Boss | 2 | [Giant Ant](Giant_Ant.md), [King Skull](King_Skull.md) |

Elites appear on elite islands (one elite, more when [looping](Looping.md)) and in some challenge setups; see [Elite Enemies](Elite_Enemies.md).

## See also
- [Biomes](Biomes.md)
- [Islands](Islands.md)
- [Runs](Runs.md)
- [Enemies](Enemies.md)
- [Destructibles](Destructibles.md)

<details><summary>Sources</summary>

- Maps, enemies, destructibles and water: data asset `DA_Biome_Tropical` (`data/biomes.json`).
- Map choice: `0x140cdacf0`. Biome order: `0x140cccf00`.
</details>
