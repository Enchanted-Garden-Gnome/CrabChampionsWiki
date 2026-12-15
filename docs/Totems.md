# Totems

Totems are stone pillars you interact with for a reward, usually at a price in crystals, health or max health; many can explode after use.

The price can be [crystals](Crystals.md), health or max health. Most totems can be used several times but may **explode** after a use. Some totems are lobby stations (Key, Cosmetics, Difficulty, Multiplayer).

## All totems

"Explode" is the chance to explode after a successful use (see [Explosion](#explosion)). "Weight" is how often it is picked when totems spawn. `C` = the Common shop price at the current island, `E` = the Epic price (see [Shop](Shop.md#prices)).

| Totem | Game text | Cost | Effect | Explode | Weight |
|---|---|---|---|---|---|
| Cosmetics | EQUIP COSMETICS | - | opens the [cosmetics](Cosmetics.md) menu (lobby) | 0% | 1 |
| Difficulty | CHANGE DIFFICULTY | - | opens the [difficulty](Difficulty.md) menu (lobby) | 0% | 1 |
| Key | DISPENSE KEYS TO UNLOCK NEW LOOT PERMANENTLY | 3 [keys](Keys.md) | gives a locked item to unlock; once per run per player | 0% | 1 |
| Multiplayer | JOIN OR HOST A MULTIPLAYER GAME | - | opens the [multiplayer](Multiplayer.md) menu (lobby) | 0% | 1 |
| Health | 50% CHANCE TO DOUBLE MAX HEALTH, 50% CHANCE TO HALVE MAX HEALTH | - | 50% (× luck): base max health **+100%**; else **−50%** | 75% | 0.5 |
| Crystal | GAIN %d CRYSTALS BUT LOSE 50% OF YOUR HEALTH | 50% of max health (as damage) | gain round(0.75 × C) crystals | 60% | 1 |
| Chance | LOSE 15% OF YOUR HEALTH FOR A 33% CHANCE TO GET A RANDOM PICKUP | 15% of max health (as damage) | 33% (× luck): one Common item | 100% | 1 |
| Gamble | COSTS %d CRYSTALS FOR A 33% CHANCE TO GET A RANDOM PICKUP | round(0.15 × C × n), n = this use's number | 33% (× luck): one Common item | 100% | 1 |
| Loot | GET A RANDOM PICKUP BUT YOUR BASE MAX HEALTH IS REDUCED BY 8% | 8% of base max health | one Common item | 100% | 1 |
| Gold | GET A RANDOM LEGENDARY PICKUP BUT YOUR BASE MAX HEALTH IS REDUCED BY 33% | 33% of base max health | one Legendary item (no relics, no consumables) | 100% | 0.33 |
| Glass | GET A RANDOM PICKUP | - | one Common item | 100% | 1 |
| Fuse | GET A RANDOM PICKUP | - | one Common item; short-lived (Fuse Totems blessing) | 100% | 1 |
| Greed | GET A RANDOM GREED PERK OR RELIC | - | a random Greed perk or relic, put straight into your inventory | 100% | 0.15 |
| Upgrade | COSTS CRYSTALS TO UPGRADE A SPECIFIC MOD OR PERK | see below | +1 level to an item you choose | 50% | 2.5 |
| Enhancement | COSTS %d CRYSTALS TO ENHANCE A RANDOM COMPATIBLE MOD OR PERK | round(0.6 × E) | adds a Random [enhancement](Enhancements.md) to a random item | 75% | 2.5 |
| Random | RANDOMIZE YOUR ENTIRE INVENTORY | - | replaces your mods and perks with random ones | 100% | 0.1 |
| Contract | COSTS %d CRYSTALS TO TAKE ON A RANDOM CHALLENGE ... MYSTERY CHEST | C | does nothing in the current game | 20% | 1 |
| XL | Get an extra chest but double the enemies rapidly spawn on the next island | - | XL level +1 | 75% | 1 |
| Reroll | COSTS %d CRYSTALS TO REROLL ALL SHOP PEDESTALS | see [Shop](Shop.md#rerolls) | rerolls the shop | 33% | 1 |

"Common item" and "Legendary item" are rolled with the normal [loot](Loot.md) rules. Common items use the Lesser pool: any pool, no luck upgrades, and a 10% chance to be an item you already own. Items spawn 5 m (500 units) in front of the totem.

### Details

- **Luck** ("× luck"): [Ring Of Luck](Ring_Of_Luck.md) multiplies the 50% and 33% chances by 1.75.
- **Health totem**: on success your base max health grows by your whole base max health (base + [Mango](Mango.md) + [Ring Of Tankiness](Ring_Of_Tankiness.md)); on failure it shrinks by half of that. See [Health](Health.md).
- **Crystal totem**: the price is health, not crystals: you take damage equal to 50% of your max health, then get `round(0.75 × C)` crystals (273 at island 7). You need enough health.
- **Gamble totem**: every try costs crystals, and each try costs 0.15 × C more than the last: 0.15 × C for the first, 0.3 × C for the second, and so on. The first try was checked in a real run: 144 crystals on island 27.
- Costs at the four shops of the first loop (no Ultra Chaos):

| Island | Crystal totem gives | Gamble, 1st try | Enhancement |
|---|---|---|---|
| 6 | 259 | 52 | 518 |
| 13 | 375 | 75 | 750 |
| 20 | 527 | 105 | 1,054 |
| 27 | 719 | 144 | 1,438 |

- **Upgrade totem**: you pick a mod or perk in the inventory screen ("UPGRADE TO LEVEL %d FOR %d CRYSTALS"). Cost = `P + round(P × level / 8)`, where `P` is the shop price of that item's rarity and `level` its current level. You get one level. A level 1 Common item costs 388 crystals at the first shop.
- **Enhancement totem**: picks a random item that can still take an enhancement, looking at weapon mods first, then ability mods, then melee mods, then perks. It adds a "Random" enhancement (see [Enhancements](Enhancements.md#random-enhancement)). [Valued Customer](Valued_Customer.md) also triggers here (the only totem where it does).
- **Greed totem**: if you have room for both a perk and a relic, 50/50 which; otherwise whichever fits ("YOU DON'T HAVE SPACE IN YOUR INVENTORY FOR ANOTHER PERK OR RELIC!"). The item is chosen from all Greed perks or relics. See [Rarity](Rarity.md#greed).
- **Random totem**: every weapon mod, ability mod, melee mod and perk you own is replaced by a random non-Greed item of the same kind, keeping its level (read partly). Not the same as the lobby [Randomizer](Randomizer.md).
- **XL totem**: raises the XL level by 1. On the next island you get one extra reward chest per XL level, and many more enemies spawn (see [Enemy Spawning](Enemy_Spawning.md)). XL totems appear next to the portals (see [Portals](Portals.md)).
- **Contract totem**: its cost is set (= C) but the interact code does nothing for it, and no code spawns it. It looks unused in this build.

## Where totems appear

When an island is set up:

| Island | Totem list | Chance to get totems |
|---|---|---|
| Normal island | Crystal, Loot, Gold, Glass, Greed, Chance, Gamble, Random | 10% |
| [Shop](Shop.md) island | Upgrade, Enhancement, Health, Crystal, Loot, Gold, Greed, Chance, Gamble, Random | 100% |
| Fuse Totems [blessing](Blessings.md) | Fuse only | 100% |

If totems spawn: 1 totem, with a 15% chance for 2, then a 5% chance to double that (so 1, 2 or 4). [Totem Enthusiast](Totem_Enthusiast.md) adds +1 per level for each player who has it. Each totem is picked by **weight** (table above) and placed in a 6 m circle.

- **Gold** totems can't appear before island 14.
- **Enhancement** totems are left out if nobody has an item that can take another enhancement.

Chance for each normal-island totem:

| Totem | Island 1-13 (no Gold) | Island 14+ |
|---|---|---|
| Crystal, Loot, Glass, Chance, Gamble | 19.0% each | 17.9% each |
| Gold | - | 5.9% |
| Greed | 2.9% | 2.7% |
| Random | 1.9% | 1.8% |

The Reroll Totem is always the first spot of a shop (see [Shop](Shop.md)). The lobby totems are placed in the [Lobby](Lobby.md).

## Explosion

After a **successful** use, the totem may explode and become unusable ("THIS TOTEM HAS EXPLODED AND CAN NO LONGER BE USED"):

- If the number of successful uses so far − 1 is at least the [Sturdy Totems](Sturdy_Totems.md) level, it rolls its explode chance.
- So with no Sturdy Totems, every successful use rolls; each Sturdy Totems level gives one guaranteed safe use.
- Failed rolls (Chance, Gamble, Health failure) never cause an explosion.
- Destroyed totems count toward the "Destroy 25 totems in a single run" challenge.

## Contracts

The game files list contract types (Time Trial, No Heals, Pacifist, Shielded Elite, Zombies, Clones, Chaos) with a progress and goal, but no game code uses them in this build.

## See also

- [Shop](Shop.md)
- [Loot](Loot.md)
- [Enhancements](Enhancements.md)
- [Keys](Keys.md)
- [Randomizer](Randomizer.md)

<details><summary>Sources</summary>

- Data: `data/totems.json` (`TotemType` = `ECrabTotemType`, `ChanceToExplode`, `SpawnWeight`; `Cost` is −1 in data and set in code).
- Constructor `0x140c92020` (hidden use counter `Totem+0x2D4` = 1); BeginPlay `0x140c92370`; cost update `0x140c951a0` (Key 3, Crystal `round(0.75 × C)`, Gamble `round(0.15 × C × n)`, Enhancement `round(0.6 × E)`, Contract `C`, Reroll see Shop). The code shows 1.5 / 0.3 / 1.2 because the x2 of the rounding is folded in.
- Interact `0x140c93250` (switch on type): Key `0x140c93556`, Health `0x140c9368f` (roll `0x140d16040` with Ring of Luck), Crystal `0x140c9371d`, Chance `0x140c93e6d`, Gamble `0x140c93e5b`, Loot `0x140c9376c` (−8%, pool Lesser), Gold `0x140c93803` (−33%, pool NoRelicsOrConsumables, Legendary), Greed `0x140c938a5`, Enhancement (Valued Customer perk 4 at `0x140c93d5b`), Random `0x140c93d99` → `0x140d093c0`, Contract `0x140c93db3` (no-op), XL `0x140c93dbc`, Reroll `0x140c93e25`. Drops via `0x140ce1b40` (owned bias 20). Counter +1 after use `0x140c9370a` / `0x140c93f18`.
- Explosion: `0x140c93f2b` / `0x140c95120` (Sturdy Totems perk 0x5c; `NumBuffs` = successful uses).
- Upgrade totem UI cost `0x140d3de50`; purchase `0x140cfd360`.
- Natural spawn `0x140ce70c0` (10% / 100%; count 1, +1 at 15%, ×2 at 5%; Totem Enthusiast perk 0x5b; Enhancement removal via `0x140d04790`).

</details>
