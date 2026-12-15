# Keys

Keys are the currency for permanent [unlocks](Unlocks.md): you find them in runs and spend them at the Key Totem in the lobby.

Unlike [crystals](Crystals.md), keys belong to your account and are kept between runs. You spend them at the **Key Totem** in the [Lobby](Lobby.md).

## Getting keys

Keys come from three [consumables](Consumables.md):

| Item | Rarity | Keys |
|---|---|---|
| [Key](Key.md) | Common | 1 |
| [Double Key](Double_Key.md) | Epic | 2 |
| [Quad Key](Quad_Key.md) | Legendary | 4 |

On **Prismatic** [difficulty](Difficulty.md) every key pickup gives **one extra key** ("Prismatic difficulty gave you an additional key!").

Key items only drop from the **Key chest** (see [Chests](Chests.md)):

- It is an extra reward on an **Elite island at the end of a biome** (the 7th island of the biome), during the first four [loops](Looping.md) (islands 1-112). The last biome of a loop ends with a boss instead, so that is 3 Key chests per loop (real run: islands 7, 14 and 21, with a single Key each time).
- It holds 1 item. Key chests always use the base luck 0.5, ignore [Lucky Lock](Lucky_Lock.md), and are never made Big or Gigantic. So: about **98.0%** Key, **1.87%** Double Key, **0.125%** Quad Key. [Streamer Loot](Streamer_Loot.md) can still upgrade it.

Keys can't be [salvaged](Salvaging.md). They can't appear in shops or other chests.

## Spending keys: the Key Totem

The Key Totem stands in the [Lobby](Lobby.md) ("DISPENSE KEYS TO UNLOCK NEW LOOT PERMANENTLY").

- Each use costs **3 keys** ("YOU NEED %d KEYS TO USE THIS!"; checked in the running game).
- Each player can use it **once per run** ("YOU CAN ONLY USE THIS ONCE PER RUN!").
- It gives you a pickup of something you haven't unlocked; taking it unlocks it permanently.

What it offers (read partly from the code):

- If you still have locked [weapons](Weapons.md), [abilities](Abilities.md) or [melee weapons](Melee_Weapons.md), there is a 75% chance it offers one of those.
- Otherwise it rolls a locked item of rarity **Legendary** (30%), else **Greed** (10% of the rest, so 7% overall), else **Epic** (63%). Luck can still raise an Epic to Legendary. Most locked items are Epic or Legendary (only 3 Common items need unlocking).

See [Unlocks](Unlocks.md) for what can be unlocked.

## Other uses

Items and chests can in principle be priced in keys (Common 2, Epic/Greed 5, Legendary 15), and a chest with a key cost shows "YOU NEED %d MORE KEYS TO OPEN THIS CHEST". No chest or shop in the current data uses keys.

## See also

- [Unlocks](Unlocks.md)
- [Lobby](Lobby.md)
- [Chests](Chests.md)
- [Consumables](Consumables.md)
- [Totems](Totems.md)

<details><summary>Sources</summary>

- Key consumable pickup `0x140cf82a0` (keys = RoundToInt(buff), +1 on Prismatic). Add keys `0x140d02920`. Keys stored in `PS.Keys` / save game.
- Key chest in reward spawning `0x140ce1cb0`: `0x140ce34af` (island type Elite, `GetLoopNumber < 4`, island-in-biome 7). Key chest pool and luck: loot roll `0x140d167b0` (`0x140d16bdf`, luck 0.5 / one roll for pool 18 at `0x140d17691`).
- Salvage refuses Key-type consumables: `0x140d20610`.
- Key Totem cost 3: `0x140c95206`; interact (keys −3) `0x140c93556`. Item choice `0x140ceaa40`: locked loadout first `0x140cec0e0` (75% roll `0x140cec25f`), then rarity 30% Legendary / 10% Greed / else Epic (`0x140ceab37`), rolled with pool EpicChest and owned bias 0 (`0x140ceabcb`).

</details>
