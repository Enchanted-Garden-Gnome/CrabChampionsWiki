# Explosions

Explosions, ground areas, strikes and beams are all **area damage** (AOE, "area of effect"): one hit that is checked against every character inside a radius. They share one set of rules for radius, falloff and scaling. This page explains those rules and lists every damage area, strike, enemy AOE attack and beam in the game files.

## How area damage works

Every area hit uses the same function:

1. **Radius scaling** (only for areas a player caused, and not for Hazard damage): radius x √(1 + [Magnify](Magnify.md)) (Magnify adds 0.3 per level, so the **area** grows by 30% per level), and x2 with [AOE Ring](AOE_Ring.md). [Melee](Melee.md) swings are area hits too, so both also grow your melee reach.
2. **Targets**: every character (and destructible) inside the radius that can take damage. Some areas need line of sight; ground areas marked "grounded only" hit only characters standing on the same ground as the area's centre. The usual [who can hit whom](Damage.md#3-shared-checks-all-characters) rules apply: player areas never hurt players, enemy areas never hurt enemies, and Hazard areas only hurt enemies if a player caused them.
3. **Falloff** (see below).
4. Each target then goes through the normal [damage steps](Damage.md): damage bonuses, [crits](Critical_Hits.md), armor, [status effect](Status_Effects.md) stacks and [knockback](Knockback.md).

Your own explosions are calculated on your machine and sent to the server, like your bullets.

### Falloff

If the radius is **above 199 units** (about 2 m, checked before scaling):

```
distance <= 100 units : full damage and knockback
beyond that           : straight line down to 25% damage and 50% knockback at the edge
```

- The edge is the radius **after** Magnify and AOE Ring, so a bigger radius also stretches the falloff.
- Melee-type area hits (your melee, enemy slams, [Pickaxe](Pickaxe.md) quakes) do **not** lose damage, only knockback.
- Pulling areas (negative knockback) do not lose pull strength.
- For characters, distance is probably measured to the closest point of their collision shape, not their centre.
- [Sweet Spot](Sweet_Spot.md) removes falloff from your hits.
- Small hits (radius 199 or less, i.e. bullet impacts) use the weapon's range falloff instead (see [Damage](Damage.md#1-the-attacker-builds-the-hit)).

![Explosion falloff (15 m radius example)](img/combat_explosion_falloff.svg)

## Damage areas

A **damage area** stays on the ground and hits everything inside it every *tick* for its lifetime.

