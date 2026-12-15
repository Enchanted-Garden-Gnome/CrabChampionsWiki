# Portals

Portals appear after you clear an [island](Islands.md) and take you to the next one. Each portal shows the next island's type and reward, and sometimes a [blessing](Blessings.md) or [challenge modifiers](Challenge_Modifiers.md). Walk in and interact ("ENTER PORTAL") to choose it.

## Portal types

| Portal | Leads to | Text shown in game |
|---|---|---|
| New Run | island 1 (Arena) | "Start a shiny new run! (This will clear the autosave of a previous run if you had one)" |
| Continue Run | your saved island | "Resume your previously saved run" |
| Arena | Arena island | "Defeat all enemies!" |
| Horde | Horde island | "Survive a horde of enemies! Enemies gain health, movement speed and damage after each wave" |
| Demolition | Demolition island | "Destroy all enemy nests!" |
| Gauntlet | [Gauntlet](Gauntlet.md) island | "Clear increasingly challenging waves of enemies for more and more loot!" |
| Elite | Elite island | "Defeat an elite enemy to get an Epic reward chest" |
| Shop | [Shop](Shop.md) | "Visit Tony the Shopkeeper and buy loot!" |
| Boss | Boss island | "Defeat the boss to become a champion" |
| Biome | island 1 of the next [biome](Biomes.md) (an Arena) | "Progress to the next biome" |
| Crab Island | the victory island | "Celebrate victory!" |
| Loop | the first biome again, with much stronger enemies ([Looping](Looping.md)) | "Loop back to the first biome ... (this run will still count as a victory even if you get eliminated)" |
| Arcade | [Arcade](Arcade.md) minigame | "Eliminate as many enemies as possible before the time runs out!" |
| Holdout | [Holdout](Holdout.md) minigame | "Survive as many waves as possible without getting hit!" |
| Parkour | [Parkour](Parkour.md) | "Get to the finish line as fast as possible for the best rewards!" (never appears in this build) |

Arcade and Holdout portals refuse to work when more than one player is in the game.

## Which portals appear

Islands come in groups of 7 (one [biome](Biomes.md)). "Position" below is the place (1-7) of the island you **just cleared**.

| You just cleared | Portals offered |
|---|---|
| Lobby | New Run, plus Continue Run if you have a saved run |
| Position 1, 2 or 3 | 3 portals. **A**: Horde 40%, else Demolition 20%, else Arena (overall 40% / 12% / 48%). **B**: Arena. **C**: Elite 15% (only after position 1 or 3), else Arena. |
| Position 4 | 3 portals. **A**: Arena. **B**: Gauntlet 15%, else Arena. **C**: Arena. |
| Position 5 | Shop only |
| Position 6 | Elite only (Boss in the last biome of a loop) |
| Position 7 | Biome only. After a boss (island 28, 56, ...): Loop **and** Crab Island. |

Checked in a real run: all 36 portal sets in two runs followed this table.

So an early Elite island can only be island 2 or 4 of a biome (15% each time), and a Gauntlet can only be island 5.

- **[Portal Ring](Portal_Ring.md):** after positions 1-4, each player who owns it adds one more portal. After positions 1-3 it is Horde 30%, else Demolition 20%, else Arena; after position 4 it is always Arena.
- **[XL Totem](Totems.md):** after positions 3, 4 or 6 there is a 15% chance that an XL Totem takes one of the portal spots. It only happens if every portal is an Arena, Horde or Elite portal. So it never appears before a boss, or next to a Demolition or Gauntlet portal.
- Portals stand on a circle 6.5 m (650 units) around the portal spot, 3 m above the ground.

## What a portal carries

Each portal carries three things to the next island: a reward loot pool, up to one blessing, and a list of challenge modifiers.

### Reward loot pool

Only **Arena, Horde and Demolition** portals get a loot pool. It decides which [chest](Chests.md) you get after clearing the island. The portals in one set never share a pool. The pick is weighted:

| Loot pool | Weight | Chance for the first portal (all 14 possible, total weight 10) |
|---|---|---|
| Damage | 1 | 10% |
| Health | 1 | 10% |
| Random | 1.25 | 12.5% |
| Critical, Elemental, Speed, Luck, Economy, Skill | 0.75 each | 7.5% each |
| Anvil | 0.75 | 7.5% |
| Upgrade | 0.5 | 5% |
| Relic Chest | 0.5 | 5% |
| Greed | 0.25 | 2.5% |
| Spiked Chest | 0.25 | 2.5% |

