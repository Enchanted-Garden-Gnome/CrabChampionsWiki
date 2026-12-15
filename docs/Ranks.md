# Ranks

Ranks are the medal colours of Crab Champions, from Bronze up to Prismatic. The same scale is used for three things: your **difficulty rank**, the **medal** of each weapon, ability and melee weapon, and your **account rank**.

## The ranks

| Value | Rank |
|---|---|
| 1 | Bronze |
| 2 | Silver |
| 3 | Gold |
| 4 | Sapphire |
| 5 | Emerald |
| 6 | Ruby |
| 7 | Diamond |
| 8 | Prismatic |

The value is used for your account rank (below). The game files also contain an unused Opal medal icon; there is no Opal rank.

## Difficulty rank

Your [difficulty](Difficulty.md) rank comes from how many red [difficulty modifiers](Difficulty_Modifiers.md) are on:

| Red modifiers | 0 | 1 | 2 | 3-4 | 5-6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| Rank | Silver | Gold | Sapphire | Emerald | Ruby | Diamond | Prismatic |

Bronze is never produced by the modifier menu (0 red modifiers gives Silver).

## Weapon medals

Every [weapon](Weapons.md), [ability](Abilities.md) and [melee weapon](Melee_Weapons.md) has its own medal, kept in your [save file](Stats.md#save-file). That is 21 weapons, 9 abilities and 6 melee weapons, 36 medals in all.

- Every one starts at **Bronze**.
- When you **win** a run, the weapon, ability and melee weapon you were holding at the end earn a medal equal to your difficulty rank, if that is higher than the medal they already have. Medals never go down.
- **Prismatic medal:** you need all 8 red modifiers **and** you must beat the boss on **island 56**, the end of the second [loop](Looping.md#has-looped-prismatic-medal-and-the-looper-challenge). Any other win with all 8 red modifiers gives Diamond.
- A loss never gives a medal.
- New medals are shown on the game-over screen ("ranked up" weapon / ability / melee weapon, with the medal icon).

What counts as a win: the run ends on the Crab Island (the victory island with the Victory Crown, "BECOME A CHAMPION"), or the run ends anywhere **after island 28**. So dying after you loop still counts as a [win](Runs.md).

## Account rank

Your account rank is the **average of all 36 medals**, shown next to your name (for example in the player list). The game adds up the medal values (Bronze = 1 ... Prismatic = 8) and compares the total with the number of items:

| Account rank | Needed |
|---|---|
| Prismatic | every medal is Prismatic |
| Diamond | average above 6.4 |
| Ruby | average above 5.4 |
| Emerald | average above 4 (Emerald = 5) |
| Sapphire | average above 3 |
| Gold | average above 2 |
| Silver | average above 1 |
| Bronze | otherwise |

Examples with all 36 items:

- 18 Gold and 18 Silver medals: total 90, average 2.5, which is **Gold** account rank (needs a total above 72).
- **Ruby** needs a total of at least 195 (average above 5.4), for example 15 Ruby and 21 Emerald medals. All Emerald (180) is not enough.
- **Diamond** needs a total of at least 231 (average above 6.4), for example 15 Diamond and 21 Ruby medals.

The account rank is worked out again at the end of every run.

### What account rank unlocks

- **Ruby or higher:** the 8 flex [difficulty modifiers](Difficulty_Modifiers.md).
- **Skins:** one challenge per account rank from Silver to Prismatic rewards a [crab skin](Cosmetics.md#challenges) (Silver, Fake Gold, Sapphire, Emerald, Ruby, Kaleidoscopic, Prismatic). These challenges stay completed even if your account rank later drops (for example when new weapons are added to the game).

## See also

- [Difficulty](Difficulty.md)
- [Difficulty Modifiers](Difficulty_Modifiers.md)
- [Account Level](Account_Level.md)
- [Cosmetics](Cosmetics.md)
- [Stats](Stats.md)

<details><summary>Sources</summary>

- Ranks are `ECrabRank`. Icons `T_Icon_Medal_*`; Prismatic uses the rainbow material `PrismaticMedalMat`.
- Rank of a difficulty: `0x140cd35b0`. Earned medal rank: `0x140cd1880` (level 9 without "has looped" `0x140cd0700` gives Diamond). Medals saved in `RankedWeapons` on a win: `0x140cc35c0`.
- Win: `0x140cd0790`. Account rank: `0x140d0a120`. Flex modifiers need account rank Ruby: `0x140d26fa0`.
</details>
