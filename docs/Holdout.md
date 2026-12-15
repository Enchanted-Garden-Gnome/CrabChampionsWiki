# Holdout

Holdout is a survival minigame: survive as many waves as you can without getting hit. It is not part of a normal [run](Runs.md); you enter it through the Holdout [portal](Portals.md) ("Survive as many waves as possible without getting hit!").

## Rules

| | |
|---|---|
| Players | single player only (the portal does not work with more than 1 player in the game) |
| Time limit | none |
| End | your max health is set to **1**, so the first hit that costs you health ends the game |
| Score | the number of the wave you reached ("Waves Survived") |
| High score | kept in your [save file](Stats.md#save-file) |
| [Difficulty modifiers](Difficulty_Modifiers.md) | have no effect here |

The death protection that normally saves you at 1 [health](Health.md) is switched off here.

## Start of the minigame

Your inventory, [crystals](Crystals.md) and run stats are wiped, as at the start of a new run. Then your max health is set to 1.

## Waves

- The enemy types repeat every 3 waves: Easy, then Medium, then Hard. The wave sizes are on [Enemy Spawning](Enemy_Spawning.md).
- A new wave starts once the current one has finished spawning and fewer than 5x its size are alive, so waves overlap.
- From wave 15, every **8th** wave (16, 24, 32, ...) adds an [elite enemy](Elite_Enemies.md).
- From wave 30, every **10th** wave (30, 40, 50, ...) adds a [boss](Bosses.md). If both fit (wave 40, 80, ...), you get the boss only.
- Enemy health is x `0.2 + 0.01 x wave`. It stops growing at wave 50, at x0.7.
- Up to 100 enemies can be alive at once (75 on normal islands).

## Challenge

Score at least **50** to earn the Toxic skin (see [Cosmetics](Cosmetics.md#general-challenges)).

## See also
- [Arcade](Arcade.md)
- [Lobby](Lobby.md)
- [Islands](Islands.md)
- [Enemy Spawning](Enemy_Spawning.md)
- [Health](Health.md)

<details><summary>Sources</summary>

- Island type 16, map `Island/Minigame/Holdout`. Single player only: `0x140c8fe20`. Difficulty modifiers off: `0x140cd0550`.
- Max health 1 for every player character at island start: `0x140cca00e`-`0x140cca01e` -> `0x140c78770`. Full player reset: `0x140cca1e1`. No death protection on island type 16: `0x140c78142`.
- Score = wave number: `0x140cdf426`. High score field: `HoldoutHighScore`.
- Boss / elite waves: `0x140cdf42b`-`0x140cdf485`. Health `0.2 + 0.01 x min(wave, 50)`, set again each wave: `0x140cdf43b`, `0x140cdf48a`.
- Not tested in game: whether an [armor](Armor.md) plate can take a hit for you.
</details>
