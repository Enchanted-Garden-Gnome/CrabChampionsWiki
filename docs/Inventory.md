# Inventory

Your inventory holds the items you collect in a run; each item type has its own number of slots, and picking up an item you already own levels it up instead of using a slot.

## Slots

Set at the start of every run:

| Type | Slots | With Locked Slots |
|---|---|---|
| [Weapon mods](Weapon_Mods.md) | 24 | 8, buy up to 24 |
| [Ability mods](Ability_Mods.md) | 12 | 8, buy up to 12 |
| [Melee mods](Melee_Mods.md) | 12 | 8, buy up to 12 |
| [Perks](Perks.md) | 24 | 8, buy up to 24 |
| [Relics](Relics.md) | 10 (fixed) | 10 |

Your [weapon](Weapons.md), [ability](Abilities.md) and [melee weapon](Melee_Weapons.md) are separate: picking up a new one replaces the old one.

## Buying slots (Locked Slots)

Slots can only be bought with the **Locked Slots** [difficulty modifier](Difficulty_Modifiers.md) ("Some inventory slots are locked and must be unlocked with crystals"). It sets all four slot counts to **8**.

- Click the next locked slot in the inventory screen ("UNLOCK SLOT"). Only the first locked slot of a row can be bought ("UNLOCK PREVIOUS LOCKED SLOTS FIRST!").
- Cost of slot number `k`: **`round(150 ^ (1 + 0.075 × (k − 8)))`** [crystals](Crystals.md). The cost does not depend on the island, so slots get cheap compared to other prices later in a run.

| Slot | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|
| Cost | 218 | 318 | 463 | 674 | 982 | 1,430 | 2,082 | 3,032 |
| **Slot** | **17** | **18** | **19** | **20** | **21** | **22** | **23** | **24** |
| Cost | 4,415 | 6,429 | 9,362 | 13,632 | 19,851 | 28,906 | 42,091 | 61,292 |

![Cost to unlock a locked slot](img/economy_slot_costs.svg)

Ability and melee mods stop at slot 12 (1,673 crystals for all four). Buying all 16 extra weapon-mod slots costs 195,177 crystals.

## Picking up items

When you pick up an item:

- **New item**: it needs a free slot of its type. If there is none: "CAN'T PICK UP- NO MORE INVENTORY SPACE! BUY A LOCKED SLOT OR DROP AND SALVAGE A ... TO MAKE SPACE".
- **Item you already own**: its level goes up by the pickup's level (usually +1). This needs no free slot.
- **Maximum level is 255.** An item already at 255 can't level further.
- **Maxed items**: an item whose value is capped at 100% (for example a chance) and is already there can't be picked up again ("THIS MOD IS MAXED OUT" / "THIS PERK IS MAXED OUT"). Such items also stop appearing in [loot](Loot.md).
- **Relics**: you can't hold the same relic twice ("YOU ALREADY HAVE THIS RELIC") and you can hold at most 10. Relics have no levels.
- **Weapons, abilities, melee weapons** must be unlocked ("YOU HAVE NOT UNLOCKED THIS WEAPON YET").
- **[Armor](Armor.md)** can't be picked up when your armor plates are full.
- **Consumables** are used at once: Armor adds 2 armor plates, a [Crystal Bundle](Crystal_Bundle.md) adds its crystals, [keys](Keys.md) add keys.

The level is what makes an item stronger: see the per-level tables on each item page. The game also pushes you toward levelling up (see [owned-item bias](Loot.md#owned-item-bias-levelling-up)).

## Dropping items

Select an item in the inventory and press **DROP**. It is removed and lands in front of you as a pickup that keeps its level and [enhancements](Enhancements.md). You (or a teammate) can then pick it up or [salvage](Salvaging.md) it.

You can't drop:

- Greed items ("CAN'T DROP GREED LOOT!", see [Rarity](Rarity.md#greed)).
- Anything while you have [Hoarder Backpack](Hoarder_Backpack.md).
- The mod that comes with your weapon or melee weapon ("THIS MOD IS TIED TO YOUR WEAPON!").

You can also drop [crystals](Crystals.md): they appear as a Crystal Bundle (to give them to a teammate).

## Other inventory actions

- **Upgrade Totem**: pick an item to level up for crystals (see [Totems](Totems.md)).
- **Anvil**: pick an item to enhance (see [Enhancements](Enhancements.md)).
- Items that care about slots: [Minimalist](Minimalist.md) (empty slots), [Collector](Collector.md) (number of items).

## See also

- [Loot](Loot.md)
- [Salvaging](Salvaging.md)
- [Enhancements](Enhancements.md)
- [Difficulty Modifiers](Difficulty_Modifiers.md)
- [Relics](Relics.md)

<details><summary>Sources</summary>

- Slot defaults 24/12/12/24: `0x140d0b800` (PS reset). Locked Slots: `0x140d0a6c0` (all four = 8). Slot counts are bytes (`NumWeaponModSlots` etc.), levels are bytes (max 255).
- Slot cost: inventory UI `0x140d421e0` (slot index starts at 1, `150^(1 + 0.075 (k − 8))` at `0x140d422c5`); buy `0x140d0ae70` (server trusts the client's cost).
- Pick up: `0x140cf82a0`; CanPickUp weapon mod / ability mod / melee mod / perk `0x140d04bf0` / `0x140d049c0` / `0x140d04a60` / `0x140d04b00` (owned: `bLimited` items not maxed `0x140d06020`, else level < 255; new: free slot); relic cap `0x140d05c20` (< 10); add weapon mod `0x140d02c10`.
- Drop: `0x140cfca60`; "CAN'T DROP GREED LOOT!" check in the inventory UI `0x140d3f9a0`.

</details>
