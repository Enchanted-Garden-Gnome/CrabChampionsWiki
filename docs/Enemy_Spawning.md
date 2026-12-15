# Enemy Spawning

Each island gets a budget of spawn points, and the game buys random enemies from the biome's list until the budget is spent; this page explains how many, which and when.

Everything here was read from the game's code (addresses in the Sources block at the end).

## Short version

- Each island gets a **spawn budget** in points. Every enemy has a **spawn cost** (a [Crab](Crab_Enemy.md) costs 30, a Hard enemy 850, an elite 1,750).
- The game picks a few **enemy types** for the wave from the [biome](Biomes.md)'s enemy list, then keeps buying random enemies of those types until the budget runs out.
- On a normal (Arena) island this happens **twice** (wave 1 and wave 2) right at the start; all the enemies go into one queue.
- Enemies then appear **one at a time** at enemy spawn points, a fraction of a second apart.
- The budget depends on the island's **position inside the biome** (1st to 7th island), so the first island of a new biome is easy again, but the enemies are much tougher (see [Enemy Scaling](Enemy_Scaling.md)).

## Spawn settings of an enemy

Every enemy has these values (shown on each enemy page):

| Setting | Meaning |
|---|---|
| SpawnCost | Points it costs from the wave budget. |
| SpawnWeight | How likely it is to be picked, compared with the other enemies (bigger = more often). |
| SpawnLimit | Most copies of it in one island's queue (0 = no limit). |
| IslandToStartSpawningAt | First island **of each biome** (1–7) where it may appear. Ignored on [elite](Elite_Enemies.md) islands and in [Arcade](Arcade.md)/[Holdout](Holdout.md). |
| bOnlySpawnIfLooping | Only after [looping](Looping.md) (island 29+). No enemy uses this right now. |
| BannedIslandTypes | Island types where it never spawns (Limpet, Elite Landmine Limpet, Fire Slug and Starfish are banned from Arcade). |
| Explosive enemy | Marks slugs and the Pufferfish for the Explosive Enemies challenge. |
| EnemyCategory | Easy, Medium, Hard, Elite or Boss. Waves only allow some categories. |

Islands are counted inside the biome: island in biome = current island modulo 7 (7, 14, 21… count as 7). A run has 4 biomes of 7 islands (28 islands); island 29 starts the first loop.

## Step 1: wave plan

When a wave is made, the game sets a budget factor, the allowed categories and how many different enemy types to use. `k` = island number inside the biome (1–7), `U(a,b)` = a random number between a and b.

| Island type | Wave | Categories | Enemy types | Budget factor |
|---|---|---|---|---|
| [Arena](Islands.md) | wave 1, or any wave on island 1 of a biome | Easy (80%) or Medium (20%, only from island 3) | 2–3 (Easy) or 2–4 (Medium) | k × U(30, 60) × 1.333 |
| Arena | wave 2 (islands 2–7) | Medium on island 2, Hard from island 3 | 2–4 (Medium) or 2–3 (Hard) | k × U(40, 70) × 1.333 |
| [Horde](Islands.md) | every wave | Easy (10% chance to also allow Medium) | 1–3 | 1.333 × 15 = 20 |
| [Gauntlet](Gauntlet.md) | every wave | Medium to Hard | 3–6 | 1.333 × 65 × (1 + 0.25 × wave) × (1 + 0.33 × wave) |
| [Arcade](Arcade.md) | every wave | Easy | 1–9 | (wave + 25) × 1.333 |
| [Holdout](Holdout.md) | wave 1, 4, 7… | Easy | 1–9 | (min(wave, 50) × 0.1 + 25) × 1.333 |
| Holdout | wave 2, 5, 8… | Medium | 1–9 | (min(wave, 50) × 0.1 + 200, or +300 from wave 15) × 1.333 |
| Holdout | wave 3, 6, 9… | Hard | 1–9 | (min(wave, 50) × 0.1 + 300, or +400 from wave 15) × 1.333 |

Extra rules for Arena wave 1 (and island-1 waves): when [looping](Looping.md) there is a 25% chance (else, with an XL level, 50%) that Hard enemies are also allowed.

Changes that apply to every wave:

- **Ultra Chaos** ([difficulty modifier](Difficulty_Modifiers.md)): the 1.333 becomes 2.0 (+50% enemies).
- **Looping, an XL level, or Impossible Mode II**: twice as many enemy types. Impossible Mode II also allows Hard enemies in every Arena wave.
- **Wandering Elites**: from wave 2 on (not Arcade), elites and bosses are allowed in the wave (if the budget can pay for them).

## Step 2: final budget

The budget factor is turned into points:

