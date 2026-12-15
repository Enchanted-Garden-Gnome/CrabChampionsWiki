# Account Level

Your account level is a number that grows as you play. It is shown next to your name together with your [account rank](Ranks.md#account-rank). In the current game it is only a display of experience: nothing in the code is unlocked by it.

## Earning XP

XP is the points that raise your level.

You get account XP at the end of **every** run, win or loss:

```
XP = round( Difficulty level x (Island reached + Eliminations / 10) )
```

- **Difficulty level** is 1 + the number of red [difficulty modifiers](Difficulty_Modifiers.md) (1 to 9). See [Difficulty](Difficulty.md#difficulty-level-and-rank).
- **Island reached** is the island number the run ended on.
- **Eliminations** is your number of enemy kills in the run.

Examples:

| Run | Difficulty level | XP |
|---|---|---|
| Died on island 10 with 300 eliminations | 1 (no red modifiers) | 1 x (10 + 30) = 40 |
| Won on island 28 with 1,500 eliminations | 1 | 1 x (28 + 150) = 178 |
| Won on island 28 with 1,500 eliminations | 9 (Prismatic) | 9 x (28 + 150) = 1,602 |

## Levelling up

Each level needs **1,000 XP**. A new save starts at level 1.

The code that adds the XP looks unusual (not tested in game):

- The save stores one XP number. If a run's XP is not enough to reach the next level, the stored number is **replaced** by that run's XP, not added to it.
- If a run's XP is more than what is missing to the next level, you gain a level, 1,000 is taken off the run's XP, and the check repeats. Whatever is left becomes the new stored number.

If this reading is right, small runs do not add up over time: a level-up mostly comes from one run that earns more than the XP still missing.

## What it does

- It is shown in the player list next to your account rank medal.
- No unlock, difficulty option or item checks the account level. Unlocks come from [keys](Unlocks.md), and cosmetics from [challenges](Cosmetics.md#challenges).

## See also

- [Ranks](Ranks.md)
- [Stats](Stats.md)
- [Unlocks](Unlocks.md)

<details><summary>Sources</summary>

- XP formula and level loop: `0x140cc35c0` (`0x140cc39c5`-`0x140cc3a3d`). The stored number is `XPToNextLevelUp` (`SG+0x48`): `missing = 1000 - stored`; if `missing >= gain`, `stored = gain`; else level +1, `gain -= 1000`, `missing = 1000`.
- Difficulty level: `0x140ccf9a0`. Eliminations: `0x140d051d0`.
- A new save's stored number starts at 10,000 in the native defaults, so the first run that earns XP probably gives a level at once (not tested in game).
</details>
