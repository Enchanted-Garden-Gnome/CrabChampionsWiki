# Arcade

Arcade is a score minigame: kill as many enemies as you can in 90 seconds. It is not part of a normal [run](Runs.md); you enter it through the Arcade [portal](Portals.md) ("Eliminate as many enemies as possible before the time runs out!").

## Rules

| | |
|---|---|
| Players | single player only (the portal does not work with more than 1 player in the game) |
| Time limit | 90 s; at 0 the game-over screen appears |
| Score | +1 for every enemy you eliminate |
| High score | kept in your [save file](Stats.md#save-file) |
| [Difficulty modifiers](Difficulty_Modifiers.md) | have no effect here |

## Start of the minigame

- Your inventory, [crystals](Crystals.md) and run stats are wiped, as at the start of a new run.
- You get one item for free: [Piercing Shot](Piercing_Shot.md) at **level 255**, so your shots go through practically every enemy.

## Waves

- Waves are made of Easy enemies and get bigger every wave. Up to 100 enemies can be alive at once (75 on normal islands). The wave sizes are on [Enemy Spawning](Enemy_Spawning.md).
- The next wave starts early: once the current wave has finished spawning and few enough are left. Fewer than 10 left is always enough (fewer than 33 after wave 15).
- Enemies have only 0.33x health. They move faster each wave: speed x `1 + 0.005 x wave`.
- Every 3rd wave adds one Medium enemy (two after wave 25).
- Every 5th wave (if it is not also a 3rd wave) adds one Hard enemy and a [combat hazard](Destructibles.md).
- These enemies never appear in Arcade waves: [Elite Landmine Limpet](Elite_Landmine_Limpet.md), [Fire Slug](Fire_Slug.md), [Limpet](Limpet.md) and [Starfish](Starfish.md).

## Challenge

Score at least **300** to earn the Hot Rod skin (see [Cosmetics](Cosmetics.md#general-challenges)).

## See also
- [Holdout](Holdout.md)
- [Lobby](Lobby.md)
- [Islands](Islands.md)
- [Enemy Spawning](Enemy_Spawning.md)
- [Enemy Scaling](Enemy_Scaling.md)

<details><summary>Sources</summary>

- Island type 15, map `Island/Minigame/Arcade`. 90 s: `0x140cd252e`. Timer end = game over: `0x140ccf6d0`.
- Single player only: `0x140c8fe20`. Difficulty modifiers off: `0x140cd0550`.
- Start: full player reset `0x140cca1e1`; weapon mod type 35 (Piercing Shot) with level byte `0xFF` added at `0x140cca23c`-`0x140cca258`.
- Score +1 per elimination: `0x140c81e43`. High score field: `ArcadeHighScore`.
- Waves: `0x140cdf28f`-`0x140cdf406` (3rd / 5th wave extras, health 0.33, speed `1 + 0.005 x wave`, Easy only). Next-wave rule: `0x140cd8c09`.
</details>
