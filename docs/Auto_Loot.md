# Auto Loot

Auto Loot is a key (default **L**) that opens and empties your reward chests for you, taking or salvaging one item from each.

It works through your reward [chests](Chests.md) and, for every chest, takes one item or [salvages](Salvaging.md) one for [crystals](Crystals.md), using fixed rules. See [Controls](Controls.md) for the key. The rules below come from the code and were checked in game.

## What it does

When you press the key, the game collects all your chests on the island and works through them one by one on a short timer (one step every 0.05 s). For each chest:

1. The chest is opened. All its items appear at once (by hand they appear 0.125 s apart).
2. It **takes the rarest item that fits**, trying Legendary, then Epic, then Common items:
   - "Fits" means you have a free slot for it, or you already own it (then it levels up). See [Inventory](Inventory.md).
   - Fitting beats rarity: a fitting Common item is taken over a Legendary that has no room.
   - On equal rarity, the first item of the chest wins.
   - An owned item already at level 255 does **not** count as fitting.
   - Relics: you can hold at most 10, and an owned relic can't be taken again.
3. **Greed items** come last. A Greed item you don't own yet is never taken. A Greed mod or perk you **already own** (and can still level) is taken only if no Legendary, Epic or Common item fits.
4. If **nothing fits**, it **salvages** one item: the rarest first (Legendary, Epic, Common), Greed items last.

## Which chests

- It loots every **reward chest** you own.
- It **skips Secret Chests**.
- **Chests with a price** (for example the Spiked chest): skipped if you can't pay, but if you **can** afford one, Auto Loot **pays and opens it**. Watch out for the Spiked chest, which costs 25% of your base max health.
- It never touches loose items on the ground or shop items.

## Special cases

- With [Faulty Chests](Faulty_Chests.md), items that stay behind are looted again: it repeats until the chest is empty.
- [Big and Gigantic](Chests.md#big-and-gigantic-chests) chests are handled the same way.
- Taking or salvaging the reward chest's item makes the [portals](Portals.md) appear, exactly like doing it by hand.

## See also

- [Chests](Chests.md)
- [Loot](Loot.md)
- [Inventory](Inventory.md)
- [Salvaging](Salvaging.md)
- [Rarity](Rarity.md)

<details><summary>Sources</summary>

- Server entry `ServerAutoLoot_Implementation` `0x140cfc2a0` (collects chests the player can interact with, using the chest's can-interact check, which covers owner and cost).
- Step `0x140cf38b0` (0.05 s timer): opens the chest with instant spawning (`0x140c8dda0`), then sorts its pickups by rarity (DA+0x62) into lists Legendary / Epic / Common / owned-Greed / other-Greed (`0x140cf3a65`..`0x140cf3c94`; owned-Greed = HasWeaponMod/AbilityMod/MeleeMod/Perk and CanPickUp). Pick attempts `0x140cf4200` on the first four lists in that order (`0x140cf3e83`); salvage attempts `0x140cf4370` on all five (`0x140cf3eb7`), using CanSalvage `0x140d20610`.
- Chest opened by hand spawns items one by one: `0x140c8ddc0` (0.125 s).

</details>
