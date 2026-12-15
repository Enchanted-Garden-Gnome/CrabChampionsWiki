# Blessings

A blessing is a bonus rule that some [portals](Portals.md) carry to the next [island](Islands.md). It lasts for that one island. Most blessings give extra loot; Death Wish gives a big reward for a much harder island.

## List of blessings

| Blessing | In-game text | What it does |
|---|---|---|
| Flawless | "Get an extra reward chest if you take no damage on this island" | If you take 0 damage on the island, you get one more copy of the island's reward chest. Checked for each player. |
| Rush | "Get an extra reward chest if you eliminate more than %d enemies on this island" | If the team eliminates at least the goal number of enemies, every player gets one more reward chest. Only on Horde islands. Goal [below](#rush-goal). |
| Bountiful | "All enemies have a 3% chance to drop loot when eliminated on this island" | Every kill has a 3% chance to drop a random item (the Lesser loot pool, see [Loot](Loot.md)). |
| Gilded | "Higher rarity loot drops are much more likely on this island" | Adds **+2** to your loot luck (one red [difficulty modifier](Difficulty_Modifiers.md) adds only 0.125). It also counts for this island's reward chests, and ends when the next island starts. See [Rarity](Rarity.md). |
| Forged | "A bonus anvil spawns with your reward chests on this island" | An extra [anvil](Enhancements.md) spawns with your reward chests. |
| Death Wish | "Get a bonus legendary chest but an elite enemy and 10 random challenge modifiers are active on this island" | Adds 10 random [challenge modifiers](Challenge_Modifiers.md) (never One Hit) and an [elite enemy](Elite_Enemies.md) at the start of the island. Gives 1 extra Legendary chest. |
| Harvest | "Capture zones to earn bonus crystals on this island" | Spawns capture zones (5 per player + 1, so 6 in solo). Each zone has a 15 m radius and pays every player inside 2.5% of the Common [shop](Shop.md) price every 0.1 s, 20 times: about half a Common price per zone in [crystals](Crystals.md). The count only goes down while someone is inside. |
| Fuse Totems | "All totems are replaced by short lived fuse totems that dispense loot if you interact with them before they explode!" | The island's [totems](Totems.md) become Fuse Totems. |
| Crystallized | "10 more random crystals spawn on this island" | 10 extra crystal rocks spawn. |
| Glasshouse | "All destructibles are replaced by max health rocks that can be destroyed by any damage source" | The island's [destructibles](Destructibles.md) become Max Health Rocks, which any damage breaks (they raise your max [health](Health.md)). |

The names are the game's own names; the texts are copied from the game.

## How often blessings appear

Only Arena, Horde and Demolition portals can have a blessing. Portals whose reward is an Anvil or a Spiked Chest never have one.

| Portal | Chance | Blessings it can pick |
|---|---|---|
| Horde | 10% | all 10 |
| Arena | 5% | 8 (no Flawless, no Rush) |
| Demolition | 5% | 6 (no Flawless, Rush, Death Wish or Glasshouse) |

Step by step, for each portal:

1. Roll the chance above. It is multiplied by **2.5** for every player who owns [Blessed Ring](Blessed_Ring.md) (so 25% on Horde with one ring).
2. Make the list of blessings this portal type can pick.
3. Remove blessings already on another portal of the same set.
4. Remove **Gilded** if the portal's reward is the Greed loot pool.
5. Remove **Forged** if any player has nothing left to enhance.
6. Remove **Death Wish** 75% of the time (so it is rare).
7. Pick one of the rest at random (all equal).
8. On **Horde and Demolition** portals: 40% chance to change the result to **Flawless**.

Rough odds once a portal has a blessing (no other portals with blessings, everyone can enhance, not Greed):

| Portal | Flawless | Death Wish | Each other blessing |
|---|---|---|---|
| Horde | about 46% | about 1.5% | about 6.5% (Rush, Bountiful, Gilded, Forged, Harvest, Fuse Totems, Crystallized, Glasshouse) |
| Arena | never | about 3.1% | about 13.8% (Bountiful, Gilded, Forged, Harvest, Fuse Totems, Crystallized, Glasshouse) |
| Demolition | 40% | never | 10% (Bountiful, Gilded, Forged, Harvest, Fuse Totems, Crystallized) |

## Rush goal

The kill goal depends on where the Horde island is in its [biome](Biomes.md) (position 1-7), the number of players and the XL level of an [XL Totem](Totems.md):

`goal = 60 x (position of the Horde island)`, then `+20%` for each player after the first (rounded), then `x (1 + 2 x XL level)` (rounded).

With the **Ultra Chaos** difficulty modifier the base is 84 instead of 60.

| Horde island position | Goal (solo, no XL) | With Ultra Chaos |
|---|---|---|
| 2 | 120 | 168 |
| 3 | 180 | 252 |
| 4 | 240 | 336 |

Horde portals only lead to islands at positions 2-4. Kills by any player count toward the shared goal; reaching it ("at least", not "more than" as the text says) gives the extra chest to every player.

## Reward details

- Flawless, Rush and the challenge-modifier bonus each add one more copy of the island's normal reward chest (for example a second Damage chest).
- Death Wish adds a Legendary chest. Its own 10 modifiers do **not** also give the usual "challenge modifier" extra chest; that only happens if the island has more than 10 modifiers in total.
- [Gauntlet](Gauntlet.md) portals never have blessings.

## See also
- [Portals](Portals.md)
- [Challenge Modifiers](Challenge_Modifiers.md)
- [Blessed Ring](Blessed_Ring.md)
- [Chests](Chests.md)
- [Islands](Islands.md)
- [Rarity](Rarity.md)

<details><summary>Sources</summary>

- Blessings are `ECrabBlessing` 1-10 (Flawless, Rush, Bountiful, Gilded, Forged, DeathWish, Harvest, FuseTotems, Crystallized, Glasshouse). Description text: `0x140d10e30`.
- Blessing roll in `0x140ce01e0`: chance `0x140ce13e1` (5%, Horde 10%), Blessed Ring (relic 24) x2.5 `0x140ce1446`; candidates start at 1 for Horde, 3 otherwise (`0x140ce1486`); remove used ones; Greed pool (9) removes Gilded (`0x140ce1598`); Forged removed if `0x140d04790` is false for any player; Death Wish removed on a 75% roll (`0x140ce1743`); Demolition removes Death Wish and Glasshouse; uniform pick `0x140ce18d1`; Horde/Demolition 40% -> Flawless (`0x140ce1904`).
- Gilded luck: `0x140cd1080` adds 2.0 if the current blessing (`GS+0x301`) or the previous one (`GS+0x300`) is Gilded. `GS+0x300` is set from the current blessing when an island's rewards are handed out (`0x140cd30a0`, called at the end of `0x140ce1cb0`) and cleared when the next island starts (`0x140cd2703`); chests roll their items when opened.
- Harvest zone tick: `0x140cd4830` (pay `max(1, round(0.025 x Common price))` at `0x140cd4aea`; the constant 0.05 is doubled by the rounding trick; 20 ticks of 0.1 s from `BP_HarvestArea_TEST`).
- Rush goal: `SetBlessing` `0x140cd32f0`, called from `0x140cc77d0` **before** the island number goes up, so `position = CurrentIsland % 7` of the cleared island, plus 1 = the Horde island's position. Base 60 (84 if difficulty modifier 1, Ultra Chaos, is on and not in a minigame); players `round(0.2 x (n - 1) x goal)`; XL `round(2 x XL x goal)`. Portal text `0x140cd1a00` uses position + 1 while the cleared island is shown. (`0x140cc6412` is a debug-start path only.)
- Rush progress `GS+0x304` +1 per elimination (`0x140cc4ddc`); reward if progress >= goal (`0x140ce2dbc`).
- Death Wish: 10 modifiers from a shuffled list of 1-26 without One Hit (`0x140cc78d7`), elite at island start `0x140cdd700`, Legendary chest in `0x140ce1cb0`.
</details>
