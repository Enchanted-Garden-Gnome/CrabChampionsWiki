# Bosses

Bosses are the strongest enemies: there are two, [King Skull](King_Skull.md) and [Giant Ant](Giant_Ant.md).

A boss island ends the last [biome](Biomes.md) of every [loop](Looping.md) (islands 28, 56, 84 ...). The other three biomes end with an [elite](Elite_Enemies.md) island.

## The bosses

| | [King Skull](King_Skull.md) | [Giant Ant](Giant_Ant.md) |
|---|---|---|
| Base health | 2,160 | 1,566 + 3 armor plates (each 15% of max health) |
| Biomes | all four | all four |
| Spawn weight | 0.175 | 0.175 |
| Movement | flies straight at you, 5 m up | moves to close or ranged firing spots |
| Attacks | 8 (fans of bouncing fire bombs, bullet hell, homing circles, fire strikes, energy-ring strikes, rocks) | 5 (arc volleys, homing triangle, bouncing X, skull bombs, ring of poison strikes) |
| Element | – | [Poison](Status_Effects.md#poison) (50 stacks on its hits) |
| Phase 2 summons | 1 lesser skull | 3 lesser ants |
| Phase 3 summons | 2 lesser skulls | 3 lesser ants |
| Summon pool | Skull, Ice/Fire/Lightning/Poison Skull | Ant, Ice/Fire/Lightning/Poison Ant |

Both are immune to [Ice](Status_Effects.md#ice) freezing, turn slowly (90° per second) and can never get the Resurrecting [buff](Enemy_Buffs.md). Full attack lists are on their pages and in [Enemy Attacks](Enemy_Attacks.md).

## Which boss you get

On a boss island the game takes all Boss-category enemies in the biome list that can spawn and picks one by spawn weight. Both have the same weight, so it is 50/50.

Extra bosses on the same island (they are picked the same way, so they can be the same or the other boss):

```
extra = min(loops, 2) + 1 (Unfair Bosses) + (whole part of the enemy spawn multiplier − 1) + 2 × XL level
```

- loops: 1 extra boss on the first [loop](Looping.md), 2 from the second loop on.
- Unfair Bosses ([difficulty modifier](Difficulty_Modifiers.md)): +1.
- Enemy spawn multiplier = 1 + 0.2 per level of [Juggernaut](Juggernaut.md), [Up The Ante](Up_The_Ante.md) and [Rising Star](Rising_Star.md) (all players). It adds a boss at 5 levels total, two at 10, and so on.

## Phases

Bosses have three phases. The check runs every time the boss takes damage, **only on boss islands**:

- Health below **66%** of max while in phase one → phase two.
- Health below **33%** while in phase two → phase three.

On each phase change the boss:

1. loses all its [status effect](Status_Effects.md) stacks,
2. cannot be hurt for **1 second**,
3. calls lesser enemies picked at random from its summon pool (numbers in the table above). They are lesser: they drop nothing and you do not need to kill them to finish the island.

A boss that appears on a normal island (Wandering Elites, [Holdout](Holdout.md)) has no phases and only **half** health.

## Scaling

Bosses use the normal [enemy scaling](Enemy_Scaling.md). On boss islands the extra-player health part is bigger: ×(1 + (0.75 + 0.33 × loops) × (players − 1)) instead of ×(1 + 0.5 × (players − 1)). With [Snailed](Difficulty_Modifiers.md), a boss releases an [Immortal Snail](Immortal_Snail.md) when it dies.

While [looping](Looping.md), a boss spawns taking only **half** damage and half status-effect stacks. This recovers to full over about 20 s (see [Enemy Attacks](Enemy_Attacks.md#enemies-that-take-reduced-damage)).

[Crystal](Crystals.md) drop: 1,405 on island 28 (before bonuses), about 250 times an Easy enemy. Checked in a real run: one King Skull with 77,539 health on island 28 gave exactly 1,405.

## See also
- [Elite Enemies](Elite_Enemies.md)
- [Enemy Spawning](Enemy_Spawning.md)
- [Enemy Scaling](Enemy_Scaling.md)
- [Islands](Islands.md)

<details><summary>Sources</summary>

- Phase check `0x140c7bf60`, phase change `0x140c7bc20` (clears all stacks `0x140c9b250`, invulnerable `0x140c9b5a0`; time at boss+0x9CC = 1.0 s, set in the constructor `0x140c7b690`; it is not an editable property, so no asset can change it); phase enum `ECrabBossPhase`.
- Boss choice and extra copies `0x140ce5700` (`0x140ce5912`: min(loops, 2) + Unfair Bosses + floor(spawn multiplier) - 1 + 2 x XL level).
- Half health on normal islands `0x140c832d8`. Half damage while looping: set `0x140c80703`, applied `0x140c85488`, recovery `0x140c892d3`.
- Crystals: size 250 at `0x140c81660`.

</details>
