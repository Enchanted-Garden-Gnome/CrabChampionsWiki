# Difficulty Modifiers

Difficulty modifiers are optional rules you switch on in the [Lobby](Lobby.md) (Difficulty totem) before a run. They make the whole run harder. **Red** modifiers each raise your [difficulty level](Difficulty.md#difficulty-level-and-rank) by 1; **flex** modifiers are extra challenges that do not change the level.

## Overview

| # | Modifier | Group | Adds to difficulty level | Unlock | What it does |
|---|---|---|---|---|---|
| 0 | [Nightmare](#nightmare) | Red | +1 | Always available | Much more enemy health and damage (about 2x on island 1), movement speed doubled |
| 1 | [Ultra Chaos](#ultra-chaos) | Red | +1 | Always available | 50% more enemies; enemies spawn and attack twice as fast |
| 2 | [Ambushing Elites](#ambushing-elites) | Red | +1 | Always available | An elite enemy appears on the 3rd island of each biome |
| 3 | [Buffed Enemies](#buffed-enemies) | Red | +1 | Always available | Enemies have a 25% chance to get a random powerful [buff](Enemy_Buffs.md) |
| 4 | [Locked Slots](#locked-slots) | Red | +1 | Always available | Most inventory slots start locked; buy them with crystals |
| 5 | [Unfair Bosses](#unfair-bosses) | Red | +1 | Always available | Elite and boss islands get one more enemy to fight |
| 6 | [No Safety Net](#no-safety-net) | Red | +1 | Always available | No more death prevention at 1 health |
| 7 | [Slow Recovery](#slow-recovery) | Red | +1 | Always available | Healing comes in over time instead of at once |
| 9 | [Impossible Mode I](#impossible-mode-i) | Flex | 0 | Account rank Ruby+ | Enemy health scaling +40%; loop scaling doubled |
| 10 | [Impossible Mode II](#impossible-mode-ii) | Flex | 0 | Account rank Ruby+ | Twice the enemy density; harder enemies more likely |
| 11 | [Impossible Mode III](#impossible-mode-iii) | Flex | 0 | Account rank Ruby+ | Elites and bosses can be buffed; their islands get 3 random challenge modifiers |
| 12 | [Wandering Elites](#wandering-elites) | Flex | 0 | Account rank Ruby+ | Elites and bosses can spawn on normal islands |
| 13 | [Eternal Punishment](#eternal-punishment) | Flex | 0 | Account rank Ruby+ | Taking damage without armor lowers your max health |
| 14 | [Countdown](#countdown) | Flex | 0 | Account rank Ruby+ | A countdown timer: the run ends when it hits 0 |
| 15 | [Manual Collection](#manual-collection) | Flex | 0 | Account rank Ruby+ | Crystals must be picked up by walking to them before they expire |
| 16 | [Snailed](#snailed) | Flex | 0 | Account rank Ruby+ | An immortal snail follows you on every island |

Notes:

- Numbers 8 (`LastRedModifier`) and 17 (`LastFlexModifier`) are only markers in the code, not real modifiers.
- Red modifiers have no unlock condition. Flex modifiers are locked with the text "Requires Ruby or higher account rank (the average of all your weapon medals)". See [Account rank](Ranks.md#account-rank).
- No modifier does anything in the [Arcade](Arcade.md) and [Holdout](Holdout.md) minigames: the game treats them as off there.
- With all 8 red modifiers on you play on **Prismatic**, the highest rank. Several [cosmetic challenges](Cosmetics.md#challenges) need 3, 6 or all 8 red modifiers, or all red plus 3 flex modifiers.

## Red modifiers

### Nightmare

In game: "Enemy health, damage and movement speed doubled". Only movement speed is always exactly doubled. Health and damage are doubled on island 1 and then follow their own steeper growth.

| | Normal | Nightmare |
|---|---|---|
| Health: flat part | 1.3 | 2.6 |
| Health: growth exponent | 1.33 + 0.1 per loop | 1.5 + 0.225 per loop |
| Health: bonus per 7 islands | +50% | +65% |
| Damage: flat part | 0.75 | 1.75 |
| Damage: growth exponent | 1.1 | 1.25 + 0.1 per loop |
| Movement speed base | 0.5 | 1.0 (doubled) |

Compared with the same island without Nightmare:

| Island | 1 | 14 | 28 | 29 | 57 |
|---|---|---|---|---|---|
| Health | 2.0x | 1.6x | 1.7x | 1.9x | 3.7x |
| Damage | 2.0x | 1.6x | 1.7x | 2.3x | 4.7x |

The full formulas are on [Enemy Scaling](Enemy_Scaling.md), with a health table on [Difficulty](Difficulty.md#enemy-health-with-nightmare-and-impossible-mode-i).

### Ultra Chaos

In game: "Enemy spawn and attack speed doubled", and 50% more enemies.

- The enemy budget factor of each wave goes from 1.333 to 2.0, which is **+50% enemies**.
- The delay between two enemy spawns is halved.
- Enemy action speed (how fast enemies get ready for the next attack) goes from 0.75 to 2.0.
- Enemy movement speed base gets +0.25.
- [Shop](Shop.md) prices are doubled, and everything that depends on them: rerolls, [totem](Totems.md) costs, [salvage](Salvaging.md) and Crystal Bundles. Crystals from kills are **not** doubled. (Checked in a real run: a Common item cost 690 instead of 345 at the first shop.)

### Ambushing Elites

An extra **[elite enemy](Elite_Enemies.md)** spawns on the **3rd island of every biome**, at the start of the island (first wave).

### Buffed Enemies

Each normal enemy has a **25% chance** to spawn with a random powerful [enemy buff](Enemy_Buffs.md). Elites and bosses are not affected unless [Impossible Mode III](#impossible-mode-iii) is also on. The island [challenge modifier](Challenge_Modifiers.md) "Buffed Enemies" is a different thing and raises the chance to 100%.

### Locked Slots

You start with only **8 slots** of each kind: 8 weapon mod, 8 ability mod, 8 melee mod and 8 perk slots (normally 24, 12, 12 and 24). The other slots are locked and must be bought with [crystals](Crystals.md) in the [inventory](Inventory.md), in order ("UNLOCK PREVIOUS LOCKED SLOTS FIRST!").

### Unfair Bosses

[Elite](Elite_Enemies.md) and [boss](Bosses.md) islands spawn **one more** elite or boss than normal.

### No Safety Net

Normally the game saves you once per life from a killing blow by leaving you at 1 health (see [Health](Health.md)). With this modifier that protection is gone. The other safety net, one-shot protection, still works. (Death protection is also off with the One Hit [challenge modifier](Challenge_Modifiers.md) and in [Holdout](Holdout.md).)

### Slow Recovery

All healing goes into a pool and is given to you **over time** instead of instantly: 0.5% of your max health every 0.1 s (5% per second). The pool cannot hold more than your max health. When the island is cleared you get the rest at once. Healing on [Shop](Shop.md) islands is still instant.

## Flex modifiers

All flex modifiers need [account rank](Ranks.md#account-rank) Ruby or higher and add 0 to the difficulty level.

### Impossible Mode I

**Enemy health grows 40% faster**, and **difficulty scaling from [looping](Looping.md) is doubled**.

- The growth exponent of the enemy health formula is multiplied by 1.4.
- The extra enemy health per additional player is multiplied by 1.4 (on every island).
- After island 28 (when looping): the health bonus per 7 islands is multiplied by 1.4, the movement speed bonus goes from +25% to +50% per loop, action speed gets +0.25, and enemy damage grows faster (exponent +0.1, flat part +0.25).
- See the table on [Difficulty](Difficulty.md#enemy-health-with-nightmare-and-impossible-mode-i): on island 28 enemies have about twice the health they would have without it.

### Impossible Mode II

**Enemy density doubled** and **harder enemies are more likely**. The number of enemies spawned at once is doubled, and the spawn weights of the enemy types are shifted toward harder [enemy categories](Enemy_Spawning.md).

### Impossible Mode III

- Elites and bosses can also get the 25% random buff from [Buffed Enemies](#buffed-enemies) (only if Buffed Enemies is also on).
- Every elite and boss island gets **3 random [challenge modifiers](Challenge_Modifiers.md)**. They are never One Hit, Twinned Enemies or Explosive Enemies, and they give no extra chest.

### Wandering Elites

From the second wave of an island onward, the spawner is allowed to pick [elite](Elite_Enemies.md) and [boss](Bosses.md) enemies on normal islands, if the wave's budget can pay for them.

### Eternal Punishment

Each time you take damage **while you have no [armor](Armor.md)**, your base max health drops by **0.5%** of its current value. The loss is permanent for the run.

### Countdown

A timer counts down during the run. If it reaches 0 the run is over (the death cause is shown as "TIME ITSELF").

| Event | Timer change |
|---|---|
| Start of island 1 | Set to 75 seconds |
| Start of the first island of each later biome | Cut to 25% of what is left, then +60 seconds |
| Start of a Horde island | If the timer is at or below the Horde time limit, it is raised to that limit + 1 second, so you can finish the Horde |
| Clearing an island | +45 seconds, +9 seconds per extra player |
| Clearing a [Gauntlet](Gauntlet.md) wave (waves 1-4) | +30 seconds, +6 seconds per extra player |

The timer only runs while an island is being fought. It does not run on [Shop](Shop.md) islands or on Crab Island.

### Manual Collection

[Crystals](Crystals.md) are not collected automatically while the island fight is going on: you must walk close to them before they expire. Shop islands are not affected.

### Snailed

An [Immortal Snail](Immortal_Snail.md) follows you on every island and is deadly up close.

- 1 snail per island, 2 once you are past island 28 (looping).
- The "Immortal Snails" challenge modifier adds 2 more, and "Twinned Enemies" doubles the number.
- Every elite or boss you eliminate also spawns an immortal snail.

## See also

- [Difficulty](Difficulty.md)
- [Ranks](Ranks.md)
- [Challenge Modifiers](Challenge_Modifiers.md)
- [Enemy Scaling](Enemy_Scaling.md)
- [Cosmetics](Cosmetics.md)

<details><summary>Sources</summary>

- Modifiers are `ECrabDifficultyModifier`; red = values below 8, flex = 9-16 (8 and 17 are markers). `HasDifficultyModifier` `0x140cd0550`. Menu and texts: `0x140d26fa0`, `0x140d27510`.
- Nightmare and Impossible Mode I: health `0x140cd0130` (per-player factor x1.4 without an island check: `0x140cd0438`); movement, action speed and damage `0x140cdc7e0`. The per-island stats are `FCrabEnemyStats` at `LM+0x500`: health, movement speed, action speed, damage.
- Ultra Chaos: budget factor `0x140cdeee8`, stats `0x140cdc8e0`, spawn delay `0x140cdebc3`, wait before an enemy's first attack 1 s instead of 2 s `0x140c7ce37`, shop prices `0x140cd14af`.
- Ambushing Elites `0x140cddb04`. Buffed Enemies `0x140c830a5`. Locked Slots `0x140d0a6c0`. Unfair Bosses `0x140ce5930`. No Safety Net `0x140c78123`. Slow Recovery `0x140cf2cbf`.
- Impossible Mode II: `0x140cdf5d8`, `0x140cd949e`, `0x140cda904`. Impossible Mode III: `0x140ce0f58`, buffs `0x140c830bc`. Wandering Elites `0x140cdf5f8`. Eternal Punishment `0x140cf9a87`.
- Countdown: island start `0x140cd2306` (75 s; later biomes `round(0.25 x timer) + 60`), Horde minimum `0x140cd256e`, island clear `0x140cd2830`, Gauntlet wave `0x140cd8dd8` -> `0x140ccf440` (`30 + round(0.2 x 30 x (players - 1))`), 1 s tick `0x140ccf650`, run over `0x140cc7180`.
- Manual Collection `0x140d1f267`. Snailed `0x140cdd787`, snail on elite/boss death `0x140c8207b`.
</details>
