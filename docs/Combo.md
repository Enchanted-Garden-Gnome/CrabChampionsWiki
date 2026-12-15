# Combo

The combo is a multiplier (x1 to x5, or x8 with [Combo Ring](Combo_Ring.md)) that grows as you eliminate enemies and is lost when you get hit without armor. On its own it does nothing; perks such as [Damage Combo](Damage_Combo.md) and [Crystal Combo](Crystal_Combo.md) use it.

## How it builds

Each player has a **combo counter** (eliminations since the last reset) and a **combo** value (starts at 1). Every elimination you get adds 1 to the counter. When the counter reaches a threshold, the combo goes up one step:

| Eliminations in a row | Combo |
|---|---|
| 0 | x1 |
| 25 | x2 |
| 75 | x3 |
| 200 | x4 |
| 400 | x5 |
| 700 | x6 (only with [Combo Ring](Combo_Ring.md)) |
| 1100 | x7 (Combo Ring) |
| 1600 | x8 (Combo Ring) |

The combo can rise at most one step per elimination. Every enemy kill counts as 1, however big the enemy.

## How it is lost

The combo **does not decay over time** and is **kept between islands**. It resets to x1 (counter 0) only when:

- you take a hit that loses **health** while you have **no armor plates**, and the hit is **Radial, Melee or Hazard** damage (normal enemy bullets, explosions, slams, ground hazards, [fall damage](Health.md#fall-damage), the [out-of-bounds](Health.md#out-of-bounds) hit); or
- a new run starts.

It is **not** lost when:

- an [armor plate](Health.md#armor-plates) takes the hit (including the hit that breaks the plate),
- the hit is [blocked](Health.md#blocking) (dash parry or block chance),
- the damage is Lesser, Ability, Knockback, DOT, or Ice/Fire/Lightning/Arcane (for example burning or freezing),
- the damage is Unblockable.

So [Armor](Armor.md) "protects combo": as long as you have a plate, no hit can reset it.

## What uses the combo

| Item | Effect |
|---|---|
| [Damage Combo](Damage_Combo.md) | Adds 15% per level x combo to the global [damage multiplier](Damage.md#4-damage-bonuses-of-the-attacker). At x5 combo and level 1: +75%. |
| [Crystal Combo](Crystal_Combo.md) | Adds 15% per level x combo to the [crystal](Crystals.md) drop multiplier. |
| [Combo Ring](Combo_Ring.md) | Unlocks combo x6 to x8. |

The combo and counter are saved in the run's auto-save, so they also survive a Continue Run.

## See also

- [Damage](Damage.md)
- [Health](Health.md)
- [Crystals](Crystals.md)
- [Stats](Stats.md)

<details><summary>Sources</summary>

- Combo counter and level: `ACrabPS::OnElimination` `0x140d08560` (thresholds 25 / 75 / 200 / 400, with Combo Ring (relic 22) also 700 / 1100 / 1600; one step per elimination). Reset: `ACrabPS::ResetCombo` `0x140d0a680`; new run `0x140d0b800` (combo 1).
- Reset trigger: player on-damaged `0x140cf9760`: damage > 0, type Radial (1), Melee (3) or Hazard (11) (Unblockable 12 skips the reset), hit type not Armor break, armor plates after the hit <= 0.
- Users: global damage multiplier `0x140d055f0` (Damage Combo, perk 15), crystal multiplier `0x140d050a0` (Crystal Combo, perk 53).
- Auto-save restore: `0x140d0a870`.

</details>