```
B = factor
  × 1.75                      if looping, else ×0.66 (islands 1-6), ×0.8 (7-13), ×0.9 (14-28)
  × (1 + 0.2 × levels of Juggernaut, Up The Ante, Rising Star, all players)
  × 2 × XL level              (if XL level > 0)
  × 2                         (Impossible Mode II)
  × 1.5                       (any challenge modifier active, not on elite/boss islands)
  × 1.5                       (Explosive Enemies challenge, not on elite/boss islands)
  × (1 + 0.4 × (players − 1))
  × 0.7
points = 10 × round(B)
```

The three perks are [Juggernaut](Juggernaut.md), [Up The Ante](Up_The_Ante.md) and [Rising Star](Rising_Star.md) ("more enemies spawn"); each level adds 0.2.

Solo Arena islands with no modifiers (both waves together):

![Arena island spawn points (solo, both waves)](img/enemies_arena_budget.svg)

| Island in biome | Biome 1 (islands 1–6) | Biome 2 | Biomes 3–4 | First loop |
|---|---|---|---|---|
| 1 | 360–740 | 440–900 | 500–1,000 | 980–1,960 |
| 2 | 860–1,600 | 1,050–1,950 | 1,170–2,190 | 2,290–4,250 |
| 3 | 1,290–2,400 | 1,570–2,910 | 1,770–3,270 | 3,430–6,370 |
| 4 | 1,730–3,200 | 2,090–3,880 | 2,350–4,370 | 4,570–8,490 |
| 5 | 2,150–4,010 | 2,610–4,850 | 2,940–5,460 | 5,720–10,620 |
| 6 | 2,590–4,810 | 3,130–5,830 | 3,530–6,550 | 6,860–12,740 |

Checked in a real run: on all 27 Arena islands we logged (two runs, one with Ultra Chaos) the cost of the enemies fitted these budgets. Up to one enemy's cost can be left over, because the game stops when nothing it picked is affordable.

Example: island 1 has two waves of 180–370 points, so about 6–12 [Crabs](Crab_Enemy.md)/[Slugs](Slug.md) per wave.

## Step 3: choosing enemy types

From the biome's enemy list ([Tropical](Tropical.md), [Arctic](Arctic.md), [Desert](Desert.md), [Volcanic](Volcanic.md)) the game keeps enemies that:

1. are inside the allowed categories,
2. cost no more than the whole budget,
3. pass the island checks (IslandToStartSpawningAt, looping, banned island types).

Then it picks the planned number of **different** types by weighted random choice. Fire Slug and Fire Crab appear twice in three biome lists, but the second entry is ignored, so it does not raise their chance.

## Step 4: buying enemies

Until nothing affordable is left: each pick is a weighted random choice among the chosen types that still fit the remaining points and have not hit their SpawnLimit. The weight is the enemy's SpawnWeight, changed by:

| Condition | Easy | Medium | Hard | Elite / Boss |
|---|---|---|---|---|
| Impossible Mode II | ×0.9 | ×0.8 | ×1 | ×1.1 |
| Spawn multiplier above 2 (the three perks) or XL level | ×0.75 | ×0.5 | ×1.25 | ×1.25 |
| Explosive Enemies challenge | ×100 for explosive enemies | | | |

The cost is subtracted each time.

## Step 5: spawning

- Enemies leave the queue one at a time, at a random enemy spawn point plus up to ±5 m sideways, placed on the navigation mesh 2.5 m up.
- At most **75** counted enemies can be alive at once (100 in Arcade and Holdout); the queue waits while the cap is reached.
- Delay before the next enemy: 0.2 s after an Easy enemy, 0.5 s after a Medium, 2 s after Hard or stronger. In Horde or when looping it is 0.175 s; in Arcade 0.01 s. Ultra Chaos halves it, an XL level multiplies it by 0.33.
- If the last enemy alive dies while the queue is not empty, the next one spawns at once.
- **Twinned Enemies** ([challenge](Challenge_Modifiers.md)): every enemy spawns with a twin 5 m away.

## When the island ends or the next wave starts

