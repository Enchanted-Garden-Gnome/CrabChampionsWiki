# Desert

Desert is the third biome. It adds scorpions and hornets: [Scorpion](Scorpion.md), [Mini Scorpion](Mini_Scorpion.md), [Hornet](Hornet.md) and [Elite Hornet](Elite_Hornet.md) only appear here.

## Overview

| | |
|---|---|
| Position in the biome order | third |
| Island numbers | 15-21 (43-49, ...) |
| Water | speed x0.75 |
| Combat hazards | Cactus, Resin Hornet nest, Lightning Rock |
| Physics props | Explosive Barrel, Chaotic Barrel, Pot |
| Reward rocks | crystals (medium, mega, challenge, mega challenge), Health Rock, Max Health Rock |

Like every [biome](Biomes.md#island-layout-inside-a-biome) it has 7 [islands](Islands.md): an Arena, three islands you choose, an Arena or [Gauntlet](Gauntlet.md), the [Shop](Shop.md), then an [elite](Elite_Enemies.md) island.

## Island maps

Map files: `Desert_Arena_A` to `Desert_Arena_O`, `Desert_Horde_A` (no own elite map: elite islands use `Desert_Arena_A` and `Desert_Arena_I`).

| Island type | Maps that can be picked (spawn weight 1 each) |
|---|---|
| Arena (also Demolition and Gauntlet) | `Desert_Arena_A`, `Desert_Arena_B`, `Desert_Arena_C`, `Desert_Arena_D`, `Desert_Arena_E`, `Desert_Arena_F`, `Desert_Arena_G`, `Desert_Arena_H`, `Desert_Arena_I`, `Desert_Arena_J`, `Desert_Arena_K`, `Desert_Arena_L`, `Desert_Arena_M`, `Desert_Arena_N`, `Desert_Arena_O` |
| Horde | `Desert_Horde_A`, `Desert_Arena_L`, `Desert_Arena_O` |
| Shop | `Tropical_Shop` |
| Elite / Boss (7th island) | `Desert_Arena_A`, `Desert_Arena_I` |

An early Elite island (island 2 or 4 of the biome) uses an Arena map; only the 7th island uses the Elite list. The game avoids repeating recently used maps.

## Enemies

These are the enemy types allowed in Desert. Whether one actually appears also depends on its category, the island number and its spawn cost; see [Enemy Spawning](Enemy_Spawning.md). "(x2)" means the enemy is listed twice in the biome data; the second entry is ignored, so it changes nothing.

| Category | Types | Enemies |
|---|---|---|
| Easy | 4 | [Crab](Crab_Enemy.md), [Lightning Slug](Lightning_Slug.md), [Mini Scorpion](Mini_Scorpion.md), [Slug](Slug.md) |
| Medium | 14 | [Ant](Ant.md), [Blocker Skull](Blocker_Skull.md), [Fire Slug](Fire_Slug.md) (x2), [Floating Skull](Floating_Skull.md), [Grub](Grub.md), [Hornet](Hornet.md), [Laser Skull](Laser_Skull.md), [Limpet](Limpet.md), [Poison Ant](Poison_Ant.md), [Poison Slug](Poison_Slug.md), [Pufferfish](Pufferfish.md), [Pumpkin](Pumpkin.md), [Skull](Skull.md), [Starfish](Starfish.md) |
| Hard | 21 | [Ancient Rock](Ancient_Rock.md), [Barrage Skull](Barrage_Skull.md), [Chaotic Grub](Chaotic_Grub.md), [Enraged Grub](Enraged_Grub.md), [Fire Ant](Fire_Ant.md), [Fire Crab](Fire_Crab.md) (x2), [Fire Skull](Fire_Skull.md), [Grenade Crab](Grenade_Crab.md), [Hammer Crab](Hammer_Crab.md), [Homing Grub](Homing_Grub.md), [Laser Crab](Laser_Crab.md), [Launcher Crab](Launcher_Crab.md), [Lightning Ant](Lightning_Ant.md), [Lightning Crab](Lightning_Crab.md), [Lightning Skull](Lightning_Skull.md), [Minigun Crab](Minigun_Crab.md), [Poison Crab](Poison_Crab.md), [Poison Skull](Poison_Skull.md), [Scorpion](Scorpion.md), [Shotgun Crab](Shotgun_Crab.md), [Sniper Crab](Sniper_Crab.md) |
| Elite | 9 | [Elite Barrel Skull](Elite_Barrel_Skull.md), [Elite Beam Skull](Elite_Beam_Skull.md), [Elite Fire Crab](Elite_Fire_Crab.md), [Elite Fire Skull](Elite_Fire_Skull.md), [Elite Hornet](Elite_Hornet.md), [Elite Lightning Crab](Elite_Lightning_Crab.md), [Elite Poison Grub](Elite_Poison_Grub.md), [Elite Pumpkin](Elite_Pumpkin.md), [Elite Ramming Grub](Elite_Ramming_Grub.md) |
| Boss | 2 | [Giant Ant](Giant_Ant.md), [King Skull](King_Skull.md) |

Elites appear on elite islands (one elite, more when [looping](Looping.md)) and in some challenge setups; see [Elite Enemies](Elite_Enemies.md).

Desert is the only biome with Pots as physics props.

## See also
- [Biomes](Biomes.md)
- [Islands](Islands.md)
- [Runs](Runs.md)
- [Enemies](Enemies.md)
- [Destructibles](Destructibles.md)

<details><summary>Sources</summary>

- Maps, enemies, destructibles and water: data asset `DA_Biome_Desert` (`data/biomes.json`).
- Map choice: `0x140cdacf0`. Biome order: `0x140cccf00`.
</details>
