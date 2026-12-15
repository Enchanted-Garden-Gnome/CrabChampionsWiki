# Health

Every character (you, enemies, the [Target Dummy](Target_Dummy.md)) has **health**, **max health** and up to 6 **armor plates**. This page explains how armor, blocking, healing and the "last chance" protections work for players and enemies.

## Health and max health

| | Player | Enemies |
|---|---|---|
| Base max health | 250; your real max health also depends on max-health items, see [Crab](Crab.md#max-health) | from the enemy's data (e.g. [Crab](Crab_Enemy.md) 15, [Grub](Grub.md) 75, elites 700-900), then [Enemy Scaling](Enemy_Scaling.md) |
| Max health limits | between 1 and 1 000 000 000 000 | same |
| Starting armor plates | 0 | from data (e.g. [Hammer Crab](Hammer_Crab.md) 2, [Giant Ant](Giant_Ant.md) 3) |

If max health drops below current health, health is lowered to match.

## Armor plates

A character can hold at most **6 armor plates**. Only the front plate has "plate health":

| | Plate health |
|---|---|
| Player | **100 x (1 + [Tempered](Tempered.md))** (Tempered: +100% per level) |
| Enemy | **15% of max health** |

When a hit lands on a character that has a plate (and the hit is not Unblockable or armor piercing):

1. The plate loses the hit's damage.
2. If the plate still has health left, **health is not touched**. Hit type *Armor*.
3. If the plate reaches 0, the plate is **lost** and the rest of the hit is **thrown away**. Hit type *Armor break*. The next plate starts with full plate health.

So **no single hit can go through a plate to your health**, however big it is. Small hits can chip a plate over several hits ([Armor](Armor.md) says "block one hit each", which is true for any hit of 100+ damage).

Other armor rules:

- [Full Metal Jacket](Full_Metal_Jacket.md) and *Unblockable* hits skip plates completely.
- **Players**: while you have a plate, incoming [status effect](Status_Effects.md) stacks are **halved**, and losing health does not reset your [combo](Combo.md). When a plate breaks, **all debuff stacks on you are cleared**.
- **Enemies**: breaking an enemy plate triggers [Explosive Armor](Explosive_Armor.md) (Radial hit of 60 x level damage, 2500 knockback), [Poisonous Armor](Poisonous_Armor.md) (poison stacks) and [Flammable Armor](Flammable_Armor.md) (fire stacks), all within **25 m** (2500 units) of the enemy.
- [Ring Of Reinforcement](Ring_Of_Reinforcement.md) gives 2 extra plates every time you gain armor. [Power Armor](Power_Armor.md) gives damage per plate.
- Ways to get plates: [Armor](Armor.md) pickups, [Ring Of Armor](Ring_Of_Armor.md), [Ring Of Regenerating Armor](Ring_Of_Regenerating_Armor.md), [Ethereal Armor](Ethereal_Armor.md), [Nourishing Salvage](Nourishing_Salvage.md). Enemies can also get plates from the *Armored* [enemy buff](Enemy_Buffs.md).

## Blocking

Players can **block** a hit completely. A blocked hit does nothing at all (no damage, no stacks, no knockback). *Unblockable* hits can't be blocked.

**Dash parry**: during the first **0.3 s** of a [dash](Movement.md#dashing), every hostile hit that has damage is blocked. Hits that only carry stacks (0 damage, for example burning or freezing ground) still land.

**Block chance**: every hit that is not parried rolls a block chance:

```
block chance = Bulletproof + Survivor + Ring Of Deflection (25)
               x2 with Ring Of Confidence, if the attacker is an enemy within 25 m (2500 units)
               then capped at 75%
```

[Bulletproof](Bulletproof.md) and [Survivor](Survivor.md) are hyperbolic (each level adds less than the one before). See [Ring Of Deflection](Ring_Of_Deflection.md), [Ring Of Confidence](Ring_Of_Confidence.md).

When something is blocked (parry or block chance), the block effect plays at most once per 0.5 s, and [Ring Of Parrying](Ring_Of_Parrying.md) heals (also at most once per 0.5 s).

## Protection from dying

Players have two safety nets. Enemies have neither.

| Protection | Rule |
|---|---|
| **One-shot protection** | If a hit would kill you while you were at **85% health or more** (and your max health is at least 10), you survive at **15% of max health**. Works every time. |
| **Death protection** | Otherwise, the first killing hit leaves you at **1 health**. Works once per life. Your crab keeps the same body between islands (checked in a real run of 30 islands), so that is normally once per run. Only a new body resets it, for example after being revived or respawning in [multiplayer](Multiplayer.md). [Grave Dodger](Grave_Dodger.md) heals when it triggers. |

Both are switched off by the *One Hit* [challenge modifier](Challenge_Modifiers.md). Death protection is also switched off by the *No Safety Net* [difficulty modifier](Difficulty_Modifiers.md) and on [Holdout](Holdout.md) islands. One-shot protection is checked first.

When a character dies its health is set to 0. Some enemies (e.g. slugs, [Pufferfish](Pufferfish.md), [Limpet](Limpet.md)) wait a random 0.025-0.25 s before they actually die.

## Healing

**Players** heal through one function:

```
heal = amount x (1 + Amber Resin)        (Amber Resin: +40% per level)
health = min(health + heal, max health)
```

- The *No Healing* [challenge modifier](Challenge_Modifiers.md) blocks all healing while the island is running.
- The *Slow Recovery* [difficulty modifier](Difficulty_Modifiers.md) (not on [Shop](Shop.md) islands): heals go into a **pending** pool (at most your max health) instead. While the island runs the pool heals **0.5% of max health every 0.1 s** (5% per second); when the island is cleared the rest is healed at once.
- Enemies heal directly ([Amber Resin](Amber_Resin.md) does not apply).

Healing sources (see their pages for amounts):

| Source | Notes |
|---|---|
| [Regenerator](Regenerator.md) | 1.25 x level every 0.25 s (5 HP/s per level) for the first 45 s of each island (not shops) |
| [Endurance](Endurance.md) | 250 x level at the start of each island |
| [Grim Reaper](Grim_Reaper.md), [Vampire](Vampire.md) | on eliminations; larger enemies heal more |
| [Health Shot](Health_Shot.md) | when damaging enemies |
| [Grave Dodger](Grave_Dodger.md) | when death protection triggers |
| [Ring Of Parrying](Ring_Of_Parrying.md) | on parries and blocks |
| Health rocks | a healing area: 4 health every 0.25 s within 10 m for 5 s; max health rocks give 1 max health every 0.33 s for 4 s (see [Destructibles](Destructibles.md)) |
| Health pickups | e.g. from [Scavenger](Scavenger.md) |

## What happens when a player is hit

After a hit that dealt damage (in order):

1. If you were frozen, the freeze breaks (not for Knockback-type damage).
2. The damage is added to your "damage taken" stat.
3. If the hit was Radial, Melee or Hazard, you have **no armor plates**, and the hit did not just break a plate: your [combo](Combo.md) resets.
4. If health was lost and the hit was more than 5% of your max health: [Silver Lining](Silver_Lining.md) adds damage.
5. [Shockwave](Shockwave.md): a Lesser hit of 150 x level with 2500 knockback to enemies within 200 m (unless you died).
6. Crystal and max-health losses: [Bribe](Bribe.md), [Double Edged Sword](Double_Edged_Sword.md), [Damage Seeker](Damage_Seeker.md).
7. *Eternal Punishment* [difficulty modifier](Difficulty_Modifiers.md): with no armor plates, each hit permanently removes 0.5% of your base max health.

Steps 3-7 only happen for Radial, Melee, Hazard and Unblockable hits (Unblockable hits skip step 3). Lesser, Ability, Knockback, DOT and element damage skip them.

Enemies flinch (hit reaction) when one hit deals more than 10% of their max health, at most once per 0.1 s.

## Fall damage

There is **no fall damage** unless you have [Leap Of Faith](Leap_Of_Faith.md). With it, landing at more than **45 m/s** (4500 units/s) downward, which means falling about 17 m or more, deals:

```
fall damage = (1 - 0.9^level) x max health      (Hazard damage)
```

It only happens while an island is running, more than 3 s after it started, not on [Parkour](Parkour.md) islands or Crab Island, and not while your melee slam animation is playing ([Hammer](Hammer.md), [Pickaxe](Pickaxe.md)). Being Hazard damage, it can be parried or blocked and is stopped by an armor plate.

## Out of bounds

Leaving the island's bounds (see [Movement](Movement.md#falling-and-out-of-bounds)) teleports you back to a spawn point. While the island is running and more than 2 s after it started, you also take a Hazard hit of **10% of your max health (at least 10)** and then get **3 s** of invulnerability. On [Parkour](Parkour.md) islands you are put back at your checkpoint with no damage.

## Revival

In [multiplayer](Multiplayer.md#revival) an eliminated player can be revived by teammates. A revived player comes back with **25%** of max health and **3 s** of invulnerability.

## See also

- [Damage](Damage.md)
- [Status Effects](Status_Effects.md)
- [Crab](Crab.md)
- [Armor](Armor.md)
- [Enemy Buffs](Enemy_Buffs.md), [Enemy Scaling](Enemy_Scaling.md)
- [Difficulty Modifiers](Difficulty_Modifiers.md), [Challenge Modifiers](Challenge_Modifiers.md)

<details><summary>Sources</summary>

- Health component `UCrabHC`: `BaseMaxHealth`, `BaseArmorPlates`, `bCanBeEliminated`, `bHasOneShotProtection`, `bHasDeathProtection`, `FCrabHealthInfo` (plates 0xFC, plate health 0x100, health 0x108, max 0x10C, previous health 0x110). Player data: both protections true; enemies: false. Max plates HC+0xBC = 6.
- Take damage `0x140c77df0`: plates (absorb, overflow lost, `0x140c783c0` refresh, player clears stacks via `0x140c9b250`); one-shot protection (previous health >= 0.85 x max, max >= 10, no challenge 1 -> 15%); death protection (flag HC+0xFB, never reset; not with difficulty modifier 6, challenge 1, island type 16 Holdout -> 1 HP, owner vfunc 0x920 = Grave Dodger). Previous health is refreshed after every change in `0x140c78300`.
- Plate health: player vfunc 0x938 `0x140cf62b0` = 100 x (1 + Tempered); default 15% of max health (`0x140c988d0`).
- Blocking: `0x140cf93b0` (dash parry needs Damage > 0), block chance `0x140d046c0` (Ring of Confidence x2 then `minss 75`), blocked-hit handler `0x140cf7e60` (0.5 s cooldown, Ring of Parrying heal `0x140cd19b0`).
- Healing: player heal `0x140cf6ae0` (Amber Resin, No Healing), Slow Recovery `0x140cf2c70` / `0x140d00a10`, regen tick `0x140c78620`, Regenerator 45 s stop `0x140cce5b0`.
- Player on-damaged `0x140cf9760`: freeze break, damage taken, combo reset `0x140d0a680` (types 1, 3, 11; not on Armor break; plates <= 0), Silver Lining (hit type Health, > 5% max), Shockwave (Lesser, radius 20000, knockback 2500), Bribe / Double Edged Sword / Damage Seeker, Eternal Punishment.
- Fall damage: player Landed `0x140cf6eb0` (vertical speed < -4500, Leap Of Faith, MeleeDA `SlamMontage` not playing via `0x140c989d0`, match state 3, `CurrentTime - CurrentIslandStartTime > 3`, island type not Parkour 8 / CrabIsland 13) -> `0x140cfc940`.
- Out of bounds: `0x140cff780` (time since island start > 2, damage max(0.1 x max health, 10), type Hazard, no causer; invulnerability `0x140cff230` = 3 s).
- Protections in a real run: a test ended at 0 health, but it had switched off `bCanBeEliminated` (HC+0xF8). That flag makes `0x140c7804f` skip both protections, so the test neither confirms nor contradicts them. The body (pawn address) was the same on all 30 islands.
- Revive: `0x140ccd920` (25% max health, `0x140cff230`).

</details>
