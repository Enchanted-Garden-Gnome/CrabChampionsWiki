# Difficulty

You set the difficulty by switching on **difficulty modifiers** before a [run](Runs.md): the more red ones, the higher your **difficulty level** (1 to 9) and **difficulty rank** (Silver to Prismatic).

## How to set it

- In the [Lobby](Lobby.md), use the **Difficulty totem** ("CHANGE DIFFICULTY") to open the difficulty menu.
- The menu has two groups of [difficulty modifiers](Difficulty_Modifiers.md):
  - **8 red modifiers.** Always available. Each one you turn on raises the difficulty level by 1.
  - **8 flex modifiers.** Shown in a separate "Flex" panel. They are locked until your [account rank](Ranks.md#account-rank) is **Ruby or higher**. They make the run harder but do **not** raise the difficulty level or rank. Closing the Flex panel turns all flex modifiers off.
- Click a modifier to turn it on or off. A modifier that is on is shown at full brightness with a fire icon; one that is off is dimmed.
- The menu shows your **difficulty level**, your **loot luck bonus**, and lights up the flames of your current rank.
- Your choice is kept in the [save file](Stats.md#save-file) between sessions.
- Difficulty modifiers have **no effect** in the [Arcade](Arcade.md) and [Holdout](Holdout.md) minigames: the game treats them as switched off there.

## Difficulty level and rank

Difficulty level = 1 + the number of red modifiers that are on. The rank follows from the level:

| Red modifiers on | Difficulty level | Difficulty rank | Loot luck bonus shown |
|---|---|---|---|
| 0 | 1 | Silver | 0% |
| 1 | 2 | Gold | 13% (12.5%) |
| 2 | 3 | Sapphire | 25% |
| 3 | 4 | Emerald | 38% (37.5%) |
| 4 | 5 | Emerald | 50% |
| 5 | 6 | Ruby | 63% (62.5%) |
| 6 | 7 | Ruby | 75% |
| 7 | 8 | Diamond | 88% (87.5%) |
| 8 (all) | 9 | Prismatic | 100% |

- It does not matter *which* red modifiers you pick, only how many.
- **Bronze** is the lowest rank, but the modifier menu never gives it: with no red modifiers the game computes Silver. Bronze is only the starting value (and the starting [medal](Ranks.md) of every weapon). 
- The rank name shown at the end of a run gets a prefix when flex modifiers are on: **"Flex"** if any flex modifier is on, **"Full Flex"** if all 8 red and all 8 flex modifiers are on (for example "Flex Prismatic Difficulty").

## What difficulty changes

1. **The modifiers themselves.** All the gameplay changes (tougher enemies, more enemies, fewer slots, and so on) come from the modifiers you turned on. See [Difficulty Modifiers](Difficulty_Modifiers.md). The rank itself does not make enemies stronger.
2. **Loot luck.** Each red modifier adds 0.125 to the luck value the game uses when it rolls item [rarity](Rarity.md). The base value is 0.5, so with all 8 red modifiers your luck is 1.5, three times the base. (The Gilded [blessing](Blessings.md) adds 2.0 more.) Luck multiplies the chance that random [loot](Loot.md) rolls as Epic or Legendary. The menu shows the bonus as a percent (0.125 = 12.5%, rounded).
3. **Account XP.** The [account XP](Account_Level.md) you get at the end of a run is multiplied by your difficulty level (1 to 9).
4. **Medals.** When you win, your weapon, ability and melee weapon earn a [medal](Ranks.md) equal to your difficulty rank. A **Prismatic** medal also needs you to beat the boss on **island 56**, the end of the second [loop](Looping.md#has-looped-prismatic-medal-and-the-looper-challenge); otherwise you get Diamond.
5. **Extra keys on Prismatic.** On Prismatic difficulty, every [Key](Key.md) pickup gives **1 extra key** ("Prismatic difficulty gave you an additional key!").
6. **Statistics.** Attempts, wins, win streak and highest island are tracked separately for each rank. See [Stats](Stats.md).
7. **Challenges and skins.** Many [cosmetic](Cosmetics.md) challenges need a win on a certain rank or with a number of red modifiers.
8. **Multiplayer quick play.** The quick play menu groups lobbies by difficulty: "Bronze - Gold", "Sapphire - Ruby", "Diamond" and "Prismatic". See [Multiplayer](Multiplayer.md).

## Enemy health with Nightmare and Impossible Mode I

Only two modifiers change the enemy health formula: [Nightmare](Difficulty_Modifiers.md#nightmare) and [Impossible Mode I](Difficulty_Modifiers.md#impossible-mode-i). The table shows the game's enemy health multiplier for one player on a normal island (the full formula is on [Enemy Scaling](Enemy_Scaling.md)). Island 29 is the first island after looping.

| Island | No modifiers | Nightmare | Impossible Mode I | Both |
|---|---|---|---|---|
| 1 | 1.24 | 2.49 | 1.24 | 2.49 |
| 7 | 2.30 | 3.54 | 2.30 | 3.54 |
| 8 | 3.92 | 6.64 | 3.92 | 6.64 |
| 14 | 8.84 | 14.3 | 11.5 | 18.3 |
| 21 | 19.7 | 32.0 | 32.0 | 52.6 |
| 28 | 35.9 | 59.5 | 68.9 | 119 |
| 29 | 60.6 | 114 | 157 | 342 |
| 56 | 248 | 571 | 1,033 | 3,052 |
| 57 | 870 | 3,191 | 5,538 | 31,950 |

How Nightmare changes the health formula:

| Part of the formula | Normal | Nightmare |
|---|---|---|
| Flat base | 1.3 | 2.6 (doubled) |
| Growth exponent | 1.33 + 0.1 per loop | 1.5 + 0.225 per loop |
| Extra per biome reached | +50% | +65% |

Impossible Mode I multiplies the growth exponent by 1.4 and the extra health per additional player by 1.4. After island 28 it also multiplies the per-biome bonus by 1.4.

## Changes from the old wiki

The old community wiki (game version around V2003) described four difficulties: Easy, Normal, Nightmare and Ultra Chaos, with numbers such as "Nightmare: +50% enemy health". In the current game:

- Easy and Normal no longer exist. Difficulty is set only by modifiers.
- **Nightmare** and **Ultra Chaos** are now the first two red modifiers. Nightmare doubles enemy movement speed. Enemy health and damage are about 2x on island 1, 1.6x to 1.7x on islands 14 to 28, and pull far ahead once you loop. Ultra Chaos gives 50% more enemies and faster spawns and attacks.
- The save file still contains old Easy / Normal / Nightmare / Ultra Chaos attempt and win counters, but the current game does not appear to update them.

## See also

- [Difficulty Modifiers](Difficulty_Modifiers.md)
- [Ranks](Ranks.md)
- [Enemy Scaling](Enemy_Scaling.md)
- [Challenge Modifiers](Challenge_Modifiers.md) (per-island modifiers, a different system)
- [Lobby](Lobby.md)
- [Stats](Stats.md)

<details><summary>Sources</summary>

- Rank from the number of red modifiers: `0x140cd35b0` (stored in the game state) and `0x140cd1880` (medals). Difficulty level: `0x140ccf9a0`. Rank name with "Flex" / "Full Flex": `0x140ccfc80`.
- Menu: `0x140d26fa0`, `0x140d269f0`, Flex panel `0x140d26770`. No effect in minigames: `0x140cd0550`.
- Loot luck: `0x140cd1080` (0.125 per red modifier, +2 Gilded). Extra key on Prismatic: `0x140cf82a0`.
- Enemy health: `0x140cd0130` (the table was recomputed from this formula).
- Not tested in game: that the menu shows Silver with no red modifiers.
</details>
