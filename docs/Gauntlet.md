# Gauntlet

A Gauntlet is a push-your-luck [island](Islands.md): you fight up to 5 waves, and before each wave you accept one more [challenge modifier](Challenge_Modifiers.md) in exchange for one more reward. You can stop after any wave and take everything you collected.

## Where it appears

- Only as island 5 of a [biome](Biomes.md) (after clearing island 4): one of the three [portals](Portals.md) becomes a Gauntlet portal with **15%** chance.
- It uses an Arena map of the biome.
- Gauntlet portals never have a loot pool, a blessing or challenge modifiers of their own.

## How it works

The island starts with **no enemies** and one pillar.

1. **Interact** with the **Increase Challenge** pillar to start wave 1. Its modifier is added to the island and its reward is added to your reward list.
2. Clear the wave (kill all enemies).
3. Two pillars appear about 10 m apart:
   - **Increase Challenge** - shows the next modifier and reward. Interact to start the next wave.
   - **End Island** - interact to end the island and get your rewards.
4. Repeat. After wave **5** is cleared the island ends by itself ("WAVE %d/5").

Pillars have a 2 s interaction cooldown. Waves get bigger: each wave's enemy budget (the points the game spends on enemies) grows by `(1 + 0.25 x wave) x (1 + 0.33 x wave)` (see [Enemy Spawning](Enemy_Spawning.md)).

## Pillar modifier

| Wave | Modifier on the pillar |
|---|---|
| 1 | always **No Healing** |
| 2-5 | random, never One Hit, Freezing Ground, Burning Ground, or one already active |

Modifiers stack: by wave 5 you have 5 modifiers active.

## Pillar reward

Each Increase Challenge pillar rolls one reward when it appears. With `n` = the wave it starts:

1. `7.5 x n`% chance: an **Epic** pickup (75%) or a **Legendary** pickup (25%).
2. Otherwise `20 x n`% chance: a **Common** pickup or a **random-rarity** pickup (50/50).
3. Otherwise: an **Armor** plate or a **Crystal Bundle** (50/50).

| Wave n | Epic/Legendary | Common/Random rarity | Armor/Crystal bundle |
|---|---|---|---|
| 1 | 7.5% | 18.5% | 74% |
| 2 | 15% | 34% | 51% |
| 3 | 22.5% | 46.5% | 31% |
| 4 | 30% | 56% | 14% |
| 5 | 37.5% | 62.5% | 0% |

The six reward types are Crystal Bundle, Armor, Common Pickup, Random Rarity Pickup, Epic Pickup and Legendary Pickup. The screen keeps a running count ("%d armor plates", "%d crystal bundles", "%d common pickups", "%d random rarity pickups", "%d epic pickups", "%d legendary pickups").

## Rewards at the end

- When the island ends (End Island pillar or after wave 5), all collected rewards spawn. See [Armor](Armor.md), [Crystal Bundle](Crystal_Bundle.md), [Loot](Loot.md).
- A Gauntlet island gives **only** these rewards: no normal reward chest, no blessing chests, no Death Wish Legendary chest, no extra chest for its challenge modifiers.
- If everyone dies during the Gauntlet the run ends as usual and the rewards are lost.

## Other notes

- With the [Countdown](Difficulty_Modifiers.md#countdown) difficulty modifier, each cleared wave that leads to new pillars (waves 1-4) adds 30 s to the countdown, +6 s per extra player. Ending the island adds the usual 45 s.
- The Gauntlet is started and ended by interacting with the pillars; it does not start on its own.

## See also
- [Islands](Islands.md)
- [Challenge Modifiers](Challenge_Modifiers.md)
- [Portals](Portals.md)
- [Loot](Loot.md)
- [Difficulty Modifiers](Difficulty_Modifiers.md)

<details><summary>Sources</summary>

- Pillar init (modifier + reward roll): `0x140c8e7b0`. Pillar interact (`ECrabGauntletType` IncreaseChallenge -> add modifier and reward, start next wave; EndIsland -> clear island): `0x140c8ee00`.
- Pillar spawn (2 spots, End Island pillar only after wave 1): `0x140cde490`.
- Wave handler `0x140cd8ae0`: Gauntlet and wave counter `LM+0x510 < 5` -> spawn pillars and, with Countdown, add 30 s (`0x140ccf440`: `30 + round(0.2 x 30 x (players - 1))`); otherwise clear the island.
- Wave budget: extra `1 + 0.25 x wave` at `0x140cdf262`. Budget factor `LM+0x51C = 1.333 (+0.667 Ultra Chaos) x (1 + 0.33 x LM+0x510)`: `0x140cdc7e0` / `0x140cdeee8`.
- Rewards are `ECrabGauntletReward`; only these are given on Gauntlet islands (`0x140ce1cb0`).
</details>
