# Knockback

Knockback pushes a character away from a hit. Enemies that are knocked back can then take **knockback damage** when they land hard. Every [damage](Damage.md) hit has a knockback strength (often 0).

## When knockback happens

The server applies knockback right after the hit's damage, if:

- the hit's knockback strength is not 0,
- the target is not immune to knockback (among enemies only the [Target Dummy](Target_Dummy.md) is),
- the target is not invulnerable,
- the hit was not caused by the target itself (self-caused Hazard hits are the exception).

Blocked hits (dash parry, block chance) and hits ignored by a *Shielded* [enemy buff](Enemy_Buffs.md) give no knockback. The hit that kills still knocks back.

**Players** are only knocked back by enemy hits and Hazard hits.

**Enemies** take less knockback the tougher they are, and none before they have finished spawning:

| Enemy category | Knockback taken |
|---|---|
| Easy | 100% |
| Medium | 75% |
| Hard | 50% |
| Elite, Boss | 33% |

In explosions the strength also falls off with distance: 100% near the centre, **50% at the edge** (see [Explosions](Explosions.md#falloff)). [Sweet Spot](Sweet_Spot.md) removes this for your hits.

## Direction and speed

- Direction: from the hit point to the target.
  - For players the hit point is treated as 15 units lower, so you are lifted a little.
  - A player's [Baseball Bat](Baseball_Bat.md) melee hit uses a point 1 m below the target, which pops enemies up.
  - Hits with the *upwards knockback* tag (for example [Tornado](Tornado.md)) push straight up.
- The target is launched with a velocity of **strength x direction**, plus an extra **0.25 x strength upwards**. The upward speed replaces the target's current vertical speed; the sideways speed is added to its current movement.

Example: a 5000-strength enemy slam on flat ground sends you away at up to 5000 units/s (50 m/s) sideways and 1250 units/s up (plus any upward part of the direction).

## Knockback damage

A character hit by knockback is marked "knocked back" until it lands. While marked:

| Event | Knockback damage |
|---|---|
| Landing on the ground | speed x **0.03** |
| Bumping into something else (probably walls) | speed x **0.01** |

*Speed* is the character's speed in units per second at that moment. The damage only happens if it is above 1, at most once every 0.25 s, and it counts as caused by whoever knocked the character back.

- It is **Knockback-type damage**: your [damage bonuses](Damage.md#4-damage-bonuses-of-the-attacker) apply, [Heavy Impact](Heavy_Impact.md) adds +100% per level to the multiplier, and it can [crit](Critical_Hits.md).
- Players are immune to knockback damage; all enemies can take it.
- A frozen enemy stays "knocked back" after landing (see [Ice](Status_Effects.md#ice)).
- [Hard Landing](Hard_Landing.md): when your knockback damage hits an enemy, a 15%-per-level chance makes it explode: a Radial hit of **100 x your melee damage multiplier**, radius 25 m (2500 units), knockback 2500, around that enemy.

Example: an enemy launched sideways from flat ground with strength 7500 (the [Claw](Claw.md) at full strength) also goes 1875 units/s up. Gravity pulls most enemies back at 5880 units/s², so it flies about 3 m high and lands after 0.64 s. If nothing stops it on the way it lands at about 7700 units/s and takes about **230** knockback damage before your bonuses.

## Knockback strengths

| Source | Strength |
|---|---|
| Most enemy melee slams and explosions ([Enemy Attacks](Enemy_Attacks.md)) | 2500-6000 |
| [Ancient Rock](Ancient_Rock.md) strike | 10 000 |
| Enemy strikes (hammers, skull fire, [Elite Lightning Crab](Elite_Lightning_Crab.md)...) | 5000 |
| [Energy Ring](Energy_Ring.md) ability area | 2500 |
| [Explosive Armor](Explosive_Armor.md), [Shockwave](Shockwave.md), [Hard Landing](Hard_Landing.md) | 2500 |
| [Volcanic](Volcanic.md) lava (enemies) | 2000 every 0.25 s |
| Black hole areas ([Black Hole](Black_Hole.md), [Scythe Vortex](Scythe_Vortex.md)) | negative: they **pull** (-1000, -250) |

Player-side knockback comes from [Knockback Shot](Knockback_Shot.md), [Knockback Claws](Knockback_Claws.md), [Sonic Boom](Sonic_Boom.md), [Ice Dash](Ice_Dash.md), [Lightning Dash](Lightning_Dash.md), [melee weapons](Melee.md#melee-weapons) and [abilities](Abilities.md); see their pages.

## Self knockback

Your own hits do not knock you back. A few things launch you on purpose, outside the normal knockback rules:

- [Ring Of Rocket Jumping](Ring_Of_Rocket_Jumping.md): your explosions with a radius over 4 m launch you (7500 units/s) if you are within 10 m (see [Projectiles](Projectiles.md#what-an-explosion-does)).
- The [Seagle](Seagle.md)'s reload blast pushes you back with strength 2500.
- The [Hammer](Hammer.md) bounces you back up after its slam (see [Melee](Melee.md)).

## See also

- [Damage](Damage.md)
- [Explosions](Explosions.md)
- [Melee](Melee.md)
- [Movement](Movement.md)

<details><summary>Sources</summary>

- Apply knockback: `ACrabC::ApplyKnockback` `0x140c98f70` (checks `bIsImmuneToKnockbacks`, invulnerable, self-hit unless Hazard; player hit point -15 Z; Baseball Bat melee point -100 Z); enemy wrapper `0x140c834e0` (not spawned yet: none; Medium x0.75, Hard x0.5, Elite/Boss x0.33); player wrapper `0x140cf6e70` (only hostile or Hazard). Launch: `ClientKnockback_Implementation` `0x140c98180` (velocity dir x S, Z + 0.25 S, Z override).
- Knockback damage `0x140c9bd80`: from `ACrabC::Landed` `0x140c992c0` (factor 0.03) and vtable slot 0x808 stub `0x140c99340` (factor 0.01, probably a wall hit); > 1 only; 0.25 s cooldown (C+0x628); `bIsImmuneToKnockbackDamage` true for players.
- Gravity: world -2450 (read from the running game) x `BaseGravityScale` 2.4 for most enemies (Hornets 1.4, Starfish 0.25; data/enemies.json).
- Hard Landing: enemy receive `0x140c850a0` (Knockback type from a player, roll melee mod 14, 100 x melee multiplier `0x140cf6830`, radius 2500, knockback 2500).
- Explosion knockback falloff: `0x140d0fc30` (positive knockback only, to 50%).
- Rocket jump: projectile explode `0x140d46990`; Seagle reload blast `0x140d53320` (self knockback 2500 via `0x140d553d0`).

</details>
