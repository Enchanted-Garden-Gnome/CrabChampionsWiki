# Elite Enemies

Elites are big, tough enemies with many attacks, and the main fight on elite islands.

Some [difficulty modifiers](Difficulty_Modifiers.md) and [blessings](Blessings.md) bring them onto normal islands too. Like every enemy they get stronger with the island number (see [Enemy Scaling](Enemy_Scaling.md)).

## The elites

All elites cost 1,750 spawn points, have spawn weight 0.25, are immune to [Ice](Status_Effects.md#ice) freezing, turn at 90° per second and can never get the Resurrecting [buff](Enemy_Buffs.md).

| Elite | Base health | Armor plates | Biomes | Element (stacks per hit) | Attacks |
|---|---|---|---|---|---|
| [Elite Barrel Skull](Elite_Barrel_Skull.md) | 900 | 0 | all four | – | 3 |
| [Elite Beam Skull](Elite_Beam_Skull.md) | 900 | 0 | all four | – | 6 |
| [Elite Fire Crab](Elite_Fire_Crab.md) | 900 | 0 | Tropical, Desert, Volcanic | Fire 5 | 5 |
| [Elite Fire Skull](Elite_Fire_Skull.md) | 900 | 0 | Tropical, Desert, Volcanic | Fire 5 | 5 |
| [Elite Hornet](Elite_Hornet.md) | 765 | 2 | Desert | – | 4 |
| [Elite Ice Skull](Elite_Ice_Skull.md) | 900 | 0 | Arctic | Ice 33 | 4 |
| [Elite Landmine Limpet](Elite_Landmine_Limpet.md) | 700 | 0 | Tropical, Volcanic | – | 3 |
| [Elite Lightning Crab](Elite_Lightning_Crab.md) | 720 | 2 | all four | Lightning 5 | 5 |
| [Elite Poison Grub](Elite_Poison_Grub.md) | 900 | 0 | Tropical, Desert, Volcanic | Poison 20 | 6 |
| [Elite Pumpkin](Elite_Pumpkin.md) | 900 | 2 | Desert, Volcanic | – | 4 |
| [Elite Ramming Grub](Elite_Ramming_Grub.md) | 900 | 0 | Tropical, Desert, Volcanic | – | 3 |

Each armor plate holds 15% of max health (see [Enemy Scaling](Enemy_Scaling.md#armor-plates)).

Elites with summon attacks call **lesser** enemies (no drops, not needed to clear the island): [Elite Fire Crab](Elite_Fire_Crab.md) → [Fire Crabs](Fire_Crab.md) (max 6 alive), [Elite Landmine Limpet](Elite_Landmine_Limpet.md) → [Limpets](Limpet.md) (max 4), [Elite Poison Grub](Elite_Poison_Grub.md) → 6 [Grubs](Grub.md) per summon (max 24), [Elite Pumpkin](Elite_Pumpkin.md) → 1 [Pumpkin](Pumpkin.md) + 4 [Mini Pumpkins](Mini_Pumpkin.md) per summon (max 10). The [Elite Pumpkin](Elite_Pumpkin.md) also has the normal 25% chance to release 2 [Mini Pumpkins](Mini_Pumpkin.md) when it dies.

## Where elites appear

| Source | What happens |
|---|---|
| Elite island | One elite picked by weight from the biome's elites, plus extra elites (below). |
| Ambushing Elites ([difficulty modifier](Difficulty_Modifiers.md)) | One extra elite on island 3 of every biome (checked in a real run, with 75% health). |
| Death Wish ([blessing](Blessings.md)) | One elite at the start of the island. |
| Wandering Elites (difficulty modifier) | Elites and bosses may be bought for Arena wave 2 like normal enemies (if the wave budget reaches 1,750). |
| [Holdout](Holdout.md) | An elite every 8th wave from wave 15. |
| Impossible Mode II | Elites and bosses get ×1.1 spawn weight in normal waves. |

Extra elites on an elite island = min(loops, 2) + 1 for Unfair Bosses + (whole part of the enemy spawn multiplier − 1) + 2 × XL level (same as [bosses](Bosses.md#which-boss-you-get)). Checked in a real run: 1 elite without modifiers, 2 with Unfair Bosses.

## Differences from normal enemies

- On a normal island an elite has only **75%** health (a boss 50%).
- On elite and boss islands the extra-player health bonus is bigger (see [Enemy Scaling](Enemy_Scaling.md#health)).
- On an elite island in the first biome, enemy damage is a little lower (the `+0.75` in the damage formula becomes `+0.495`).
- Elites only get random [buffs](Enemy_Buffs.md) from the Buffed Enemies modifier if Impossible Mode III is also on (or from the Buffed Enemies challenge).
- While [looping](Looping.md), an elite spawns taking only **half** damage and half status-effect stacks. This recovers to full over about 20 s (see [Enemy Attacks](Enemy_Attacks.md#enemies-that-take-reduced-damage)).
- [Elite Landmine Limpet](Elite_Landmine_Limpet.md) takes only 20% damage and stacks while it is not attacking.
- With [Snailed](Difficulty_Modifiers.md), an elite releases an [Immortal Snail](Immortal_Snail.md) when it dies.
- [Crystal](Crystals.md) drop: 289 on island 1, 702 on island 28 (before bonuses), about 125 times an Easy enemy.

## See also
- [Bosses](Bosses.md)
- [Enemy Spawning](Enemy_Spawning.md)
- [Enemy Attacks](Enemy_Attacks.md)
- [Islands](Islands.md)

<details><summary>Sources</summary>

- Elite data: `data/enemies.json` (`EnemyCategory` Elite, `SpawnCost`, `SpawnWeight`, `ArmorPlates`).
- Spawn and extra copies `0x140ce5700` (count at `0x140ce5912`); Ambushing Elites and Death Wish `0x140cdd700`.
- Health on normal islands x0.75 `0x140c832ca`; buff rules `0x140c82f70`.
- Damage constant x0.66 on an elite island in biome 1: `0x140cdc92c` (any player count).
- Half damage while looping: set `0x140c80703`, applied `0x140c85488`, recovery `0x140c892d3`.
- Crystals: size 125 at `0x140c81657`.

</details>
