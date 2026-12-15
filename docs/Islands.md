# Islands

A [run](Runs.md) is a chain of islands. Each island has a type that sets its goal, how it ends and what reward you get. You move from island to island through [portals](Portals.md).

## Island types

| Type | What you do | How it ends | Time limit | Reward |
|---|---|---|---|---|
| Arena | "Defeat all enemies!" Waves of enemies. | all waves killed | none | the chest of the portal's loot pool |
| Horde | "Survive a horde of enemies!" Enemies keep coming in waves and get stronger each wave: by the end they have about 7× the health they started with ([details](Enemy_Spawning.md#when-the-island-ends-or-the-next-wave-starts)). | the timer runs out | **35 s** (70 s per XL level with an [XL Totem](Totems.md)) | the chest of the loot pool |
| Demolition | "Destroy all enemy nests!" | all nests destroyed | none | the chest of the loot pool |
| [Gauntlet](Gauntlet.md) | up to 5 waves that you start yourself | End Island pillar, or after wave 5 | none | only the Gauntlet rewards |
| [Shop](Shop.md) | "Buy stuff at the shop!" No fight. | portals open right away | none | none |
| Elite | "Defeat the elite enemy!" | all elites killed | none | **Epic chest** |
| Boss | "Defeat the boss!" | boss killed | none | **Legendary chest** |
| Crab Island | the victory island ("Celebrate victory!", "Collect your victory crown!") | you collect the crown | none | the run counts as a win |
| [Arcade](Arcade.md) | minigame: kill as many enemies as you can | the timer ends = game over | 90 s | score only |
| [Holdout](Holdout.md) | minigame: survive as many waves as you can | you are hit (your max health is set to 1) | none | score only |
| [Parkour](Parkour.md) | race to the finish line; **unused** in this build | finish line or timer | 60 s | chest by finish time |

The [Lobby](Lobby.md) is also an island type. New Run, Continue Run, Biome and Loop are portal-only types: they lead to an Arena island (or your saved island).

When a Horde or Parkour timer reaches 0 the island counts as cleared. When the Arcade timer reaches 0 the minigame ends.

## What spawns at the start

| Island | At the start |
|---|---|
| Arena, Horde | the first wave of enemies |
| Demolition | enemy nests (no first wave; [nests](Destructibles.md) release enemies when you damage them) |
| Gauntlet | only the Increase Challenge pillar |
| Shop | no enemies |
| Elite | 1 random [elite enemy](Elite_Enemies.md) of the biome, plus extra elites (below) |
| Boss | 1 random [boss](Bosses.md), plus extra bosses (below) |
| Arcade, Holdout | the first wave |

On fighting islands the game can also add: [Immortal Snails](Immortal_Snail.md) (Snailed [difficulty modifier](Difficulty_Modifiers.md) or the Immortal Snails [challenge modifier](Challenge_Modifiers.md)), 10 [Starfish](Starfish.md) (Starfish Party), an elite from the Death Wish [blessing](Blessings.md), and an elite from Ambushing Elites (on island 3 of each biome). How waves are built is on [Enemy Spawning](Enemy_Spawning.md).

**Extra elites or bosses** on Elite and Boss islands, on top of the first one:

| Source | Extra |
|---|---|
| [Looping](Looping.md) | +1 per loop, at most +2 (loop 1: +1, loop 2 and later: +2) |
| Unfair Bosses difficulty modifier | +1 |
| XL Totem | +2 per XL level |
| [Juggernaut](Juggernaut.md), [Up The Ante](Up_The_Ante.md), [Rising Star](Rising_Star.md) | their enemy-count bonus, rounded down |

Each extra one is a new random pick from the same list, so it can be a different elite or boss. With no perks and no modifiers you fight 1 elite in the first loop, 2 in the second and 3 from the third loop on.

## Reward chests

Shortly (0.25 s) after an island is cleared, the reward chests appear on a ring 15 m (1500 units) around the reward spot. Each player gets their own chests. See [Chests](Chests.md) for what each chest holds.

| Island | Main reward |
|---|---|
| Arena, Horde, Demolition | the chest of the portal's loot pool: Damage, Critical, Elemental, Speed, Luck, Health, Economy, Skill, Greed, Upgrade, Random, Relic or Spiked chest |
| Anvil loot pool | 3 [anvils](Enhancements.md) to pick from (5 with [Blacksmith Amulet](Blacksmith_Amulet.md)); a Random chest instead if you have nothing to enhance |
| Elite | Epic chest |
| Boss | Legendary chest |
| Gauntlet | no chest, only the Gauntlet rewards |

Extra chests on top (per player):

| When | Extra |
|---|---|
| Island 1 of the run | 1 Regeneration chest |
| Every 7th island of a biome (elite or boss) | 1 Health chest |
| Elite island at position 7, in the first four loops only (islands 1-112: islands 7, 14, 21, 35, 42, 49, ... 105) | 1 Key chest ([Keys](Keys.md)). Boss islands never give one. |
| The island had challenge modifiers (not counting Death Wish's own 10 or the Impossible Mode III ones) | +1 main chest |
| [Flawless](Blessings.md) blessing and no damage taken | +1 main chest |
| [Rush](Blessings.md#rush-goal) goal reached | +1 main chest |
| [Death Wish](Blessings.md) blessing | +1 Legendary chest |
| [Performance Bonus](Performance_Bonus.md) and no damage taken | +1 main chest |
| [Duplication Ring](Duplication_Ring.md), elite or boss island, no damage taken | +1 main chest |
| [Skill Ring](Skill_Ring.md) and no damage taken | Epic chests become Legendary |
| [Bonus Chests](Bonus_Chests.md), [Care Package](Care_Package.md) | more main chests |
| Any island (12.5% chance) | 1 hidden Secret chest (see [Chests](Chests.md#secret-chests)) |
| XL Totem | +1 main chest per XL level |
| [Double Vision](Double_Vision.md), [High Roller](High_Roller.md) | double (or, for High Roller, maybe remove) the chests |

Checked in a real run: the chests of islands 1–30 matched these rules.

"No damage taken" means you took 0 damage on this island. This counter is reset at the start of every island.

## Island maps

Every island is its own map. The game picks one from the current [biome](Biomes.md)'s map lists:

| Island type | Map list used |
|---|---|
| Arena, Demolition, Gauntlet | Arena list |
| Horde | Horde list |
| Shop | Shop list (the same Tropical shop map in every biome) |
| Elite or Boss as the 7th island | Elite list |
| Early Elite (island 2 or 4 of a biome) | Arena list |
| Crab Island, Lobby, Arcade, Holdout | their own map |

All maps have the same pick weight, and the game avoids maps you played recently (it keeps a recent-maps list per island type). The lists are cleared when you go back to the lobby.

Map files in the game: Tropical (Arena A-L, Elite A, Horde A-C, Parkour A, Shop), Arctic (Arena A-K, Elite A, Horde A-B), Desert (Arena A-O, Horde A), Volcanic (Arena A-L, Horde A-B), plus Crab Island, Lobby, Arcade and Holdout.

## Island states

The game tracks where the current island is:

| State | Meaning |
|---|---|
| Waiting To Start | waiting for players ("THE RUN IS ABOUT TO START, GET READY!"); waits up to 30 s for more players, then 5 s before starting |
| Portal Countdown | a portal was chosen ("GET READY TO MOVE TO THE NEXT ISLAND!") |
| Started Island | fighting; timers run |
| Cleared Island | goal done ("ISLAND %d CLEARED"); rewards and portals appear |
| All Players Eliminated | everyone died |
| Game Over | the run is over; stats are saved |
| Restarting | going back to the lobby |

## Music

Shops play the shop music, Crab Island the victory music, and every 7th island of a biome (elite or boss) plays the boss music. Other islands play the biome's playlist.

## See also
- [Runs](Runs.md)
- [Portals](Portals.md)
- [Biomes](Biomes.md)
- [Gauntlet](Gauntlet.md)
- [Chests](Chests.md)
- [Enemy Spawning](Enemy_Spawning.md)
- [Elite Enemies](Elite_Enemies.md)

<details><summary>Sources</summary>

- Island types are `ECrabIslandType` (0 None, 1 Lobby, 2 NewRun, 3 ContinueRun, 4 Arena, 5 Horde, 6 Demolition, 7 Gauntlet, 8 Parkour, 9 Shop, 10 Elite, 11 Boss, 12 Biome, 13 CrabIsland, 14 Loop, 15 Arcade, 16 Holdout). Match states are `ECrabMatchState` 0-7.
- Time limits: `0x140cd2020` (GS match state). Countdown tick / timer end: `0x140ccf6d0`.
- Holdout: at island start every player character gets max health 1 (`0x140cca01e` -> `0x140c78770`).
- Island start: `0x140cdbcf0`; extra spawns (snails, starfish, Death Wish, Ambushing Elites): `0x140cdd700`.
- Extra elites/bosses: `0x140ce5700` - count = `min(loop, 2)` + 1 (Unfair Bosses) + `floor(0x140cd11a0) - 1` + 2 x XL level; each extra is a new weighted pick (`0x140cda4f0`).
- Reward ring 15 m and 0.25 s timer: `0x140cdb680`. Reward chests: `0x140ce1cb0` (Regeneration chest on island 1; Health chest at position 7; Key chest only for island type Elite, loop < 4, position 7: `0x140ce34af`).
- Flawless check reads `DamageTakenOnThisIsland` (`0x140d051c0`); reset at island start (`0x140d0a6b0`).
- Map choice: `0x140cdacf0` (Elite/Boss use `EliteIslands` only at position 7), weighted pick `0x140cd9fa0`, recent-map lists `GM+0x430..0x470` cleared on the way to the lobby.
- Music: `0x140cd2020` (position 7 = boss music, Shop = shop music, Crab Island = victory music).
- Game mode data: `WaitingForMorePlayersDelay` 30, `PreStartDelay` 5.
</details>
