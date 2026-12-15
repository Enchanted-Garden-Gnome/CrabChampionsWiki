# Runs

A run is one attempt from the [Lobby](Lobby.md) to victory or defeat: 28 [islands](Islands.md) in 4 [biomes](Biomes.md), ending with a [boss](Bosses.md) on island 28.

## A run, step by step

1. **Lobby.** Pick your [weapon](Weapons.md), [ability](Abilities.md) and [melee weapon](Melee_Weapons.md), set your [difficulty](Difficulty.md), then walk into the **New Run** [portal](Portals.md) (or **Continue Run** if you have a saved run).
2. **Islands 1-28.** Every biome has 7 islands. Clear an island, collect your reward [chests](Chests.md), then choose the next island from the portals that appear.
3. **The boss.** Island 28 (the 7th island of the 4th biome) is a Boss island.
4. **After the boss** you get two portals:
   - **Crab Island**: the victory island. Collect the crown and the run is a **win**.
   - **Loop**: start again at the first biome with much stronger enemies (island 29 and up). See [Looping](Looping.md). The run already counts as a win, even if you die later.
5. **Game over** when every player is eliminated. Your stats are saved and you go back to the lobby.

**What counts as a win:** the run ends on Crab Island, or it ends anywhere after island 28. So dying after you loop is still a win.

## Timeline of one loop

"Position" is the island's place inside its biome (1 to 7). Numbers are for the first loop; add 28 for each later loop (island 29 is position 1 of Tropical again).

| Island | Biome | Position | What it is |
|---|---|---|---|
| 1 | [Tropical](Tropical.md) | 1 | Arena. Also gives a Regeneration chest. |
| 2 | Tropical | 2 | Your choice: Arena, Horde, Demolition or (15%) Elite |
| 3 | Tropical | 3 | Your choice: Arena, Horde or Demolition |
| 4 | Tropical | 4 | Your choice: Arena, Horde, Demolition or (15%) Elite. Run is **autosaved**. |
| 5 | Tropical | 5 | Your choice: Arena or (15%) [Gauntlet](Gauntlet.md) |
| 6 | Tropical | 6 | [Shop](Shop.md) |
| 7 | Tropical | 7 | Elite island. Epic chest + Health chest + Key chest. |
| 8 | [Arctic](Arctic.md) | 1 | Arena. **Autosave.** |
| 9-10 | Arctic | 2-3 | choice (as islands 2-3) |
| 11 | Arctic | 4 | choice (as island 4). **Autosave.** |
| 12 | Arctic | 5 | Arena or Gauntlet |
| 13 | Arctic | 6 | Shop |
| 14 | Arctic | 7 | Elite island |
| 15 | [Desert](Desert.md) | 1 | Arena. **Autosave.** |
| 16-19 | Desert | 2-5 | choices (18 is **autosaved**) |
| 20 | Desert | 6 | Shop |
| 21 | Desert | 7 | Elite island |
| 22 | [Volcanic](Volcanic.md) | 1 | Arena. **Autosave.** |
| 23-26 | Volcanic | 2-5 | choices (25 is **autosaved**) |
| 27 | Volcanic | 6 | Shop |
| 28 | Volcanic | 7 | **Boss island.** Legendary chest + Health chest. Then Crab Island or Loop. |

So every biome has 1 fixed Arena, 4 islands you choose, 1 Shop and 1 Elite island (a Boss island in the last biome). One loop has 4 shops, 3 elite islands and 1 boss island, plus any early Elite or Gauntlet islands you pick.

- Checked in a real run from island 1 to 30: every fixed island, chest and portal was as in this table.
- The exact portal odds are on [Portals](Portals.md). The island types are explained on [Islands](Islands.md).
- An [XL Totem](Totems.md) can appear among the portals before islands 4, 5 and 7 of a biome (never before the boss).
- The biome order is always Tropical, Arctic, Desert, Volcanic. Only with all 16 [difficulty modifiers](Difficulty_Modifiers.md) on is it shuffled.

## What carries over between islands

All islands of a run are loaded into the same game world, so your player data simply stays. You keep everything: health, [armor](Armor.md) plates, weapon, ability, melee weapon, all mods, [perks](Perks.md) and [relics](Relics.md) with their levels and [enhancements](Enhancements.md), [inventory](Inventory.md) slots, [crystals](Crystals.md), [combo](Combo.md) and run stats.

Hidden progress counters also carry over from island to island, for example the kill counters of [Checklist](Checklist.md), [Assassin](Assassin.md) and [Bonus Chests](Bonus_Chests.md) and the island counters of [Care Package](Care_Package.md) and [Level Up](Level_Up.md). Checked in a real run: they kept counting across islands and biomes. Shops do not count as cleared islands.

What resets at the start of each island:

| Reset each island | Why it matters |
|---|---|
| Damage taken on this island | Decides "flawless" rewards ([Flawless](Blessings.md) blessing, [Performance Bonus](Performance_Bonus.md), [Duplication Ring](Duplication_Ring.md), [Skill Ring](Skill_Ring.md)) |
| The island kill counter | Used by [Tasty Orange](Tasty_Orange.md) |
| [Challenge modifiers](Challenge_Modifiers.md) and the [blessing](Blessings.md) | They belong to one island only |
| Island timers, enemies, totems | New island, new set |