- **Anvil** can only be picked if at least one player has an item that can still get an [enhancement](Enhancements.md), and never when an XL Totem appeared in this set.
- Elite, Boss, Shop, Gauntlet, Biome, Loop and Crab Island portals have no loot pool: an Elite island gives an Epic chest, a Boss island a Legendary chest, a Gauntlet its own rewards.
- What each pool contains: [Loot](Loot.md), [Chests](Chests.md).

### Challenge modifiers

- Once per portal set, the first **Arena** portal that rolls **7.5%** gets **2 random** [challenge modifiers](Challenge_Modifiers.md). Clearing that island gives one extra reward chest.
- With the **Impossible Mode III** [difficulty modifier](Difficulty_Modifiers.md), Elite and Boss portals get **3 random** challenge modifiers (never One Hit, Twinned Enemies or Explosive Enemies). These give no extra chest.
- A **Death Wish** blessing adds 10 more modifiers when you go through (see [Blessings](Blessings.md)).
- Portals with the Anvil or Spiked Chest pool never get modifiers or a blessing.

### Blessing

| Portal | Chance | Possible blessings |
|---|---|---|
| Horde | 10% | all 10; then 40% chance to become Flawless |
| Arena | 5% | 8 (no Flawless, no Rush) |
| Demolition | 5% | 6 (no Flawless, Rush, Death Wish or Glasshouse); then 40% chance to become Flawless |

The chance is multiplied by 2.5 for every player who owns [Blessed Ring](Blessed_Ring.md). The full rules (which blessings are removed, exact odds) are on [Blessings](Blessings.md#how-often-blessings-appear).

## Choosing a portal

- Walk into a portal and interact. A short countdown starts, then you travel.
- In [multiplayer](Multiplayer.md) players vote ("VOTE FOR THE PORTAL TYPE THAT YOU WANT NEXT!"). The game counts the votes per portal.
- When you go through, the island number goes up by 1 (except for Crab Island, which keeps the boss's island number). The portal's loot pool, blessing and challenge modifiers move to the new island.
- The game picks a random map for the new island from the biome's lists and avoids maps used recently (see [Islands](Islands.md#island-maps)).

## See also
- [Islands](Islands.md)
- [Runs](Runs.md)
- [Blessings](Blessings.md)
- [Challenge Modifiers](Challenge_Modifiers.md)
- [Chests](Chests.md)
- [Totems](Totems.md)

<details><summary>Sources</summary>

- Portal generation: `ACrabGM` `0x140ce01e0` (`SpawnPortals`). Portal classes `DA_Spawnables+0x660` (NewRun) .. `+0x6C0` (Loop). Chance roll `0x140d1a040` (true if `rand 0..100 < chance`).
  - Position 7: last biome (`0x140cd0730`) -> Loop + Crab Island, else Biome. Position 6: Boss / Elite. Position 5: Shop.
  - Positions 1-4: portal A Horde 40% / Demolition 20% only if position < 4 (`0x140ce0555`); portal B Gauntlet if 15% roll and position == 4 (`0x140ce05b1`); portal C Elite if position < 4, 15% roll and position != 2 (`0x140ce063d`).
  - Portal Ring = relic type 13, one extra portal per owner (`0x140ce06df`), Horde 30% / Demolition 20% if position < 4.
  - XL Totem: 15% roll, position 3, 4 or 6, every portal class must be Arena/Horde/Elite (`0x140ce07e3`..`0x140ce0a1a`). Portal circle radius 650 (`0x140ce0b0c`).
  - Challenge modifiers: 7.5% on the first Arena portal (`0x140ce12db`), random modifier `0x140cd16b0`. Pools 12 (Anvil) and 14 (Spiked) skip modifiers and blessings (`0x140ce12bc`).
  - Blessing chance 5% (10% Horde) `0x140ce13e1`, x2.5 per Blessed Ring (relic 24) `0x140ce1446`.
- `FCrabPortalInfo` = challenge modifier list, blessing, reward loot pool. Copied into the game state in `0x140cc77d0`.
- Impossible Mode III elite/boss modifiers: `0x140ce0f58`.
- Arcade/Holdout single player: `0x140c8fe20`.
</details>
