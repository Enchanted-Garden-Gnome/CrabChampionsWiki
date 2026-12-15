# Damage

Every hit is one **damage packet** that goes from the attacker to the target and is changed step by step: falloff, the target's defences, the attacker's damage bonuses, [critical hits](Critical_Hits.md), armor and finally health. This page walks through those steps in order, with the exact numbers from the game code.

## The damage packet

Every hit (a bullet, an explosion, a claw swipe, a fire tick, a fall) carries:

| Part | Meaning |
|---|---|
| Target | Who is hit. |
| Damage | The damage number. It changes as it goes through the steps below. |
| Damage type | Decides which rules apply (see [Damage types](#damage-types)). |
| Tags | Extra flags: critical hit, damage over time, armor piercing and so on (see [Damage tags](#damage-tags)). |
| Debuffs | [Status effect](Status_Effects.md) stacks the hit applies: Ice, Fire, Lightning, Poison, Arcane. |
| Hit point | Where the hit happened. Used for the knockback direction and for "near" / "far" perks. |
| Knockback | How hard the target is pushed (see [Knockback](Knockback.md)). |
| Causer | The character who caused the hit. It can be "no one" (for example a fall). |

A hit does nothing unless it has damage above 0 **or** at least one debuff stack above 0.

## Damage types

| # | Type | Used for | Special rules |
|---|---|---|---|
| 1 | Radial | Gun shots and most explosions from [weapons](Weapons.md); many enemy explosions. | Counts for the 0.15 s player hit cooldown. Can reset your [combo](Combo.md). |
| 2 | Ability | [Abilities](Abilities.md) and some ability areas. | Counts for the hit cooldown. |
| 3 | Melee | [Melee](Melee.md) attacks (claws, bat...) and enemy slams and swipes. | No damage falloff in areas. Breaks the *Shielded* [enemy buff](Enemy_Buffs.md). Can reset your combo. |
| 4 | Lesser | Secondary effects: [Damage Aura](Damage_Aura.md), strikes, storms, beams, [Shockwave](Shockwave.md)... | Its crits are throttled (see [Critical Hits](Critical_Hits.md#lesser-hit-throttle)). Never resets your combo. |
| 5 | Knockback | Damage from landing hard after a knockback. | [Heavy Impact](Heavy_Impact.md) adds to it. Can trigger [Hard Landing](Hard_Landing.md). |
| 6 | DOT | Ticks of the damage-over-time pool ([Time Shot](Time_Shot.md) and similar). | Can crit, but at only 15% of your crit chance. |
| 7 | Ice | Ice shatter damage. | Never crits. |
| 8 | Fire | Fire ticks, [Hot Steam](Hot_Steam.md). | Never crits. |
| 9 | Lightning | Chain lightning. | Never crits. |
| 10 | Arcane | Arcane bursts. | Never crits. |
| 11 | Hazard | Enemy ground areas, strikes, explosive barrels, lava, fall damage. | Not scaled when it hits, because enemy strikes, zones and barrels already got the [enemy damage multiplier](Enemy_Scaling.md) when they were created. Your own damage bonuses don't apply. Against enemies it only works if a player caused it, and then often x5. |
| 12 | Unblockable | Instant kills, lava ticks on enemies, scripted damage. | Ignores island rules, invulnerability, dash and block, the hit cooldown, shields, armor plates and the poison bonus. |

The four element types (7-10) never crit and are not scaled by an enemy's damage multiplier.

## Damage tags

| Tag | Effect |
|---|---|
| Critical hit | Added when the hit crits. Plays the crit hitmarker. |
| DOT | 95% of the hit is not dealt now but put into a [damage-over-time pool](Status_Effects.md#damage-over-time-pool) on the target. [Time Ring](Time_Ring.md) multiplies that 95% by 2.5. |
| Health Shot / Money Shot | Marks hits from [Health Shot](Health_Shot.md) / [Money Shot](Money_Shot.md). |
| Endangering | The only way a hit can damage its own causer (self damage). |
| Armor and shield penetration | Skips armor plates and the *Shielded* enemy buff. [Full Metal Jacket](Full_Metal_Jacket.md) adds it to all your hits. |
| Upwards knockback | Knockback goes straight up instead of away from the hit. |

## Hit types (result of a hit)

After a hit is applied, the game reports one **hit type**. It picks the hitmarker sound and drives several perks.

| Hit type | When |
|---|---|
| Armor | An armor plate took the hit and did not break. |
| Armor break | The hit broke an armor plate. |
| Health | Health was lost. |
| Crit | Health was lost and the hit was a critical hit. |
| Elimination | The target died. |

## The steps, in order

### 1. The attacker builds the hit

The weapon, projectile, ability, melee attack or damage area fills in the base damage, type, debuffs and knockback. Base damage and the weapon-side multipliers (weapon mods such as [Damage Shot](Damage_Shot.md)) are explained on [Shooting](Shooting.md), [Projectiles](Projectiles.md), [Melee](Melee.md) and [Abilities](Abilities.md).

**Your own hits are worked out on your own machine.** Bullets, explosions and areas you cause find their targets on your PC, which sends the finished list to the server. The server accepts it as it is. Melee is the exception: the server finds melee targets itself (see [Melee](Melee.md#how-melee-hits-differ-from-gun-hits)).

**Area hits** (explosions, damage areas, strikes, melee) use one shared area function. It finds every target in the radius and:

- Scales the radius: x √(1 + [Magnify](Magnify.md)), and x2 with [AOE Ring](AOE_Ring.md). Only for hits you cause, and not for Hazard hits.
- Uses **explosion falloff** if the radius (before scaling) is above 199 units (2 m): full damage up to 1 m from the centre, then a straight drop to **25% damage at the edge** of the scaled radius. Knockback drops to 50%. Melee-type hits keep full damage. See [Explosions](Explosions.md#falloff).
- For your **small hits** (radius 199 or less, so normal bullet hits), uses **range falloff** instead: the hit loses up to 50% damage between your weapon's two falloff distances (most guns: 50 m and 250 m). The game blends on the squared distance between you and the hit. [Fast Shot](Fast_Shot.md) stretches both distances by √(1 + 1.5 x Fast Shot bonus). See [Shooting](Shooting.md#damage-falloff-with-distance).
- [Sweet Spot](Sweet_Spot.md) removes both kinds of falloff for you.
- Some areas need line of sight, and ground areas only hit characters standing on the same ground.

### 2. The target's own rules

**Enemy targets:**

1. *Shielded* enemies ignore every hit except Unblockable hits, armor-penetrating hits, and Melee hits from a player. A player's Melee hit removes the shield and then deals its damage.
2. [Hard Landing](Hard_Landing.md) is rolled here (on your Knockback-type hits).
3. Hazard hits only count if a player caused them. Against Easy, Medium and Hard enemies they then deal **x5** damage (x0.2 instead while the *Explosive Enemies* or *Barrel Rain* [challenge modifier](Challenge_Modifiers.md) is active). Elites and bosses take normal Hazard damage.
4. An enemy that has not finished spawning ignores ice stacks.
5. **Damage reduction**: if the enemy's current damage factor is below 1, the hit's damage **and** its debuff stacks are multiplied by it. See [Enemy damage reduction](#enemy-damage-reduction).

**Player targets:**

1. You only take damage while an island is running, and never on a [Shop](Shop.md) island. Only Unblockable damage ignores this.
2. **Dash parry**: during the first 0.3 s of a [dash](Movement.md#dashing), any hostile hit **with damage above 0** is blocked. Hits that only carry stacks (0 damage, such as burning or freezing ground) are not parried.
3. From the moment a [Hammer](Hammer.md) or [Pickaxe](Pickaxe.md) pushes you down until the ground is within 20 m below you, you ignore enemy Melee hits. On flat ground that is 0.1 s at most.
4. Radial, Ability and Lesser hits that have no causer (or whose causer is an eliminated player) are ignored.
5. With at least one armor plate, the hit's debuff stacks are **halved** (rounded).
6. **Block chance** roll (see [Health](Health.md#blocking)). A blocked hit does nothing.
7. Damage x your **incoming damage multiplier** (see [below](#incoming-damage-multiplier-players)).
8. [Ring Of Protection](Ring_Of_Protection.md): debuff stacks x0.25 (rounded).

Unblockable hits skip steps 2, 6 and 7 (and the island check in step 1). Armor halving and Ring Of Protection still apply to their stacks.

### 3. Shared checks (all characters)

1. **Invulnerable** characters take nothing (except Unblockable hits).
2. **Who can hit whom**: players can't hurt players, enemies can't hurt enemies, and nobody hurts themselves unless the hit has the *Endangering* tag. Hazard and Unblockable hits skip this check.
3. **Hit cooldown**: players ignore Radial, Ability, Melee and Hazard hits that come less than **0.15 s** after the last hit that damaged them. Any hit with damage counts as "the last hit", except Ice, Fire, Lightning and Arcane damage. Enemies have no hit cooldown, so every hit counts. Unblockable hits ignore the cooldown.
4. **DOT tag**: 95% of the damage goes into the target's [DOT pool](Status_Effects.md#damage-over-time-pool) (x2.5 if the causer has [Time Ring](Time_Ring.md)). Only the other 5% goes on now. This happens **before** the attacker's bonuses, so the pool stores the plain damage; each pool tick gets your bonuses when it lands.

### 4. Damage bonuses of the attacker

If a **player** caused the hit (any type except Hazard), the whole hit is multiplied once by:

```
M = Global damage multiplier
  + Elemental Specialist  (target has exactly one kind of debuff, or this is an Ice hit on a target with none)
  + Elemental Expert x (number of debuff kinds on the target; an Ice hit counts Ice)
  + Heavy Impact          (Knockback-type hits only)
  + Danger Close          (hit point within 25 m / 2500 units of you)
  + Eagle Eye             (hit point 55 m / 5500 units or more from you)
M = M x crit multiplier                       (only if the hit crits)
M = M x (1 - Critical Thinking penalty)       (every hit that does not crit)
M = M x 4  or  x 0.5                          (Crushing Blow: target above 75% health, or not)
M = max(M, 0.01)
Damage = Damage x M
```

Links: [Elemental Specialist](Elemental_Specialist.md), [Elemental Expert](Elemental_Expert.md), [Danger Close](Danger_Close.md), [Eagle Eye](Eagle_Eye.md), [Critical Thinking](Critical_Thinking.md), [Crushing Blow](Crushing_Blow.md). With [Ring Of Deceit](Ring_Of_Deceit.md), Crushing Blow always gives x4.

At the same time the hit's **debuff stacks** are multiplied by your element strength (see [Element strength](Status_Effects.md#element-strength)), and the crit is rolled ([Critical Hits](Critical_Hits.md)). Ice, Fire, Lightning and Arcane damage can't crit, but they **do** get M (and the Critical Thinking penalty). So fire ticks, chain lightning, arcane bursts and ice shatters all scale with your damage perks.

The **global damage multiplier**:

```
(  base multiplier (starts at 1)
 + Vitality                     (you are above 75% health, or have Ring Of Deceit)
 + Damage Combo x combo
 + Anti Crit
 + Power Armor x armor plates
 + Minimalist x empty slots     (weapon + ability + melee mod slots + perk slots + 10 relic slots, minus items owned)
 + Equalizer                    (even number of perks)
 + Weightlifter
 + Tasty Orange x eliminations on this island
 + Collector x number of mods, perks and relics
 + Money Is Power               (1% per 250 crystals, up to 25 000 crystals per level)
 + Health Is Power              (1% per 25 health, up to 2 500 health per level)
 + Speed Is Power x bonus move speed  )
x
(  1 + Big Bones + Glass Cannon + Damage Seeker + Brute Force + Up The Ante
   + Ring Of Fury (for 5 s after an elimination)  )
```

Links: [Vitality](Vitality.md), [Damage Combo](Damage_Combo.md), [Anti Crit](Anti_Crit.md), [Power Armor](Power_Armor.md), [Minimalist](Minimalist.md), [Equalizer](Equalizer.md), [Weightlifter](Weightlifter.md), [Tasty Orange](Tasty_Orange.md), [Collector](Collector.md), [Money Is Power](Money_Is_Power.md), [Health Is Power](Health_Is_Power.md), [Speed Is Power](Speed_Is_Power.md), [Big Bones](Big_Bones.md), [Glass Cannon](Glass_Cannon.md), [Damage Seeker](Damage_Seeker.md), [Brute Force](Brute_Force.md), [Up The Ante](Up_The_Ante.md), [Ring Of Fury](Ring_Of_Fury.md).

The **base multiplier** starts at 1 each run and is raised for good by "damage increased after..." items such as [Silver Lining](Silver_Lining.md), [Gemstone](Gemstone.md), [Assassin](Assassin.md) or [Checklist](Checklist.md). Each gain is added; it can't go below 0.1.

So bonuses inside each bracket **add together**; the two brackets, crits, Critical Thinking and Crushing Blow **multiply**.

**Checked in a real run** on a [Target Dummy](Target_Dummy.md), with a base multiplier of 1.11:

| Test | Predicted | Measured |
|---|---|---|
| 40 hits of 100 | 40 x 111 = 4440, plus 111 for each crit | 4551 (one crit at the base 1% chance) |
| 40 hits of 100 with [Glass Cannon](Glass_Cannon.md) | 100 x 1.11 x 1.75 = 194.25 each | 194.25 each |

A third test (40 hits of 100 with a multiplier of 1.15, no crits) gave exactly 115 each.

If an **enemy** caused the hit and it is not Hazard or element damage, its damage and debuff stacks are multiplied by that enemy's damage multiplier (from [Enemy Scaling](Enemy_Scaling.md)). Enemy strikes and ground areas (Hazard) skip this step because they already got this multiplier when they were created, so every enemy hit is scaled exactly once.

### 5. Health

1. **Poison**: the target takes +1% damage per [poison](Status_Effects.md#poison) stack (not for Unblockable hits). 50 stacks = +50%.
2. **One Hit** [challenge modifier](Challenge_Modifiers.md): while the island is running, any damage becomes 100 000 000.
3. **[Armor](Armor.md) plates** (if the target has one, and the hit is not Unblockable or armor piercing): the plate takes the damage. If the plate survives, health is untouched. If it breaks, the plate is lost and **the rest of the hit is thrown away**. See [Health](Health.md#armor-plates).
4. Otherwise **health** goes down. At 0 or less the target is eliminated, unless [one-shot or death protection](Health.md#protection-from-dying) saves it.

### 6. After the hit

- [Knockback](Knockback.md) is applied (if its strength is above 0).
- [Debuff stacks](Status_Effects.md) are added, unless the hit eliminated the target.
- [Stats](Stats.md): the rounded damage is added to "damage dealt" / "damage taken".
- The attacker gets a hitmarker sound and a damage number.
- Player-only reactions: [combo](Combo.md) reset, [Silver Lining](Silver_Lining.md), [Shockwave](Shockwave.md), crystal-loss perks, freeze break (see [Health](Health.md#what-happens-when-a-player-is-hit)).

## Incoming damage multiplier (players)

```
1 + Hot Shot penalty + Brute Force penalty
  - Hard Target - Survivor - Ring Of Defense (0.30) - Sand Shield (0.40, only while sliding)
minimum 0.25
```

So you always take at least **25%** of a hit. Bonuses add up; they do not multiply. Links: [Hot Shot](Hot_Shot.md), [Hard Target](Hard_Target.md), [Survivor](Survivor.md), [Ring Of Defense](Ring_Of_Defense.md), [Sand Shield](Sand_Shield.md).

## Enemy damage reduction

Each enemy has a current damage factor (1 = normal). Below 1 it multiplies **both the damage and the debuff stacks** the enemy takes:

| Case | Factor |
|---|---|
| Normal enemy | 1 |
| [Limpet](Limpet.md) / [Elite Landmine Limpet](Elite_Landmine_Limpet.md) while not attacking (shell closed) | 0.25 / 0.2 |
| ...while it attacks | 1 |
| Elite or boss while [looping](Looping.md), or any enemy with the *Thick Skin* [challenge modifier](Challenge_Modifiers.md) | starts at 0.5, then +0.00625 every 0.25 s back to 1 (about 20 s) |

## Damage numbers and hitmarkers

Only the player who caused a hit sees its damage number and hears its hitmarker. The sound depends on the hit type and on the weapon's, ability's or melee weapon's hitmarker loudness. Both can be switched off in the video settings (*Damage Numbers* / *Hitmarkers*, default On).

## See also

- [Critical Hits](Critical_Hits.md)
- [Status Effects](Status_Effects.md)
- [Health](Health.md)
- [Knockback](Knockback.md)
- [Explosions](Explosions.md)
- [Combo](Combo.md)
- [Shooting](Shooting.md), [Projectiles](Projectiles.md), [Melee](Melee.md)
- [Enemy Scaling](Enemy_Scaling.md), [Enemy Buffs](Enemy_Buffs.md)

<details><summary>Sources</summary>

Addresses are in `CrabChampions-Win64-Shipping.exe` (current Steam build).

- Packet: `FCrabDamageInfo` (DamagedActor, Damage, CrabDamageType, DamageTags, Debuffs, DamageLoc, KnockbackStrength, DamagingC). Enums `ECrabDamageType`, `ECrabDamageHitType`.
- Client damage RPC: `ACrabPlayerC::ServerDealDamage_Implementation` `0x140d0edf0` (no validation). Server-side direct apply `0x140d10930`; radial `0x140d10a10`.
- Area function `0x140d0fc30`: 199-unit check on the unscaled radius; Magnify `sqrt(1+buff)`, AOE Ring x2 and Sweet Spot only with a player causer and type != Hazard; explosion falloff damage lerp to 0.25 (skipped for Melee type), knockback lerp to 0.5, measured from 100 units to the scaled radius; weapon falloff on squared causer-to-hit distance, factor `1 + 1.5 x Fast Shot` (`0x140d0fd2e`).
- Enemy receive `0x140c850a0`: Shielded (EnemyBuff 1) block / Melee break, Hard Landing roll, Hazard x5 / x0.2 (challenge 18, 21; category < Elite), unspawned ice wipe (enemy+0x750), `CurrentDamageReduction` (enemy+0x7D0) on damage and stacks (`0x140c85488`).
- Player receive `0x140cf93b0`: match state / Shop gate, dash parry (`bIsDashing` PlayerC+0x974, needs Damage > 0), slam ignores Melee (PlayerC+0xA50), causer check, armor halves stacks, block `0x140d046c0` + `0x140d1a040`, incoming multiplier `0x140d05e10`, Ring of Protection x0.25.
- Shared `ACrabC` receive `0x140c99fd0`: invulnerable, `CanDamage` `0x140d11870`, `MinTimeBetweenDamageEvents` (C+0x62C; player 0.15, enemies 0; last-hit time C+0x634 updated by damage > 0 except types 7-10), DOT tag split 5% / 95% (pool C+0x68C, Time Ring relic GetBuff 2.5).
- Health component `0x140c77df0`: causer `OnDealtDamage` (vfunc 0x910) unless Hazard; poison +1%/stack; One Hit = 1e8; plates; one-shot / death protection.
- Player outgoing modifier `0x140d02fc0` (via `0x140cf2f80`): Elemental Specialist / Expert, Heavy Impact, Danger Close / Eagle Eye (`0x140d14820`, 2500 / 5500 from the pawn), element strength, crit `0x140d04010` (skipped for types 7-10), Critical Thinking on hits without the crit tag, Crushing Blow x4 if target high health (`0x140c98980`) or Ring of Deceit owned, else x0.5; min 0.01.
- Global multiplier `0x140d055f0`. Incoming multiplier `0x140d05e10`.
- Enemy outgoing modifier `0x140c804b0`: damage and stacks x enemy+0x7C8, skipped for types 7-10 (Hazard never reaches it).
- Damage reduction ramp: enemy movement update `0x140c89140` (every 0.25 s, +0.00625).
- Real test runs: hits of each damage type on a test enemy matched these rules.
- Stats / hitmarkers: `ACrabGM::OnCharacterDamaged` `0x140cc4c50`.

</details>