In [multiplayer](Multiplayer.md), a player who died comes back at the start of the next island with 25% of their max health.

Everything above is wiped when you return to the lobby. It is also wiped when an [Arcade](Arcade.md) or [Holdout](Holdout.md) minigame starts.

## Autosave and Continue Run

- The game saves your run when you **enter** an island at position 1 or 4 of a biome: islands 4, 8, 11, 15, 18, 22, 25, 29, 32, ... Island 1 and the minigames are never saved.
- The save holds the next island (type, biome order, [challenge modifiers](Challenge_Modifiers.md), blessing, reward), your whole inventory, health, crystals, run stats and difficulty. The full list is on [Stats](Stats.md#autosave).
- In the lobby a **Continue Run** portal appears while a save exists. It puts you at the start of the saved island with the saved inventory.
- Hidden perk counters (see above) are not in the save, so after Continue Run they start over.
- The save is deleted on game over (not after a minigame). The New Run portal also says that it clears the old save.
- Quitting to the lobby in the middle of a run keeps the last save.
- Each time you enter island 1, one **attempt** is added to your [stats](Stats.md) for that difficulty.

## Game over

- When all players are eliminated the game shows "All Players Eliminated", then the game-over screen 2.5 s later.
- Your stats for that difficulty are saved: attempts, wins, win streak and highest island (see [Stats](Stats.md)). [Challenges](Cosmetics.md#challenges) are checked, [account XP](Account_Level.md) is added, and on a win your loadout can earn a [medal](Ranks.md#weapon-medals).
- In the minigames ([Arcade](Arcade.md), [Holdout](Holdout.md)) the game-over screen shows your score and saves a high score instead.

## Multiplayer

More players make islands harder (more enemies, more health, a bigger [Rush](Blessings.md#rush-goal) goal). Players vote on the next portal. See [Multiplayer](Multiplayer.md) and [Enemy Spawning](Enemy_Spawning.md). Arcade and Holdout are single player only.

## See also
- [Islands](Islands.md)
- [Portals](Portals.md)
- [Biomes](Biomes.md)
- [Looping](Looping.md)
- [Lobby](Lobby.md)
- [Difficulty](Difficulty.md)
- [Stats](Stats.md)

<details><summary>Sources</summary>

All addresses are in `CrabChampions-Win64-Shipping.exe`.

- Island position = `CurrentIsland % 7` (0 means 7): `0x140ccf8d0`; islands per biome = 7: `0x140cd1310`; last biome = islands 22-28 of each loop: `0x140cd0730`.
- Portal sets per position: `0x140ce01e0` (spawnable portal classes `NewRunPortal`..`LoopPortal` at `DA_Spawnables+0x660..0x6C0`).
- Portal chosen: `0x140cc77d0`. Crab Island sets the biome and travels **without** adding 1 to the island number; every other portal adds 1 (`0x140cd3480`). Loop / New Run rebuild the biome order (`0x140cccf00`, shuffled only if `0x140cd05a0`).
- Win: `0x140cd0790` = island type `CrabIsland` or `CurrentIsland > 28`.
- Islands are streamed levels: `0x140cdacf0` (map pick) -> `UCrabGI` `0x140cba4a0` (`UnloadStreamLevel`, callback `OnStreamLevelUnloaded`) -> `0x140cba410` (`LoadStreamLevel`). Game mode, game state and player states stay alive between islands.
- Per-island reset (game mode, match state `StartedIsland`, `0x140cc9d30`): `PS+0x35C` island kill counter (`0x140d0b6e0`), `DamageTakenOnThisIsland` (`0x140d0a6b0`), `PS+0x474`, `IslandRewardRarity` (`0x140d0b740`). Dead players respawn with 25% max health: `0x140ccd300` -> `0x140ccd450`.
- Full player reset (`ACrabPS::Reset` `0x140d0a630` -> `0x140d0b800`): back to lobby `0x140ccd780`; Arcade/Holdout start `0x140cca1e1`.
- Perk counters `PS+0x448..0x45C` are only set in `0x140d0b800`; Level Up counter decremented on island clear (`0x140cc9af6`), Care Package counter in the reward code (`0x140ce3182`).
- Autosave flag: `0x140ced5f0` (new position 1 or 4, not island 1, not Arcade/Holdout). Save written in `ClientOnEnteredPortal` `0x140cea1e0`, which also calls `IncrementAttempts` `0x140cacb30` when entering island 1. Restore (`ServerRestoreAutoSave`, `0x140cee750` -> `0x140d0a870`) only happens through the Continue Run portal (`0x140cf4ea0` -> `0x140cee510`).
- Game over: `0x140cc8d10` (2.5 s delay); it sends `ClientClearAutoSave` unless the island is a minigame. No clearing code was found on the New Run path, only the portal text.
</details>
