# Looping

Looping means taking the **Loop** portal after the boss on island 28 instead of going to Crab Island: you start the 4 [biomes](Biomes.md) again with much stronger enemies, and the island number keeps counting (29, 30, ...).

The run already counts as a **win** as soon as you pass island 28, even if you die later.

## How loops are counted

- Loop number = `floor((island - 1) / 28)`: islands 1-28 are loop 0, 29-56 loop 1, 57-84 loop 2, and so on.
- Every loop has the same layout as the first: 4 biomes of 7 islands, with a [boss](Bosses.md) on islands 28, 56, 84, ... After each boss you again choose Crab Island (end the run as a win) or Loop.
- The biome order starts again at Tropical, Arctic, Desert, Volcanic (shuffled again if all 16 [difficulty modifiers](Difficulty_Modifiers.md) are on).

## "Has looped" (Prismatic medal and the Looper challenge)

Two rewards need more than one Loop portal. The game checks "has looped", which is true only if you **beat the boss on island 56**:

- you reached island 57 or later, or
- you took the Crab Island portal after island 56 (or a later boss).

Taking the Loop portal once at island 28 and dying before island 56 is a win, but not "has looped". This check decides the **Prismatic** [medal](Ranks.md#weapon-medals) and the `ACH_LOOPER` [challenge](Cosmetics.md#challenges).

## What changes

| Change | Details |
|---|---|
| Island number keeps rising | Everything that grows with the island number keeps growing: enemy health and damage, destructible health, explosion damage of hazards, and more. See [Enemy Scaling](Enemy_Scaling.md). |
| Enemy health per loop | The health growth exponent gets +0.1 per loop (+0.225 with Nightmare), and enemy health is multiplied by `1 + 0.5 x loop`. From loop 2 the exponent is also multiplied by 1.25. Full formula on [Enemy Scaling](Enemy_Scaling.md). |
| Enemy damage | Grows with the island number. From loop 2 its growth exponent is also multiplied by 1.1 (with Nightmare the exponent also gets +0.1 per loop). |
| Enemy movement speed | `0.5 x (1 + 0.25 x loop)`: +25% of the base per loop (+50% per loop with Impossible Mode I). |
| More elites and bosses | Elite and Boss islands get +1 extra elite/boss in loop 1 and +2 from loop 2 on (see [Islands](Islands.md#what-spawns-at-the-start)). |
| Tough elites and bosses | While looping, every [elite](Elite_Enemies.md) and boss spawns taking only 50% damage. This goes up by 0.625 percentage points every 0.25 s, so after about 20 s they take full damage (like the Thick Skin [challenge modifier](Challenge_Modifiers.md)). |
| Status effect stack limit | The most [status effect](Status_Effects.md) stacks you can carry is `50 + island number + 100 x loop`. |
| Key chests | Elite islands stop giving a Key chest after the first 4 loops (loops 0-3). See [Keys](Keys.md). |
| Snailed | The Snailed difficulty modifier gives 2 [Immortal Snails](Immortal_Snail.md) per island instead of 1. |
| Impossible Mode I | Some of its extra scaling only applies while looping. See [Difficulty Modifiers](Difficulty_Modifiers.md#impossible-mode-i). |

## What does not change

- Checked in a real run: after the boss on island 28 both portals appeared, and Loop led to island 29, an Arena in Tropical with ×60.6 enemy health and ×0.625 speed.
- No enemy is "loop only": in the current data no enemy is limited to looping.
- Island types, portal odds, blessings and rewards work the same way.
- Autosaves continue at positions 1 and 4 of each biome (islands 29, 32, 36, 39, ...).

## See also
- [Runs](Runs.md)
- [Enemy Scaling](Enemy_Scaling.md)
- [Bosses](Bosses.md)
- [Difficulty Modifiers](Difficulty_Modifiers.md)
- [Ranks](Ranks.md)

<details><summary>Sources</summary>

- Loop number `0x140ccfba0`; "is looping" (`CurrentIsland > 28`) `0x140cd0720`; win `0x140cd0790`.
- "Has looped" `0x140cd0700`: `CurrentIsland > 56`, or island type `CrabIsland` and `CurrentIsland > 28`. The Crab Island portal does not add 1 to the island number (`0x140cc77d0`), so Crab Island after island 28 stays at 28. Used by `GetEarnedRank` `0x140cd1880` and the `ACH_LOOPER` check in `0x140cbc930`.
- Enemy health: `0x140cd0130` (exponent `1.33 + 0.1 L`, x1.25 if `L >= 2` via `0x140cd1640`, `x (1 + 0.5 L)`). Per-island enemy stats `0x140cdc7e0` (`FCrabEnemyStats` at `LM+0x500`: health, movement speed, action speed, damage): movement `LM+0x504 = (1 + L x 0.25) x 0.5` (0.5 per loop with Impossible Mode I when looping); damage `LM+0x50C = (i^(1.1 x f) x 0.225 + 0.75) x 0.75` with `f = 1.1` if `L >= 2` (Nightmare: exponent `1.25 + 0.1 L`, `+1.75`).
- Extra elites/bosses `min(loop, 2)`: `0x140ce5700`. Looping elites/bosses start at 50% `CurrentDamageReduction`: `0x140c80550`.
- Stack limit `island + 50 + 100 x loop`: `0x140cca026`.
- Key chest only while loop < 4: `0x140ce34bf`. Snailed 2 snails when `CurrentIsland > 28`: `0x140cdd787`.
- No enemy has `bOnlySpawnIfLooping = true` in `data/enemies.json`.
</details>
