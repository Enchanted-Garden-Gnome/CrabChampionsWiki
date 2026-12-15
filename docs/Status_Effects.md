# Status Effects

Status effects (debuffs) are **stacks** that hits put on a character: Ice, Fire, Lightning, Poison and Arcane. Each kind turns its stacks into damage or another effect in its own way. They work the same on enemies and players, but players get far fewer stacks.

## How stacks are added

A hit carries debuff stacks (from [Fire Shot](Fire_Shot.md), [Ice Claws](Ice_Claws.md), storms, strikes, enemy attacks...). On the way to the target the number changes in this order:

**Your hits on enemies**

1. **Enemy damage reduction**: an enemy that takes reduced damage also takes fewer stacks (see [Damage](Damage.md#enemy-damage-reduction)).
2. **Element strength**: stacks x the strength of that element, rounded (see [Element strength](#element-strength)).

**Enemy hits on you**

1. Halved (rounded) while you have at least one [armor plate](Health.md#armor-plates).
2. [Ring Of Protection](Ring_Of_Protection.md): x0.25 (rounded).
3. x the enemy's damage multiplier from [Enemy Scaling](Enemy_Scaling.md) (not for Hazard hits).

**Then, for every target**

1. x the target's **stack multiplier**, rounded down: players **x0.25**, enemies and bosses **x1** ([Elite Landmine Limpet](Elite_Landmine_Limpet.md) x0.5).
2. **Limit**: Fire, Lightning and Arcane stop at the target's stack limit: players **50**, enemies 999 999 999 (no real limit). Poison has its own limit (see [Poison](#poison)). Ice has **no limit**.

The hit that **eliminates** a character does not add stacks.

All ticking effects run on one timer per character: **every 0.15 s**. Some effects only run on some ticks of a repeating 7-tick (1.05 s) cycle.

### Element strength

Your element perks and relics multiply the **stacks** your hits apply (not the damage):

| Element | Stack multiplier | Turned off by |
|---|---|---|
| Ice | 1 + [Ice Cold](Ice_Cold.md) (0.25 per level) + [Ice Ring](Ice_Ring.md) (2.5) | [Fire Ring](Fire_Ring.md) (your ice stacks become 0) |
| Fire | 1 + [Firestarter](Firestarter.md) (0.25 per level) + [Fire Ring](Fire_Ring.md) (2.5) | [Ice Ring](Ice_Ring.md) |
| Lightning | 1 + [High Voltage](High_Voltage.md) (0.25 per level) + [Lightning Ring](Lightning_Ring.md) (2.5) | [Poison Ring](Poison_Ring.md) |
| Poison | 1 + [Poison Ring](Poison_Ring.md) (2.5) | [Lightning Ring](Lightning_Ring.md) |
| Arcane | 1 + [Potent Magic](Potent_Magic.md) (0.25 per level) + [Arcane Ring](Arcane_Ring.md) (2.5) | nothing |

[Toxic](Toxic.md) does not add poison strength; it raises the poison limit.

The damage that status effects deal later (fire ticks, chain lightning, arcane bursts, ice shatter) is **also** multiplied by your normal [damage bonuses](Damage.md#4-damage-bonuses-of-the-attacker) when it lands, because it is a hit caused by you. It can't crit.

## Ice

| Rule | Enemies | Players |
|---|---|---|
| Stack limit | none | none |
| Freeze length | **1.5 s** | **1 s** |
| Wait before the next freeze | none | **5 s** |
| Damage | when the freeze ends: Ice damage = **all ice stacks collected** | same |

- The first ice stack starts a freeze; the freeze time counts from that stack. More ice hits during the freeze add stacks. When the freeze time has passed (checked on the 0.15 s tick), all ice stacks are removed and the character **shatters**: it takes Ice damage equal to the number of stacks.
- Only ice applied by a **player** shatters for damage. Enemy ice on you just freezes you.
- A frozen character cannot move or shoot, its animation stops, and its AI (or your controls) are switched off.
- Characters **immune to ice** (all [elite enemies](Elite_Enemies.md) and [bosses](Bosses.md)) and players with [Ring Of Protection](Ring_Of_Protection.md) are **not frozen**, but stacks still build up and still shatter for damage.
- Players: new ice is ignored for 5 s after a freeze started. A frozen player is **unfrozen at once** by any hit with damage (except Knockback-type damage).
- [Icebreaker](Icebreaker.md): the shatter hit is also dealt to everyone within 20 m (2000 units) of the frozen enemy, with normal [explosion falloff](Explosions.md#falloff).
- A knocked-back enemy that is frozen stays "knocked back" when it lands, so it can still take [knockback damage](Knockback.md#knockback-damage) later.
- Enemies that have not finished spawning ignore ice.
- Freezing an enemy **cancels its attack**. After it thaws it waits 2 s before attacking again (1 s with the Ultra Chaos [difficulty modifier](Difficulty_Modifiers.md)).

## Fire

| Rule | Value |
|---|---|
| Damage | every 0.15 s: **0.2 x fire stacks** Fire damage (= 1.33 x stacks per second) |
| Decay | after each tick: if 0.97 x stacks > 50, stacks = round(0.97 x stacks); otherwise stacks - 1 |
| Limit | the target's stack limit |

- Fire that a character put on itself deals Hazard damage instead of Fire damage.
- Big stacks fall by 3% per tick until about 51, then lose 1 stack per tick (6.7 per second).
- When a character is newly ignited, a player with [Hot Steam](Hot_Steam.md) deals an extra Fire hit of 300 x level.

![Fire stacks over time (no new stacks)](img/combat_fire_stacks_over_time.svg)

## Lightning

| Rule | Value |
|---|---|
| When | 2 times per 1.05 s (ticks 3 and 6 of the 7-tick cycle: gaps of 0.45 s and 0.6 s) |
| Damage | Lightning damage = **all lightning stacks**, to up to **2 other** enemies within **25 m** (2500 units) |
| After a chain | stacks are halved; if half is 10 or less they drop to 0 |
| Shock | when newly charged, the character is stopped in place once, at most once per 1 s |
| Limit | the target's stack limit |

- The enemy carrying the stacks does **not** take the lightning damage itself; it "chains" it to its neighbours. Each target gets the full stack count as damage (only if above 1).
- Against a target standing **in water**, chain damage is **x4**.
- If no other enemy is in range, the stacks **stay** (they do not decay) until one comes close.
- Lightning only chains between non-player characters. On a player, lightning never chains; it just halves on every chain tick and causes the shock stop ([Ring Of Protection](Ring_Of_Protection.md) prevents the stop).
- Which 2 enemies are chosen is the order the game finds them in, not necessarily the nearest (unverified).

## Poison

| Rule | Value |
|---|---|
| Effect | the poisoned character takes **+1% damage per stack** from every hit (not Unblockable hits) |
| Decay | same as fire: 3% per 0.15 s above 50 stacks, then -1 per tick |
| Limit | **200** by default (players too). When a player poisons a character, its limit becomes 250 x (1 + [Toxic](Toxic.md) + [Poison Ring](Poison_Ring.md)) if that is higher. The limit never goes back down. |

- 100 poison stacks = every hit deals double damage to that character, including fire, lightning and arcane damage.
- Poison deals no damage by itself.
- [Lingering Fumes](Lingering_Fumes.md) spreads 25% of the stacks when the poisoned enemy dies.

## Arcane

| Rule | Value |
|---|---|
| When | once per 1.05 s (tick 1 of the 7-tick cycle) |
| Damage | Arcane damage = **all arcane stacks** |
| Decay | after each burst: if 0.85 x stacks > 4, stacks = round(0.85 x stacks); otherwise 0 |
| Limit | the target's stack limit |

So 100 arcane stacks deal 100, 85, 72, 61... damage, about 640 in total over ~22 s.

## Damage-over-time pool

Not a visible debuff, but it ticks the same way. Hits with the *DOT* tag ([Time Shot](Time_Shot.md), [Time Bolt](Time_Bolt.md), [Time Claws](Time_Claws.md), [Time Explosion](Time_Explosion.md)...) deal only 5% at once; the other 95% goes into the target's pool. [Time Ring](Time_Ring.md) multiplies that 95% by **2.5**, so a time hit deals 0.05 + 0.95 x 2.5 = **2.425x** in total (the ring's text says +250%; the code gives +150% on the pooled part). Measured in a real run with the same 1000-damage hit: 1,111 damage without the ring, 2,692 with it.

- Every 0.15 s the pool deals **7.5% of what is left, at least 1**, as DOT-type damage from the last DOT causer.
- About half the pool is gone after 1.35 s. A pool of 100 is empty after 6 s, a pool of 950 (a 1000-damage time hit) after about 10 s.
- The pool stores the plain damage. Each tick gets your damage bonuses when it lands and can crit at 15% of your crit chance.

## Comparison

![Total base damage from one batch of stacks (no other hits)](img/combat_status_total_damage.svg)

Base totals for a single batch of stacks on an enemy, before any damage bonuses or poison:

| Stacks | Fire total (time to burn out) | Arcane total | Ice shatter |
|---|---|---|---|
| 10 | 11 (1.5 s) | 49 | 10 |
| 50 | 255 (7.5 s) | 319 | 50 |
| 100 | 580 (10.8 s) | 640 | 100 |
| 200 | 1252 (14.3 s) | 1320 | 200 |
| 500 | 3269 (18.9 s) | 3313 | 500 |

Lightning has no fixed total: each chain deals the full stack count to up to 2 enemies, then halves.

## Checked in a real run

These rules were tested in the game on a [Target Dummy](Target_Dummy.md), standing alone. One hit of 1 damage put 100 stacks on it, with a damage multiplier of 1.15. The totals include that first hit and were watched for 14 s.

| Effect | Predicted by this page | Measured |
|---|---|---|
| Fire | 1.15 x (1 + 580.4) = 668.61, in 73 hits | **668.61**, 73 hits |
| Arcane | 1.15 x (1 + 579) = 667.00, in 14 hits (13 bursts fit in 14 s) | **667.00**, 14 hits |
| Poison | only the first hit: 1.15 | **1.15** |
| Ice | 1.15 x (1 + 100) = 116.15 | **116.15** |
| Lightning | 0 to the enemy that carries it, with nobody to chain to | **0** (see below) |
| Time hit of 1000 (multiplier 1.11) | 1111.06, in 70 hits | **1111.06**, 70 hits |
| Time hit of 1000 with [Time Ring](Time_Ring.md) (1.11) | 2691.97, in 81 hits | **2691.97**, 81 hits |

The Lightning test started right after the Arcane test and showed 71.30 damage in 9 hits. That is exactly the first hit (1.15) plus the last 8 arcane bursts that were still running (12, 10, 9, 8, 7, 6, 5 and 4 stacks). So the lightning itself did nothing to a lone target. Chains to other enemies, the x4 in water and the effects on players were read in the code but not measured.

## Water and lava

While a character is **in water**:

- Ice, Fire and Poison stacks are removed every tick and new ones can't be applied.
- Exception: the biome's own water debuff. On [Volcanic](Volcanic.md) islands the "water" is lava, which allows Fire and applies Fire stacks itself:
  - Enemies: every 0.25 s, 2 Fire stacks as an Unblockable hit with 2000 knockback.
  - Players: every 0.1 s, round(15 x (1 + 0.05 x island number)) Fire stacks as a Hazard hit (then the normal player stack rules: x0.25, halved with armor, limit 50).
- Lightning chains deal x4 damage to targets in water.

## Clearing and changing stacks

- A player's armor plate breaking **clears all debuff stacks** on that player (see [Armor](Armor.md)).
- [Potent Claws](Potent_Claws.md) doubles existing stacks on enemies; [Prismatic Claws](Prismatic_Claws.md) applies all five.

## Status display

The health bar shows the current stack count of each element. The character glows by its "strongest" state: Frozen first, then Ignited, then Shocked, then Poisoned.

## See also

- [Damage](Damage.md)
- [Critical Hits](Critical_Hits.md)
- [Health](Health.md)
- [Explosions](Explosions.md) (storms, strikes and areas that apply stacks)
- [Elite Enemies](Elite_Enemies.md), [Bosses](Bosses.md)

<details><summary>Sources</summary>

- Apply stacks: `ACrabC::ApplyDebuffs` `0x140c97920`. Stacks x `DebuffStackMultiplier` (C+0x63C, truncated). Fire / Lightning / Arcane capped at `DebuffStackLimit` (C+0x640). Ice uncapped, blocked until `MinTimeBetweenFreezes` (C+0x6A0) after the freeze start (C+0x698). Poison cap in hidden C+0x6C8 (200 from the constructor `0x140c96d90`), raised by a player causer to RoundToInt(250 x (1 + Toxic (perk 49) + Poison Ring (relic 41))).
- Data: player `DebuffStackMultiplier` 0.25, `DebuffStackLimit` 50, `FreezeDuration` 1, `MinTimeBetweenFreezes` 5, `MinTimeBetweenShocks` 1; enemies 1 (Elite Landmine Limpet 0.5), 999999999, 1.5, 0, 1; `bIsImmuneToIce` on all elites and bosses.
- Element strength in the outgoing modifier `0x140d02fc0` (`0x140d03366`-`0x140d036cb`): Ice = 1 + Ice Cold (46) + Ice Ring (38), 0 with Fire Ring (39); Fire = 1 + Firestarter (47) + Fire Ring, 0 with Ice Ring; Lightning = 1 + High Voltage (48) + Lightning Ring (40), 0 with Poison Ring; Poison = 1 + Poison Ring, 0 with Lightning Ring; Arcane = 1 + Potent Magic (50) + Arcane Ring (42).
- Hits on players: `0x140cf93b0` (armor halving, Ring of Protection x0.25), then the enemy modifier `0x140c804b0`.
- Debuff tick `0x140c9c320` (0.15 s timer set in `0x140c97c60`; counter C+0x6E0 cycles 1..7): DOT pool max(7.5%, 1); fire 0.2 x stacks; fire/poison decay 0.97 above 50; lightning every 3rd tick, range 2500, max 2 targets (`0x140d1c010`), x4 in water, halve to 0 at <= 10; arcane on tick 1, decay 0.85 above 4.
- DOT pool fill: `0x140c99fd0` (5% / 95%, Time Ring relic 34 GetBuff = 2.5).
- Freeze / ignite / shock / poison state: `0x140c996b0`; shatter `0x140c9a230` (Icebreaker radius 2000). Freeze break on player hits: `0x140cf9760`.
- Armor break clears player stacks: `0x140c9b250` (from `0x140c77df0`).
- Lava: player `0x140d00a10` (every 0.1 s), enemy `0x140c89140` (every 0.25 s; stacks = RoundToInt(15 x 0.1) = 2).
- Rounding checked on every number above (poison limit, element strength, armor and Ring of Protection factors, decay, halving), in the game code.
- Real test runs: fire, ice, poison and arcane damage matched to the decimal.

</details>
