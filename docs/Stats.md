# Stats

The game keeps **run stats** for one [run](Runs.md), and **long-term stats** in your save file for each [difficulty](Difficulty.md) rank.

## Run stats

Each player has their own counters. They carry over from island to island, are stored in the [autosave](#autosave), and are wiped when you return to the [lobby](Lobby.md).

| Stat | Meaning |
|---|---|
| Eliminations | Enemies you killed. Also used for [account XP](Account_Level.md) (1 XP per 10 eliminations, times the difficulty level). |
| Damage dealt | Total damage you dealt (a whole number, up to about 4.29 billion). |
| Highest damage dealt | Your biggest single hit (used by the "100K damage in a single shot" [challenge](Cosmetics.md#challenges)). |
| Damage taken | Total damage you took. |
| Damage taken on this island | Reset at the start of every island. It must be 0 for "no damage taken" rewards (see [Islands](Islands.md#reward-chests)). |
| Flawless islands | Islands you cleared without taking damage (see the Flawless [blessing](Blessings.md)). |
| Shots fired | Shots of your weapon (kept in the autosave; "win without firing" challenge). |
| Times salvaged | Pickups you [salvaged](Salvaging.md). |
| Shop purchases / shop rerolls | Purchases and rerolls at [shops](Shop.md). |
| Totems destroyed | [Totems](Totems.md) destroyed in the run ("destroy 25 totems" challenge). |
| Crystals | Your current [crystals](Crystals.md). |
| Combo | Your current [combo](Combo.md). |
| Total time taken | Time of the run in seconds (used by the speedrun challenges). |

### Game-over screen

At the end of a run the game shows "VICTORY" or "DEFEAT", the [difficulty](Difficulty.md) name (for example "Flex Prismatic Difficulty"), your attempts, wins, win streak, islands survived, highest island reached and total time. A row per player shows damage dealt, eliminations, damage taken and flawless islands, with a crown icon for the MVP. It also lists newly completed [challenges](Cosmetics.md#challenges) with their skins, and any new [medals](Ranks.md#weapon-medals) for your weapon, ability and melee weapon.

The attempts, wins, streak and highest island shown are those of the **difficulty rank you just played**.

## Long-term stats (per difficulty rank)

The save file has four numbers for each rank from Bronze to Prismatic:

| Stat | When it changes |
|---|---|
| Attempts | +1 when you enter island 1. |
| Wins | +1 when a run ends as a win. |
| Win streak | +1 on a win, back to 0 on a loss. |
| Highest island reached | Raised if this run went further. |

What counts as a **win**: the run ends on the Crab Island, or it ends anywhere after island 28 (so dying after you [loop](Looping.md) is still a win). All four stats use the difficulty rank of the run.

The save also keeps old counters for the former difficulties Easy, Normal, Nightmare and Ultra Chaos. The current game does not update them.

The [Arcade](Arcade.md) and [Holdout](Holdout.md) minigames keep a **high score** each.

## Stats pedestal

The stats pedestal in the [Lobby](Lobby.md) shows a stats panel (probably one pedestal per player in the lobby; each player's client sends its numbers to the host as "lobby stats"):

- Player name and current difficulty.
- Attempts, wins, win streak and highest island reached (for that difficulty).
- Number of completed challenges and cosmetics unlocked out of the total.
- How many weapons, abilities, melee weapons, weapon mods, ability mods, melee mods, perks and relics are [unlocked](Unlocks.md) out of the total, with progress bars, and a total unlocked percentage.

The number of loose crowns that fall into the lobby equals the wins in these lobby stats (see [Cosmetics](Cosmetics.md#crowns)).

## Save file

The game saves to the slot **`SaveSlot`**. Settings (graphics, sound, controls, key binds) are in a separate slot **`Settings`**. The game also writes rotating backups **`SaveSlotBackupA`** to **`SaveSlotBackupF`**; the save remembers the name and date of the last backup (probably about one backup per day; not verified).

What `SaveSlot` stores:

| Field | Content |
|---|---|
| Game version | Version number of the game that wrote the save (current build: 2470). |
| Account | [Account level](Account_Level.md), its XP value, [keys](Keys.md). |
| Medals | The [medal](Ranks.md#weapon-medals) of every weapon, ability and melee weapon. |
| Difficulty | Your chosen [difficulty](Difficulty.md) rank and [difficulty modifiers](Difficulty_Modifiers.md). A brand-new save has Nightmare switched on. |
| Loadout | Equipped crab skin, weapon, ability and melee weapon (defaults: Auto Rifle, Grenade, Claw). |
| Challenges | Progress of every [challenge](Cosmetics.md#challenges). |
| Unlocks | Lists of unlocked weapons, abilities, melee weapons, weapon mods, ability mods, melee mods, perks and relics. See [Unlocks](Unlocks.md). |
| Per-rank stats | Attempts, wins, win streak, highest island for Bronze ... Prismatic, plus the old Easy / Normal / Nightmare / Ultra Chaos counters. |
| Autosave | The current run (see below). |
| High scores | Arcade and Holdout. |

When the save loads, the game rebuilds the medal list from the current weapon list (new weapons start at Bronze, broken values are reset to Bronze) and merges saved challenge progress into the current challenge list.

### Autosave

Your run is saved so you can continue it later from the lobby (Continue Run [portal](Portals.md)). The autosave is written when you enter the 1st or 4th island of a [biome](Biomes.md) (islands 4, 8, 11, 15, ...; never island 1 or a minigame). See [Runs](Runs.md#autosave-and-continue-run). It stores:

- run time, difficulty rank and modifiers, the Countdown timer;
- the next island (biome order, biome, island number, island type, XL level, [challenge modifiers](Challenge_Modifiers.md), [blessing](Blessings.md), reward loot pool);
- your run stats (combo, eliminations, shots, damage, flawless islands, salvages, shop counters, totems, crystals, time);
- health and armor, base max health, health/damage/size multipliers;
- weapon, ability, melee weapon, every mod, perk and relic with levels, and your number of slots of each kind;
- completed challenges of the run.

The autosave is deleted on game over. It is only loaded when you enter the Continue Run portal. In [multiplayer](Multiplayer.md) each player's game keeps its own save and sends it to the host then.

## See also

- [Ranks](Ranks.md)
- [Account Level](Account_Level.md)
- [Cosmetics](Cosmetics.md)
- [Unlocks](Unlocks.md)
- [Runs](Runs.md)
- [Lobby](Lobby.md)

<details><summary>Sources</summary>

- Run stats live on the player state `ACrabPS`. Full reset `0x140d0b800` (return to lobby `0x140ccd780`); `DamageTakenOnThisIsland` reset at island start `0x140d0a6b0`.
- Attempts: `0x140cacb30`, called from `0x140cea9f2` when the island number is 1 (no autosave is written there). Wins, streak, highest island: `0x140cc35c0`.
- Autosave rule `0x140ced5f0`, writing `0x140cea1e0`, deleting on game over `0x140cc8dfe`, loading `0x140cee510` (sends `ServerRestoreAutoSave`), from the Continue Run portal only `0x140cf4ea0`.
- Save classes `UCrabSG` (medals in `RankedWeapons`) and `UCrabSettingsSG`. Game-over screen `0x140d35980`.
</details>
