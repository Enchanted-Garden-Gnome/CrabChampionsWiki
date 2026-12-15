# Parkour

Parkour is a race [island](Islands.md): reach the finish line fast for a better reward chest. The game still contains its code, its portal and one map, but **in the current build it never appears** in a run.

## Why it does not appear

- The [portal](Portals.md) code never creates a Parkour portal.
- Every [biome](Biomes.md)'s list of Parkour maps is empty.
- The one map (`Tropical_Parkour_A`) is in the game files but nothing uses it.

## How it would work

| | |
|---|---|
| Goal | "Get to the finish line as fast as possible for the best rewards!" |
| Time limit | 60 s; at 0 the island is cleared |
| Checkpoints | Trigger zones along the track; the last one is the finish line. The game remembers your last checkpoint and puts you back there if you leave the island. |
| [Destructibles](Destructibles.md) | small and large crystal shards |

**Reward:** your reward chest starts as an Epic chest and gets worse until you finish.

| Time left | Reward if you finish now |
|---|---|
| 60 s to 24 s | Epic chest |
| 24 s to 1 s | Random chest |
| 1 s or less | Secret chest (the worst) |

The reward list also has a Legendary chest, but no code ever gives it: the reward starts at Epic and only goes down. "No damage taken" bonuses do not count on Parkour islands.

## See also
- [Islands](Islands.md)
- [Portals](Portals.md)
- [Chests](Chests.md)

<details><summary>Sources</summary>

- Island type 8. Not generated in `0x140ce01e0`; `ParkourIslands` is empty in all four `DA_Biome_*` assets.
- 60 s: `0x140cd253c`. Starting reward rarity (`IslandRewardRarity` = Epic): `0x140cca1b0`. Countdown tick: `0x140ccf6d0`. The only two places that set the reward: `0x140d0b740`, called from these two. Reward chest: `0x140ce1cb0`.
- Checkpoints are `BP_Checkpoint`; the last one is stored in `ParkourCheckpoint`. Teleport to it: `0x140cff780`.
</details>
