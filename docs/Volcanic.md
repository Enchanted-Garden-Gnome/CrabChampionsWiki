# Volcanic

Volcanic is the fourth and last biome of a loop. Its island 7 (island 28) is the **boss island**, and its water burns.

## Overview

| | |
|---|---|
| Position in the biome order | fourth and last |
| Island numbers | 22-28 (50-56, ...) |
| Water | speed x0.75 and 15 [Fire](Status_Effects.md#fire) stacks |
| Combat hazards | Black Hole Rock, Energy Ring Rock, Fire Rock |
| Physics props | Explosive Barrel, Chaotic Barrel |
| Reward rocks | crystals (medium, mega, challenge, mega challenge), Health Rock, Max Health Rock |

Like every [biome](Biomes.md#island-layout-inside-a-biome) it has 7 [islands](Islands.md): an Arena, three islands you choose, an Arena or [Gauntlet](Gauntlet.md), the [Shop](Shop.md), then the **boss island**.

## Island maps

Map files: `Volcanic_Arena_A` to `Volcanic_Arena_L`, `Volcanic_Horde_A`, `Volcanic_Horde_B`, plus `Desert_Arena_N` in the Arena list (no own elite map: elite/boss islands use `Volcanic_Arena_E`, `_H` and `_J`).

| Island type | Maps that can be picked (spawn weight 1 each) |
|---|---|
| Arena (also Demolition and Gauntlet) | `Volcanic_Arena_A`, `Volcanic_Arena_B`, `Volcanic_Arena_C`, `Volcanic_Arena_D`, `Volcanic_Arena_E`, `Volcanic_Arena_F`, `Volcanic_Arena_G`, `Volcanic_Arena_H`, `Volcanic_Arena_I`, `Volcanic_Arena_J`, `Desert_Arena_N`, `Volcanic_Arena_K`, `Volcanic_Arena_L` |
| Horde | `Volcanic_Horde_A`, `Volcanic_Horde_B` |
| Shop | `Tropical_Shop` |
| Elite / Boss (7th island) | `Volcanic_Arena_E`, `Volcanic_Arena_H`, `Volcanic_Arena_J` |

An early Elite island (island 2 or 4 of the biome) uses an Arena map; only the 7th island uses the Elite list. The game avoids repeating recently used maps.

## Enemies

These are the enemy types allowed in Volcanic. Whether one actually appears also depends on its category, the island number and its spawn cost; see [Enemy Spawning](Enemy_Spawning.md). "(x2)" means the enemy is listed twice in the biome data; the second entry is ignored, so it changes nothing.

| Category | Types | Enemies |
|---|---|---|
| Easy | 4 | [Blocker Crab](Blocker_Crab.md), [Crab](Crab_Enemy.md), [Lightning Slug](Lightning_Slug.md), [Slug](Slug.md) |
| Medium | 13 | [Ant](Ant.md), [Blocker Skull](Blocker_Skull.md), [Fire Pumpkin](Fire_Pumpkin.md), [Fire Slug](Fire_Slug.md) (x2), [Floating Skull](Floating_Skull.md), [Grub](Grub.md), [Laser Skull](Laser_Skull.md), [Limpet](Limpet.md), [Poison Ant](Poison_Ant.md), [Poison Slug](Poison_Slug.md), [Pufferfish](Pufferfish.md), [Skull](Skull.md), [Starfish](Starfish.md) |
| Hard | 20 | [Ancient Rock](Ancient_Rock.md), [Barrage Skull](Barrage_Skull.md), [Chaotic Grub](Chaotic_Grub.md), [Enraged Grub](Enraged_Grub.md), [Fire Ant](Fire_Ant.md), [Fire Crab](Fire_Crab.md) (x2), [Fire Skull](Fire_Skull.md), [Grenade Crab](Grenade_Crab.md), [Hammer Crab](Hammer_Crab.md), [Homing Grub](Homing_Grub.md), [Laser Crab](Laser_Crab.md), [Launcher Crab](Launcher_Crab.md), [Lightning Ant](Lightning_Ant.md), [Lightning Crab](Lightning_Crab.md), [Lightning Skull](Lightning_Skull.md), [Minigun Crab](Minigun_Crab.md), [Poison Crab](Poison_Crab.md), [Poison Skull](Poison_Skull.md), [Shotgun Crab](Shotgun_Crab.md), [Sniper Crab](Sniper_Crab.md) |
| Elite | 9 | [Elite Barrel Skull](Elite_Barrel_Skull.md), [Elite Beam Skull](Elite_Beam_Skull.md), [Elite Fire Crab](Elite_Fire_Crab.md), [Elite Fire Skull](Elite_Fire_Skull.md), [Elite Landmine Limpet](Elite_Landmine_Limpet.md), [Elite Lightning Crab](Elite_Lightning_Crab.md), [Elite Poison Grub](Elite_Poison_Grub.md), [Elite Pumpkin](Elite_Pumpkin.md), [Elite Ramming Grub](Elite_Ramming_Grub.md) |
| Boss | 2 | [Giant Ant](Giant_Ant.md), [King Skull](King_Skull.md) |

Elites appear on elite islands (one elite, more when [looping](Looping.md)) and in some challenge setups; see [Elite Enemies](Elite_Enemies.md).

**Water:** swimming in Volcanic water slows you to 75% speed and applies 15 [Fire](Status_Effects.md#fire) stacks (other biomes only slow you).

**Boss:** the 7th island of the last biome is a [Boss](Bosses.md) island instead of an elite island ([Giant Ant](Giant_Ant.md) or [King Skull](King_Skull.md)). After beating it you choose between the **Crab Island** portal (victory) and the **Loop** portal; see [Runs](Runs.md) and [Looping](Looping.md).

## See also
- [Biomes](Biomes.md)
- [Islands](Islands.md)
- [Runs](Runs.md)
- [Enemies](Enemies.md)
- [Destructibles](Destructibles.md)

<details><summary>Sources</summary>

- Maps, enemies, destructibles and water: data asset `DA_Biome_Volcanic` (`data/biomes.json`).
- Map choice: `0x140cdacf0`. Biome order: `0x140cccf00`.
</details>