- Damage per tick = the area's damage x the **damage multiplier** given by whatever spawned it (the ability, mod or projectile that created it; for enemy areas, the enemy's damage multiplier from [Enemy Scaling](Enemy_Scaling.md)). Debuff stacks are multiplied the same way, unless marked "stacks not scaled".
- Radius = Radius x the spawner's **radius multiplier**.
- Each tick is a normal area hit with falloff.
- When an area appears, it removes other damage areas within its radius that do not allow overlapping ("no overlap"), so those don't stack on one spot.
- *Health* and *MaxHealth* areas (health rocks) heal instead of damaging (see [Health](Health.md#healing)).
- *EnergyRing* areas are an expanding ring that hits characters at its edge as it grows (speed in units per second).
- *BlackHole* areas pull characters in (negative knockback and suction).
- The [Poison Cannon](Poison_Cannon.md) puddle also gets [Sharp Shot](Sharp_Shot.md)'s flat damage.

| Damage area | Kind | Damage / tick | Type | Debuff / tick | Tick | Radius | Lasts | Knockback | Notes |
|---|---|---|---|---|---|---|---|---|---|
| `AbilityBlackHole` | BlackHole | 16 | Ability | - | 0.1 s | 15 m (1500) | 4 s | -1000 | suction 3 |
| `BlackHole` | BlackHole | 0 | Hazard | - | 0.25 s | 15 m (1500) | 5 s | -1000 | suction 3 |
| `BurningGround` | Damage | 0 | Hazard | Fire 10 | 0.25 s | 15 m (1500) | 240 s | 0 | grounded only, no overlap |
| `CrimsonHaze` | Damage | 6.66 | Lesser | - | 0.1 s | 7.5 m (750) | 3 s | 0 |  |
| `CrystalBarrage` | Damage | 6 | Lesser | - | 0.05 s | 25 m (2500) | 6 s | 0 |  |
| `ElectroGlobe` | Damage | 0 | Lesser | Lightning 10 | 0.25 s | 10 m (1000) | 1 s | 0 |  |
| `EliteFireCrab` | Damage | 0 | Hazard | Fire 5 | 0.25 s | 5 m (500) | 6 s | 0 | grounded only, no overlap |
| `EliteHornetEnergyRing` | EnergyRing | 15 | Hazard | - | 0.025 s | - | 4 s | 0 | ring grows 1750 u/s |
| `ElitePoisonGrub` | Damage | 0 | Hazard | Poison 15 | 0.25 s | 15 m (1500) | 10 s | 0 | grounded only, no overlap |
| `ElitePoisonGrubEnergyRing` | EnergyRing | 5 | Hazard | - | 0.025 s | - | 3 s | 0 | ring grows 3000 u/s |
| `EliteRammingGrub` | Damage | 1.5 | Hazard | - | 0.1 s | 10 m (1000) | 10 s | 0 | grounded only, no overlap |
| `EnemyEnergyRing` | EnergyRing | 10 | Hazard | - | 0.025 s | - | 3 s | 0 | ring grows 2500 u/s |
| `EnergyRing` | EnergyRing | 20 | Lesser | - | 0.025 s | - | 2.5 s | 2500 | ring grows 2500 u/s |
| `EnergyRingRock` | EnergyRing | 0.25 | Hazard | - | 0.025 s | - | 2.5 s | 1500 | ring grows 2500 u/s |
| `FireEnemy` | Damage | 0 | Hazard | Fire 5 | 0.25 s | 10 m (1000) | 6 s | 0 | grounded only, no overlap |
| `FireExplosion` | Damage | 0 | Lesser | Fire 15 | 0.25 s | 10 m (1000) | 6 s | 0 | no overlap |
| `FireRock` | Damage | 0 | Hazard | Fire 5 | 0.25 s | 10 m (1000) | 6 s | 0 | grounded only, no overlap |
| `FireSlug` | Damage | 0 | Hazard | Fire 5 | 0.25 s | 20 m (2000) | 6 s | 0 | grounded only, no overlap |
| `FireStorm` | Damage | 10 | Lesser | Fire 35 | 0.25 s | 15 m (1500) | 5 s | 0 |  |
| `Flamethrower` | Damage | 0 | Lesser | Fire 4 | 0.25 s | 5 m (500) | 1.5 s | 0 | stacks not scaled |
| `FreezingGround` | Damage | 0 | Hazard | Ice 100 | 0.25 s | 15 m (1500) | 240 s | 0 | grounded only, no overlap |
| `GiantDrill` | Damage | 10 | Lesser | - | 0.05 s | 12.5 m (1250) | 5 s | 0 |  |
| `Hammer` | Damage | 4 | Lesser | - | 0.1 s | 7.5 m (750) | 2 s | 0 |  |
| `HealthRock` | Health | 4 | Hazard | - | 0.25 s | 10 m (1000) | 5 s | 0 |  |
| `HornetEnergyRing` | EnergyRing | 5 | Hazard | - | 0.025 s | - | 3 s | 0 | ring grows 2000 u/s |
| `IceBlast` | Damage | 40 | Ability | Ice 25 | 0.25 s | 10 m (1000) | 4 s | 0 |  |
| `IceExplosion` | Damage | 0 | Lesser | Ice 25 | 0.25 s | 10 m (1000) | 5 s | 0 | no overlap |
| `IceRock` | Damage | 0 | Hazard | Ice 20 | 0.25 s | 10 m (1000) | 5 s | 0 | grounded only, no overlap |
| `IceSlug` | Damage | 0 | Hazard | Ice 100 | 0.25 s | 20 m (2000) | 10 s | 0 | grounded only, no overlap |
| `IceStaff` | Damage | 2 | Lesser | Ice 8 | 0.25 s | 5 m (500) | 1 s | 0 | stacks not scaled |
| `IceStorm` | Damage | 100 | Lesser | Ice 25 | 0.25 s | 15 m (1500) | 4 s | 0 |  |
| `LaserBeam` | Damage | 7 | Ability | - | 0.05 s | 10 m (1000) | 4 s | 0 |  |
| `LaserCrab` | Damage | 1 | Hazard | - | 0.25 s | 5 m (500) | 10 s | 0 |  |
| `LightningExplosion` | Damage | 0 | Lesser | Lightning 50 | 0.25 s | 12.5 m (1250) | 6 s | 0 | no overlap |
| `LightningRock` | Damage | 0 | Hazard | Lightning 25 | 0.25 s | 12.5 m (1250) | 6 s | 0 | no overlap |
| `LightningSlug` | Damage | 0 | Hazard | Lightning 20 | 0.25 s | 10 m (1000) | 10 s | 0 | no overlap |
| `LightningStorm` | Damage | 10 | Lesser | Lightning 150 | 0.25 s | 15 m (1500) | 2 s | 0 |  |
| `MaxHealthRock` | MaxHealth | 1 | Hazard | - | 0.33 s | 10 m (1000) | 4 s | 0 |  |
| `MiniScorpion` | Damage | 0.5 | Hazard | - | 0.25 s | 7.5 m (750) | 10 s | 0 |  |
| `MinigunCrab` | Damage | 0.5 | Hazard | - | 0.25 s | 5 m (500) | 10 s | 0 |  |
| `PoisonCannon` | Damage | 4 | Radial | Poison 1 | 0.1 s | 8 m (800) | 4 s | 0 | stacks not scaled |
| `PoisonEnemy` | Damage | 0 | Hazard | Poison 15 | 0.25 s | 15 m (1500) | 5 s | 0 | grounded only, no overlap |
| `PoisonExplosion` | Damage | 0 | Lesser | Poison 15 | 0.25 s | 15 m (1500) | 6 s | 0 | no overlap |
| `PoisonSlug` | Damage | 0 | Hazard | Poison 25 | 0.25 s | 20 m (2000) | 10 s | 0 | grounded only, no overlap |
| `PoisonStorm` | Damage | 10 | Lesser | Poison 25 | 0.25 s | 15 m (1500) | 4 s | 0 |  |
| `Scorpion` | Damage | 0.5 | Hazard | - | 0.25 s | 15 m (1500) | 10 s | 0 |  |
| `ScytheVortex` | BlackHole | 10 | Lesser | - | 0.033 s | 15 m (1500) | 5 s | -250 | suction 0.5 |

Players spawn the storm areas ([Ice Storm](Ice_Storm.md), [Fire Storm](Fire_Storm.md), [Lightning Storm](Lightning_Storm.md), [Poison Storm](Poison_Storm.md)), element explosions ([Ice Explosion](Ice_Explosion.md), [Fire Explosion](Fire_Explosion.md), [Lightning Explosion](Lightning_Explosion.md), [Poison Explosion](Poison_Explosion.md)), [Crimson Haze](Crimson_Haze.md), [Giant Drill](Giant_Drill.md), [Scythe Vortex](Scythe_Vortex.md), [Crystal Barrage](Crystal_Barrage.md), [Energy Ring](Energy_Ring.md), ability areas ([Black Hole](Black_Hole.md), [Ice Blast](Ice_Blast.md), [Laser Beam](Laser_Beam.md), [Electro Globe](Electro_Globe.md)) and weapon areas ([Flamethrower](Flamethrower.md), [Ice Staff](Ice_Staff.md), [Poison Cannon](Poison_Cannon.md), [Hammer](Hammer.md)). The rest belong to enemies, hazard rocks and [challenge modifiers](Challenge_Modifiers.md) (*Freezing Ground*, *Burning Ground*).

## Strikes

A **strike** marks a spot, waits its delay, then explodes once in its radius and may leave a damage area behind. It needs ground below the spot (within 50 m); otherwise nothing spawns.

- Damage and debuff stacks are multiplied by the strike's **damage multiplier** from its spawner. For [Critical Arrow](Critical_Arrow.md) and [Critical Lightning](Critical_Lightning.md) it is the perk level; for enemy strikes it is the enemy's damage multiplier.
- Strikes that scale by island (the *Meteor Shower* [challenge modifier](Challenge_Modifiers.md)) add **+0.25 to the multiplier per island number** (island 10: x3.5).
- The damage area left behind gets the same damage and radius multipliers.

| Strike | Delay | Radius | Damage | Type | Debuff | Knockback | Leaves area | Notes |
|---|---|---|---|---|---|---|---|---|
| `AncientRock` | 2 s | 20 m (2000) | 40 | Hazard | - | 10000 | - |  |
| `BossAnt` | 1 s | 5 m (500) | 10 | Hazard | Poison 100 | 5000 | - |  |
| `BossSkull_EnergyRing` | 3 s | 10 m (1000) | 10 | Hazard | - | 5000 | EnemyEnergyRing |  |
| `BossSkull_Fire` | 0.5 s | 6 m (600) | 10 | Hazard | - | 5000 | FireEnemy |  |
| `CriticalArrow` | 0.33 s | 5 m (500) | 40 | Lesser | - | 0 | - |  |
| `CriticalLightning` | 0.33 s | 10 m (1000) | 0 | Lesser | Lightning 250 | 0 | - |  |
| `Crystal` | 1 s | 25 m (2500) | 500 | Lesser | - | 0 | - |  |
| `EliteFireSkull` | 1 s | 12.5 m (1250) | 20 | Hazard | - | 5000 | FireEnemy |  |
| `EliteIceSkull` | 0.1 s | 7.5 m (750) | 20 | Hazard | - | 5000 | IceRock |  |
| `EliteLightningCrab` | 2 s | 10 m (1000) | 20 | Hazard | Lightning 5 | 5000 | - |  |
| `EnemyHammer` | 0.3 s | 10 m (1000) | 20 | Hazard | - | 5000 | - |  |
| `EnemySpike` | 0.5 s | 12.5 m (1250) | 20 | Hazard | - | 0 | - |  |
| `Fire` | 0.5 s | 20 m (2000) | 500 | Lesser | Fire 400 | 0 | - |  |
| `FirePumpkin` | 2 s | 5 m (500) | 20 | Hazard | Fire 5 | 5000 | FireEnemy |  |
| `Ice` | 1 s | 20 m (2000) | 500 | Lesser | Ice 400 | 0 | - |  |
| `Lightning` | 1 s | 17.5 m (1750) | 750 | Lesser | Lightning 1000 | 0 | - |  |
| `MeteorShower` | 3 s | 15 m (1500) | 40 | Hazard | - | 0 | - | damage +25% per island |
| `Pickaxe` | 0.01 s | 5 m (500) | 40 | Melee | - | 500 | - |  |
| `Poison` | 0.75 s | 20 m (2000) | 500 | Lesser | Poison 250 | 0 | - |  |
| `Spike` | 0.5 s | 20 m (2000) | 1000 | Lesser | - | 0 | - |  |

Player strikes: `Ice`, `Fire`, `Lightning`, `Poison` = [Ice Strike](Ice_Strike.md), [Fire Strike](Fire_Strike.md), [Lightning Strike](Lightning_Strike.md), [Poison Strike](Poison_Strike.md); `Spike` = [Spike Strike](Spike_Strike_Weapon_Mod.md); `Crystal` = [Crystal Strike](Crystal_Strike.md); `CriticalArrow` and `CriticalLightning` = [crit perks](Critical_Hits.md#crit-effects); `Pickaxe` = [Pickaxe](Pickaxe.md). The others are enemy and challenge strikes.

## Enemy AOE attacks

Enemy melee slams and self-explosions are AOE data assets: one area hit around the enemy (or a point on it). Their damage is then scaled by the enemy's damage multiplier ([Enemy Scaling](Enemy_Scaling.md)). See [Enemy Attacks](Enemy_Attacks.md).

| AOE attack | Radius | Damage | Type | Knockback | Leaves area |
|---|---|---|---|---|---|
| `AncientRock_Slam` | 30 m (3000) | 40 | Melee | 5000 | - |
| `BlockerCrab_Melee_L` | 4 m (400) | 15 | Melee | 2500 | - |
| `BlockerCrab_Melee_R` | 4 m (400) | 15 | Melee | 2500 | - |
| `Crab_Melee_L` | 4 m (400) | 15 | Melee | 2500 | - |
| `Crab_Melee_R` | 4 m (400) | 15 | Melee | 2500 | - |
| `EliteFireCrab_LaunchLand` | 10 m (1000) | 50 | Melee | 5000 | EnemyEnergyRing |
| `EliteFireCrab_Melee` | 7.5 m (750) | 50 | Melee | 5000 | - |
| `EliteLightningCrab_Melee` | 7.5 m (750) | 50 | Melee | 5000 | - |
| `EliteRammingGrub` | 10 m (1000) | 30 | Melee | 5000 | EnemyEnergyRing |
| `EliteRammingGrub_Melee` | 15 m (1500) | 40 | Melee | 5000 | - |
| `FireSlug_ProximityExplosion` | 30 m (3000) | 75 | Radial | 6000 | FireSlug |
| `Grub_ProximityExplosion` | 15 m (1500) | 30 | Radial | 5000 | - |
| `Grub_Ram` | 4 m (400) | 15 | Melee | 5000 | - |
| `HomingGrub_Melee` | 10 m (1000) | 40 | Melee | 5000 | - |
| `IcePumpkin` | 40 m (4000) | 50 | Melee | 5000 | - |
| `IceSlug_ProximityExplosion` | 30 m (3000) | 75 | Radial | 6000 | IceSlug |
| `ImmortalSnail_Ram` | 10 m (1000) | 1e+08 | Radial | 5000 | - |
| `LightningSlug_ProximityExplosion` | 15 m (1500) | 40 | Radial | 3000 | LightningSlug |
| `MiniScorpion_Melee` | 5 m (500) | 30 | Melee | 5000 | MiniScorpion |
| `PoisonSlug_ProximityExplosion` | 30 m (3000) | 75 | Radial | 6000 | PoisonSlug |
| `Pufferfish_ProximityExplosion` | 20 m (2000) | 50 | Radial | 5000 | - |
| `Scorpion_Melee` | 10 m (1000) | 40 | Melee | 5000 | Scorpion |
| `Slug_ProximityExplosion` | 15 m (1500) | 30 | Radial | 3000 | - |
| `SniperCrab_Melee` | 10 m (1000) | 40 | Melee | 5000 | - |
| `Starfish_LaunchLand` | 7.5 m (750) | 15 | Melee | 5000 | - |

## Beams

A **beam** is a damaging line. It grows to its full length over the "grows over" time and hits every character touching it every tick for its lifetime. Some sweep sideways through an arc or follow their owner.

| Beam | Damage / tick | Type | Tick | Beam radius | Length | Grows over | Lasts | Sweep |
|---|---|---|---|---|---|---|---|---|
| `Beam_BeamShot` | 4.5 | Lesser | 0.033 s | 2 m (200) | 75 m | 2 s | 5 s | - |
| `Beam_BeamTurret` | 6 | Lesser | 0.033 s | 0.5 m (50) | 75 m | 2 s | 5 s | - |
| `EliteBeamSkull_HorizontalBeam` | 12 | Radial | 0.016 s | 1.5 m (150) | 1000 m | 1 s | 2 s | 180° arc |
| `EliteBeamSkull_PillarBeam` | 12 | Radial | 0.016 s | 1 m (100) | 1000 m | 2.5 s | 6 s | points at ground |
| `EliteBeamSkull_ShotgunBeam` | 10 | Radial | 0.016 s | 2 m (200) | 1000 m | 2 s | 4 s | - |
| `EliteBeamSkull_SpinningBeam` | 12 | Radial | 0.016 s | 2.5 m (250) | 1000 m | 1.5 s | 2 s | 40° arc, follows owner |
| `EliteBeamSkull_VerticalBeam` | 12 | Radial | 0.016 s | 1.5 m (150) | 1000 m | 1 s | 1.5 s | 45° arc |

`BeamShot` is [Beam Shot](Beam_Shot.md), `BeamTurret` is [Beam Turret](Beam_Turret.md); the others are [Elite Beam Skull](Elite_Beam_Skull.md) attacks.

## Other explosions

| Explosion | Damage | Radius | Notes |
|---|---|---|---|
| [Critical Blast](Critical_Blast.md) | 40 x level, Lesser | 20 m (2000) | on your crits |
| [Explosive Armor](Explosive_Armor.md) | 60 x level, Radial, 2500 knockback | 25 m (2500) | when you break enemy armor; [Flammable Armor](Flammable_Armor.md) and [Poisonous Armor](Poisonous_Armor.md) use the same radius |
| [Hard Landing](Hard_Landing.md) | 100 x melee damage multiplier, Radial, 2500 knockback | 25 m (2500) | on knockback damage |
| [Icebreaker](Icebreaker.md) | = ice shatter damage, Ice | 20 m (2000) | on ice shatter |
| [Shockwave](Shockwave.md) | 150 x level, Lesser, 2500 knockback | 200 m (20 000) | when you are hit |

Projectile explosions (rockets, grenades, [Splash Damage](Splash_Damage.md)...) are described on [Projectiles](Projectiles.md); ability explosions on [Abilities](Abilities.md).

## See also

- [Damage](Damage.md)
- [Knockback](Knockback.md)
- [Status Effects](Status_Effects.md)
- [Projectiles](Projectiles.md), [Abilities](Abilities.md)
- [Enemy Attacks](Enemy_Attacks.md)

<details><summary>Sources</summary>

- Area function `0x140d0fc30` (radius scaling, falloff, Sweet Spot; see [Damage](Damage.md) sources). Radial apply `0x140d10a10`.
- Damage areas (`ACrabDamageArea`): spawn `0x140d1a310` (ground-aligned areas need ground within 2000 units), init `0x140c9ece0` (Damage x multiplier, stacks x multiplier if `bScaleDebuffStackByDamageMultiplier`, removes overlapping areas whose `bAllowOverlappingDamageAreas` is false), radius `0x140c9f280`, tick `0x140c9e2d0`. Poison Cannon flat Sharp Shot bonus: name compare in `0x140c9ece0`. Enemy areas get the enemy damage multiplier (enemy+0x7C8) at spawn, e.g. `0x140c7ffc0`.
- Strikes (`ACrabStrike`): spawn `0x140d1b6b0` / `0x140d1b860` (ground trace 5000 units), init `0x140d1c830`, explode `0x140d1c3e0` (`bScaleDamageByIsland`: multiplier + 0.25 x CurrentIsland; damage and stacks x multiplier; leftover area gets the multipliers). Enemy strikes: `0x140c88480` passes enemy+0x7C8.
- Beams: `ACrabBeam`, data/beams.json.
- Tables: data/damage_areas.json, data/strikes.json, data/aoe.json.
- Other explosions: Critical Blast `0x140d02fc0`; Explosive / Poisonous / Flammable Armor `0x140c85540`; Hard Landing `0x140c850a0`; Icebreaker `0x140c9a230`; Shockwave `0x140cf9760`.

</details>