| Island type | Rule |
|---|---|
| Arena | Both waves are queued at the start. The island is cleared when no counted enemy is alive and the queue is empty. |
| Horde | As soon as the queue is empty a new wave is made. Every wave makes enemies tougher: health ×1.025, speed ×1.005, damage ×1.001 (compounding). Waves are tiny (3–4 enemies), so this adds up fast: five solo Horde islands in a real run had 77–81 waves and 277–304 enemies in 35 s (about 9 per second, killing them quickly). The last enemies had about **7 times** the health of the first. |
| Gauntlet | Up to 5 waves, each made when the gauntlet is started or the previous wave is dead. |
| Arcade | New wave when the queue is empty and (alive < 4 × last wave size, or fewer than 10 alive; 33 after wave 15). Extra Medium enemy every 3rd wave (two after wave 25), Hard enemy + combat rocks every 5th wave. |
| Holdout | New wave when the queue is empty and alive < 5 × last wave size. Elite every 8th wave from wave 15, boss every 10th wave from wave 30. |
| Elite island | One [elite](Elite_Enemies.md) of the biome is spawned, plus extra copies (see below). |
| Boss island | One [boss](Bosses.md), plus extra copies (see below). |

Extra elites/bosses on elite and boss islands = min(loops, 2) + 1 for [Unfair Bosses](Difficulty_Modifiers.md) + (whole part of the spawn multiplier − 1) + 2 × XL level.

## Special spawns at the start of an island

- **Ambushing Elites**: one elite on island 3 of each biome.
- **Death Wish** [blessing](Blessings.md): one elite at the start of the island.
- **Snailed**: 1 [Immortal Snail](Immortal_Snail.md) (2 when looping); the Immortal Snails challenge adds 2; Twinned Enemies doubles the count.
- **Starfish Party** challenge: 10 [Starfish](Starfish.md) around a spawn point.

## Lesser enemies and enemies from enemies

- **Summons**: some elites have a summon attack (e.g. [Elite Fire Crab](Elite_Fire_Crab.md) calls [Fire Crabs](Fire_Crab.md)). Summoned enemies are **lesser**: they drop nothing and are not needed to clear the island. They appear 6–12 m from the enemy that calls them, only on spots it can see and that are at least 20 m away from every player. Each summon attack has a cap on how many of its summons may be alive.
- **On death**: enemies with an "On death" list (pumpkins, elemental slugs, Immortal Snail) have a **25%** chance (ChanceToSpawnOnEliminatedEnemies, same for every enemy) to release them. These spawn with **half health**, are counted for clearing the island and cannot [Resurrect](Enemy_Buffs.md).
- [Mini Pumpkins](Mini_Pumpkin.md) are always lesser (set in their data).
- Boss phase summons are lesser too (see [Bosses](Bosses.md)).
- Lesser enemies never release on-death enemies.

## See also
- [Enemy Scaling](Enemy_Scaling.md)
- [Elite Enemies](Elite_Enemies.md)
- [Bosses](Bosses.md)
- [Enemy Buffs](Enemy_Buffs.md)
- [Islands](Islands.md)
- [Biomes](Biomes.md)
- [Enemies](Enemies.md)
- [Difficulty Modifiers](Difficulty_Modifiers.md)

<details><summary>Sources</summary>

- Enemy spawn settings (`FCrabEnemySpawnSettings`: SpawnCost, SpawnWeight, SpawnLimit, IslandToStartSpawningAt, bOnlySpawnIfLooping, BannedIslandTypes, bIsExplosiveEnemy, EnemyCategory): `ACrabEnemyC::GetEnemySpawnSettings` `0x140c82780`.
- Island start `0x140cdbcf0` (alive cap 75 / 100 at LM+0x534). Island-start specials `0x140cdd700`.
- Wave plan `LM::GenerateWave` `0x140cdedc0` (wave counter LM+0x510, type count LM+0x514, categories LM+0x518/0x519, budget factor LM+0x51C, start 1.333; Ultra Chaos 2.0 at `0x140cdeee8`; Impossible Mode II `0x140cdf5d8`; Wandering Elites `0x140cdf5f8`).
- Final budget `LM::FinalizeBudget` `0x140cd9360`: island factor (looping ×1.75 / CurrentIsland < 7 ×0.66 / < 14 ×0.8 / else ×0.9), spawn multiplier `0x140cd11a0` (1 + Juggernaut, Up The Ante, Rising Star debuffs of all players, 20% per level each), XL ×2·XL, Impossible Mode II ×2, challenge modifiers ×1.5 and Explosive Enemies ×1.5 (not Elite/Boss islands), players `0x140cd1390`, ×0.7, then `10 × round(B)` into LM+0x520.
- Enemy types `0x140cd9700`; eligibility `0x140cd9d40`; weighted pick with SpawnLimit and weight changes `0x140cda4f0`.
- Spawning `LM::SpawnNextEnemy` `0x140cde830`, `LM::SpawnEnemy` `0x140cde290`; next wave / island clear `0x140cd8ae0`.
- Elite/boss of a category plus extra copies `0x140ce5700` (extra count at `0x140ce5912`).
- On-death and lesser spawns: `0x140c81330`, `0x140c843e0`.

</details>
