# Projectiles

Almost everything that flies in Crab Champions is a **projectile**: bullets, pellets, rockets, ability throws, extra shots from [weapon mods](Weapon_Mods.md), turret shots and enemy attacks. Each one is built from a projectile data asset; the property names in `code font` below are its fields. How the weapon fires them is on [Shooting](Shooting.md).

Distances: 100 units = 1 m.

## Key idea: every hit is a small explosion

A projectile does not have "bullet damage" and "explosion damage" separately. When it hits something it **explodes**: it damages every enemy inside its `ExplosionRadius` around the impact point. For a bullet the radius is tiny (0.1 to 0.5 m), so it feels like a direct hit; for a rocket it is 15 m. The radius also decides which falloff is used:

- **Radius up to 1.99 m** (199 units): bullet falloff by distance from you, down to 50% (see [Shooting](Shooting.md#damage-falloff-with-distance)).
- **Radius over 1.99 m**: explosion falloff, 100% within 1 m of the centre down to 25% at the edge. See [Explosions](Explosions.md).

With `bExplosionLOSCheck` (on for all weapons) enemies behind walls are not damaged.

## Life of a projectile

1. **Spawn.** It starts with the data speed, size and lifetime, changed by your items (see [Modifiers](#modifiers-from-items)). For `CollisionActivationDelay` seconds it cannot hit anything.
2. **Flight.** It moves at its speed, pulled down by `GravityScale` x 24.5 m/s² (after `GravityDelay`). Gravity bends the path but never makes a projectile faster than its launch speed. One that accelerates can go up to 1000 m/s, and gravity only builds up as it gets faster than its launch speed. It may also home in, zig-zag, spiral, snake, move chaotically, orbit you or return (these come mostly from weapon mods).
3. **Proximity damage.** If `ProximityDamageRadius` is above 0, then once at launch and **every 0.05 s** (20 times a second) while it flies it damages all enemies within that radius for its damage x `ProximityDamageMultiplier`, with about 5% of its debuff stacks. Enemies have no damage cooldown, so every tick counts. Slow projectiles get many ticks on the same enemy, fast ones hardly any: a [Flamethrower](Flamethrower.md) flame moves 7.5 m between two ticks and usually touches an enemy once at most, a [Blade Launcher](Blade_Launcher.md) blade (4.5 m) once or twice, a [Lightning Scepter](Lightning_Scepter.md) orb (3.25 m) 2 or 3 times. The radius grows with the projectile's radius and size multipliers.
4. **Hitting an enemy.**
   - Piercing left (`MaxPiercings`, plus [Piercing Shot](Piercing_Shot.md)): it explodes there (full damage) and keeps flying. It can't touch that enemy again for 0.1 s; after that the same enemy can be hit again, for example by a [Boomerang](Boomerang.md) on its way back. With 3 pierces it goes through 3 enemies and stops at the 4th.
   - Sticky (`bGlueToHitCharacters` or [Glue Shot](Glue_Shot.md)): it sticks to the enemy and explodes 0.5 s later (1 s for extra projectiles from mods).
   - Otherwise it explodes and is gone.
5. **Hitting a wall or the ground.** With bounces left (`MaxBounces`, plus [Bouncing Shot](Bouncing_Shot.md)) it bounces, keeping `BounceVelocityScale` of its speed. With an `ExplosionDelay` it slides along the surface instead of exploding, until the fuse or its lifetime ends (or it touches an enemy). Landing does not stop the lifetime, so for the [Cluster Launcher](Cluster_Launcher.md) and [Bomb Shot](Bomb_Shot.md) bombs it is always the 1 s lifetime that sets them off. Otherwise it explodes.
6. **Running out of time.** After `LifeTime` seconds it explodes only if `bExplodeAfterLifetime` is set; otherwise it **vanishes without dealing damage** (a missed bullet). Roughly, a projectile's range = speed x lifetime.

## What an explosion does

1. Damages everything in `ExplosionRadius` with `ExplosionDamage` (after modifiers), the explosion's damage tag and debuff, and `ExplosionKnockbackStrength`. Explosions larger than 1 m are moved 0.2 m back off the surface they hit.
2. With [Ring Of Rocket Jumping](Ring_Of_Rocket_Jumping.md): if the radius is over 4 m and you are within 10 m, you are launched into the air.
3. Spawns its extras: `ExplosionBeamToSpawn`, `ExplosionDestructibleToSpawn`, a damage area (`ExplosionDamageAreaToSpawn`, with `ExplosionDamageAreaSpawnChance` %), and `NumExplosionProjectilesToSpawn` copies of `ExplosionProjectileToSpawn` thrown out in a random cone of 25° x (1 - [Grip Tape](Grip_Tape.md)) pointing straight up (the popcorn of the [Popcorn Shotgun](Popcorn_Shotgun.md)).
4. Triggers on-hit weapon mods (extra projectiles, elements, [Streak Shot](Streak_Shot.md) and [Efficient Shot](Efficient_Shot.md) checks for main shots).

## Projectile properties

| Property | What it does |
|---|---|
| `LifeTime` | Seconds before it vanishes (or explodes, see below). |
| `bIgnoreDestructibleCollision` | Flies through [destructibles](Destructibles.md). |
| `CollisionActivationDelay` | Seconds at the start when it cannot hit anything. |
| `CollisionRadius` | Size of its collision sphere (units). |
| `Speed`, `MaxSpeed`, `AccelerationScale` | Start speed (units/s) and acceleration. |
| `ZigZagScale`, `SpiralScale`, `SnakeScale`, `ChaoticScale`, `BoomerangScale`, `OrbitingScale` | Movement patterns. |
| `GravityScale`, `GravityDelay` | How strongly it falls, and after how long gravity starts. |
| `HomingScale`, `HomingDelay`, `HomingLerpSpeed`, `HomingAccelerationScale`, `HomingAccelerationRange` | Homing toward enemies. |
| `bMakesNearbyProjectilesOrbit` | Pulls nearby projectiles into orbit ([Tornado](Tornado.md)). |
| `GrapplingScale` | Pulls you to where it hits ([Grappling Hook](Grappling_Hook.md)). |
| `MaxPiercings` | Enemies it can pass through. |
| `MaxBounces`, `BounceVelocityScale` | Bounces off surfaces and the speed kept per bounce. |
| `bGlueToHitCharacters` | Sticks to the enemy it hits, then explodes. |
| `ProximityDamageRadius`, `ProximityDamageMultiplier` | Damage around it every 0.05 s while flying. |
| `AttachedBeamToSpawn` | A beam that travels with it. |
| `bExplodeAfterLifetime` | Explodes when its lifetime ends (otherwise it just vanishes). |
| `ExplosionDelay` | Fuse after hitting a surface. Its lifetime can still end first. |
| `ExplosionRadius`, `bExplosionLOSCheck` | Damage radius, and whether walls block it. |
| `ExplosionDamage`, `ExplosionDamageTag`, `ExplosionDebuff`, `ExplosionKnockbackStrength` | Damage, special tag (for example armor penetration), [status effect](Status_Effects.md) stacks, knockback. |
| `NumExplosionProjectilesToSpawn`, `ExplosionProjectileToSpawn` | Projectiles released when it explodes. |
| `ExplosionBeamToSpawn`, `ExplosionDestructibleToSpawn`, `ExplosionDestructiblePhysicsImpulse` | Beam or destructible left behind. |
| `ExplosionDamageAreaSpawnChance`, `ExplosionDamageAreaToSpawn` | Chance (%) to leave a damaging area (fire, ice, poison cloud...). |

## Modifiers from items

Each projectile carries a copy of its owner's weapon mods, ability mods and perks, and a set of multipliers that items change when it spawns. The final values are:

```
damage       = max(DamageMultiplier, 0) x ExplosionDamage + FlatDamageBonus      (Sharp Shot adds flat damage)
radius       = (ExplosionRadius + Splash Damage bonus) x RadiusMultiplier
lifetime     = LifeTime x max(LifetimeMultiplier, 0.1)
size         = CollisionRadius x max(SizeMultiplier, 0.1)
speed        = Speed x max(SpeedMultiplier, 0.01)
acceleration = AccelerationScale + AccelerationBonus
gravity      = GravityScale x GravityMultiplier
bounces      = MaxBounces + NumBounces
```

Examples: [Big Shot](Big_Shot.md) raises size and damage but lowers speed by 40%; [Fast Shot](Fast_Shot.md) raises speed (and falloff range); [Heavy Shot](Heavy_Shot.md) raises gravity; [Accelerating Shot](Accelerating_Shot.md) starts the shot at 5% speed and adds acceleration; [Bouncing Shot](Bouncing_Shot.md) adds bounces and damage per bounce; [Piercing Shot](Piercing_Shot.md) adds pierces; [Splash Damage](Splash_Damage.md) adds radius. Radius is then raised again by [Magnify](Magnify.md) and [AOE Ring](AOE_Ring.md) when the damage is dealt. Player damage multipliers (perks, relics, criticals) are applied on top, see [Damage](Damage.md).

Note: [Splash Damage](Splash_Damage.md) pushes bullet radii over 1.99 m, which switches them from bullet falloff to explosion falloff.

## Main shots and lesser projectiles

Every projectile has a *lesser projectile type* (`ECrabLesserProjectileType`):

- **None**: a main shot from your weapon (including formation copies). Only these get weapon spread, count for [Streak Shot](Streak_Shot.md) and trigger [Efficient Shot](Efficient_Shot.md).
- **Duplicate**: full copies of a shot made by [Split Shot](Split_Shot.md), [Scatter Shot](Scatter_Shot.md) and [Targeting Shot](Targeting_Shot.md) (and the popcorn released by Popcorn Shotgun kernels). They get the weapon damage multiplier and trigger on-hit mods like main shots, but never split, scatter or target again, and do not count for Streak Shot.
- **Generic** and one type per source (Time Bolt, Ultra Shot, Reload Arc, Popcorn Shot, Link Shot, Drill Shot, Bubble Shot, Pumpkin Shot, Dagger Arc, Tornado Shot, Piercing Wave, Arcane Blast, Shotgun Blast, Mace Shot, Firework Shot, Thorn Shot, Spark Shot, Proximity Barrage, Homing Blade, Bomb Shot, Torpedo Shot, Fireball Shot, Sharpened Axe, Triangle Shot, Beam Shot, the ability-mod blasts, [Clone Explosion](Clone_Explosion.md) copies, turrets, Orbiting Scythe, Dagger Dash): extra projectiles from items. They fly straight (no weapon spread), except [Shotgun Blast](Shotgun_Blast.md) pellets, which use a fixed 10° cone. Their damage is the projectile's base damage x the item's level scale only: they do **not** get the weapon damage multiplier, [Sharp Shot](Sharp_Shot.md), elemental rolls or other weapon mods, and they do not trigger on-hit or on-explode mods (storms, strikes, [Double Tap](Double_Tap.md)...). Their hits are Lesser damage.

## Weapon projectiles

| Used by | Projectile | Damage | Radius (m) | Speed (m/s) | Lifetime (s) | Gravity | Size | Special |
|---|---|---|---|---|---|---|---|---|
| [Arcane Wand](Arcane_Wand.md) | `ArcaneWand` | 25 | 15 | 65 | 2 | 2 | 100 | explodes when time runs out |
| [Auto Rifle](Auto_Rifle.md) | `AutoRifle` | 15 | 0.2 | 750 | 0.75 | 0 | 10 | - |
| [Auto Shotgun](Auto_Shotgun.md) | `AutoShotgun` | 8 | 0.1 | 750 | 0.1 | 0 | 10 | - |
| [Blade Launcher](Blade_Launcher.md) | `BladeLauncher` | 10 | 2.5 | 90 | 1 | 0 | 15 | pierces 3, proximity 2.5 m |
| [Burst Pistol](Burst_Pistol.md) | `BurstPistol` | 10 | 0.1 | 500 | 0.75 | 0 | 5 | - |
| [Burst Rifle](Burst_Rifle.md) | `BurstRifle` | 3 | 0.1 | 600 | 0.85 | 0.4 | 5 | - |
| [Cluster Launcher](Cluster_Launcher.md) | `ClusterLauncher` | 9 | 7.5 | 100 | 1 | 0.3 | 25 | explodes when time runs out, also on the ground |
| [Crossbow](Crossbow.md) | `Crossbow` | 15 | 1.25 | 300 | 1 | 0 | 15 | - |
| [Dual Pistols](Dual_Pistols.md) | `DualPistols` | 8 | 0.2 | 750 | 0.75 | 0 | 5 | - |
| [Dual Shotguns](Dual_Shotguns.md) | `DualShotguns` | 16 | 0.1 | 400 | 0.175 | 0 | 5 | - |
| [Flamethrower](Flamethrower.md) | `Flamethrower` | 2 | 2.5 | 150 | 0.66 | 0.5 | 15 | pierces 3, proximity 2.5 m, leaves Flamethrower area (15% chance) |
| [Ice Staff](Ice_Staff.md) | `IceStaff` | 12 | 2.5 | 100 | 1 | 0 | 50 | leaves IceStaff area (25% chance) |
| [LMG](LMG.md) | `LMG` | 12 | 0.15 | 600 | 0.75 | 0 | 5 | - |
| [Laser Cannons](Laser_Cannons.md) | `LaserCannons` | 4 | 0.2 | 1000 | 0.33 | 0 | 10 | - |
| [Lightning Scepter](Lightning_Scepter.md) | `LightningScepter` | 3 | 3.25 | 65 | 1.5 | 2 | 50 | bounces 1 (keeps 75% speed), proximity 3.25 m |
| [Marksman Rifle](Marksman_Rifle.md) | `MarksmanRifle` | 15 | 0.5 | 1000 | 0.75 | 0 | 10 | - |
| [Minigun](Minigun.md) | `Minigun` | 3 | 0.1 | 500 | 0.5 | 0 | 5 | - |
| [Orb Launcher](Orb_Launcher.md) | `OrbLauncher` | 15 | 0.5 | 160 | 1 | 0 | 25 | - |
| [Poison Cannon](Poison_Cannon.md) | `PoisonCannon` | 4 | 12.5 | 100 | 2 | 0.66 | 25 | explodes when time runs out, leaves PoisonCannon area |
| [Popcorn Shotgun](Popcorn_Shotgun.md) | `PopcornShotgun_Kernel` | 1 | 1 | 300 | 0.75 | 0 | 25 | spawns 1 PopcornShotgun_Popcorn |
| [Proc Generator](Proc_Generator.md) | `ProcGenerator` | 1 | 0.5 | 50 | 1.5 | 0 | 15 | - |
| [Rocket Launcher](Rocket_Launcher.md) | `RocketLauncher` | 150 | 15 | 200 | 1.5 | 0 | 25 | explodes when time runs out |
| [SMG](SMG.md) | `SMG` | 2 | 0.1 | 750 | 0.5 | 0 | 5 | - |
| [Seagle](Seagle.md) | `Seagle` | 28 | 0.5 | 850 | 0.75 | 0 | 10 | - |
| [Shrapnel Shotgun](Shrapnel_Shotgun.md) | `ShrapnelShotgun` | 12 | 5 | 150 | 2 | 0 | 25 | explodes when time runs out |
| [Sniper](Sniper.md) | `Sniper` | 150 | 0.25 | 1000 | 0.75 | 0 | 10 | pierces 4 |
| [Popcorn Shotgun](Popcorn_Shotgun.md) (popped kernel), [Popcorn Shot](Popcorn_Shot.md) | `PopcornShotgun_Popcorn` | 75 | 16 | 75 | 1.75 | 9 | 25 | explodes when time runs out, harmless first 0.2 s |

Damage, radius and speed are base values. Several weapons also start with a weapon mod that changes their shots (see each weapon's page).

## Ability projectiles

| Used by | Projectile | Damage | Radius (m) | Speed (m/s) | Lifetime (s) | Gravity | Size | Special |
|---|---|---|---|---|---|---|---|---|
| [Air Strike](Air_Strike.md) | `AirStrike` | 1250 | 30 | 4 | 5 | 2 | 50 | explodes when time runs out, hits through walls, ignores armor and shields, knockback 5000, accelerates (x2) |
| [Black Hole](Black_Hole.md) | `BlackHole` | 30 | 0 | 100 | 0.66 | 0 | 16 | proximity 5 m, explodes when time runs out, leaves AbilityBlackHole area |
| [Boomerang](Boomerang.md) | `Boomerang` | 25 | 15 | 150 | 4 | 1 | 200 | pierces 99, bounces 99 (keeps 100% speed), proximity 15 m, explodes when time runs out, returns |
| [Electro Globe](Electro_Globe.md) | `ElectroGlobe` | 75 | 15 | 20 | 4 | 0 | 16 | pierces 99, proximity 15 m x0.1, explodes when time runs out, 50 lightning stacks, leaves ElectroGlobe area |
| [Grappling Hook](Grappling_Hook.md) | `GrapplingHook` | 10 | 0 | 250 | 2 | 3 | 50 | proximity 5 m, explodes when time runs out, sticks to enemies, grapples |
| [Grenade](Grenade.md) | `Grenade` | 250 | 15 | 85 | 2.5 | 1.2 | 33 | explodes when time runs out |
| [Ice Blast](Ice_Blast.md) | `IceBlast` | 15 | 7.5 | 100 | 0.66 | 0 | 16 | proximity 5 m, explodes when time runs out, 50 ice stacks, leaves IceBlast area |
| [Laser Beam](Laser_Beam.md) | `LaserBeam` | 30 | 5 | 200 | 2.5 | 0 | 20 | explodes when time runs out, leaves LaserBeam area |
| [Tornado](Tornado.md) | `Tornado` | 10 | 0 | 20 | 5 | 0.01 | 200 | pierces 99, bounces 9 (keeps 45% speed), proximity 15 m, explodes when time runs out, makes nearby projectiles orbit, passes through destructibles, knocks upward, knockback 2000 |

## Projectiles from items

Base data of the extra projectiles that weapon mods, ability mods and perks create. The item itself often sets the damage or count (for example [Reload Arc](Reload_Arc.md)'s damage comes from its level), so check the item's page.

| Used by | Projectile | Damage | Radius (m) | Speed (m/s) | Lifetime (s) | Gravity | Size | Special |
|---|---|---|---|---|---|---|---|---|
| [Time Bolt](Time_Bolt.md) | `TimeBolt` | 60 | 0.5 | 100 | 1 | 0 | 25 | explodes when time runs out |
| [Ultra Shot](Ultra_Shot.md) | `UltraShot` | 40 | 0.5 | 100 | 1 | 0 | 25 | explodes when time runs out |
| [Reload Arc](Reload_Arc.md) | `ReloadArc` | 100 | 15 | 85 | 2 | 0 | 50 | explodes when time runs out |
| [Link Shot](Link_Shot.md) | `Link` | 50 | 5 | 50 | 1.5 | 0 | 16 | explodes when time runs out |
| [Drill Shot](Drill_Shot.md) | `Drill` | 4 | 0 | 100 | 1.5 | 0 | 16 | pierces 99, proximity 2.5 m, explodes when time runs out, accelerates (x-5) |
| [Bubble Shot](Bubble_Shot.md), [Bubble Blast](Bubble_Blast.md) | `Bubble` | 3 | 0 | 5 | 2 | 0 | 50 | pierces 99, bounces 99 (keeps 100% speed), proximity 2.5 m, explodes when time runs out, moves chaotically |
| [Pumpkin Shot](Pumpkin_Shot.md) | `Pumpkin` | 100 | 7.5 | 40 | 2.5 | 2 | 50 | bounces 10 (keeps 200% speed), explodes when time runs out, homing |
| [Dagger Arc](Dagger_Arc.md), [Dagger Blast](Dagger_Blast.md), [Dagger Dash](Dagger_Dash.md) | `Dagger` | 5 | 0 | 50 | 1.5 | 0 | 16 | pierces 99, bounces 99 (keeps 100% speed), proximity 2.5 m, explodes when time runs out |
| [Tornado Shot](Tornado_Shot.md) | `TornadoShot` | 10 | 0 | 20 | 3.5 | 0 | 25 | pierces 99, bounces 3 (keeps 100% speed), proximity 5 m, explodes when time runs out, passes through destructibles, knocks upward, knockback 2000 |
| [Piercing Wave](Piercing_Wave.md) | `PiercingWave` | 8 | 0 | 30 | 3 | 0 | 16 | pierces 99, proximity 4 m, explodes when time runs out |
| [Arcane Blast](Arcane_Blast.md) | `ArcaneBlast` | 6 | 0 | 75 | 1.5 | 0 | 16 | pierces 99, proximity 2.5 m, explodes when time runs out |
| [Shotgun Blast](Shotgun_Blast.md) | `Shotgun` | 40 | 0.1 | 150 | 0.75 | 0 | 5 | explodes when time runs out |
| [Mace Shot](Mace_Shot.md) | `MaceBall` | 6 | 0 | 30 | 3 | 1 | 50 | pierces 99, bounces 99 (keeps 100% speed), proximity 2.5 m, explodes when time runs out |
| [Firework Shot](Firework_Shot.md), [Firework Explosion](Firework_Explosion.md) | `Firework` | 50 | 7.5 | 50 | 3 | 0 | 50 | explodes when time runs out, moves chaotically |
| (firework burst) | `FireworkExplosion` | 50 | 7.5 | 50 | 3 | 0 | 50 | explodes when time runs out, homing, moves chaotically |
| [Thorn Shot](Thorn_Shot.md), [Thorn Explosion](Thorn_Explosion.md) | `Thorn` | 3 | 0 | 150 | 3 | 0 | 10 | proximity 1.5 m, explodes when time runs out, sticks to enemies, homing |
| [Beam Shot](Beam_Shot.md) | `Beam` | 0 | 0 | 10 | 5 | 0 | 50 | pierces 99, explodes when time runs out, carries a beam, accelerates (x-0.5) |
| [Spark Shot](Spark_Shot.md), [Spark Explosion](Spark_Explosion.md) | `Spark` | 4 | 0 | 50 | 1.5 | 4 | 50 | pierces 99, bounces 99 (keeps 100% speed), proximity 2 m, explodes when time runs out |
| [Proximity Barrage](Proximity_Barrage.md) | `ProximityBarrage` | 75 | 2.5 | 35 | 2.5 | 0 | 25 | explodes when time runs out, homing, moves chaotically |
| [Homing Blades](Homing_Blades.md) | `HomingBlade` | 3 | 0 | 25 | 2.5 | 0 | 16 | pierces 99, proximity 4 m, explodes when time runs out, homing |
| [Bomb Shot](Bomb_Shot.md), [Bomb Explosion](Bomb_Explosion.md) | `Bomb` | 100 | 12.5 | 20 | 1 | 2.4 | 50 | explodes when its 1 s lifetime ends, also on the ground (the 2.5 s landing fuse never gets that far) |
| [Torpedo Shot](Torpedo_Shot.md) | `Torpedo` | 250 | 2.5 | 50 | 3 | 0 | 33 | launches straight up, then homes; explodes when time runs out |
| [Fireball Shot](Fireball_Shot.md) | `Fireball` | 30 | 5 | 65 | 2.5 | 0 | 50 | explodes when time runs out |
| [Sharpened Axe](Sharpened_Axe.md) | `SharpenedAxe` | 5 | 0 | 50 | 2 | 0 | 16 | proximity 4 m, explodes when time runs out |
| [Triangle Shot](Triangle_Shot.md) | `Triangle` | 200 | 7.5 | 65 | 2.5 | 0 | 33 | explodes when time runs out |
| [Spinning Blade](Spinning_Blade.md) | `SpinningBlade` | 5 | 0 | 25 | 4 | 0 | 16 | pierces 99, proximity 4 m, explodes when time runs out, homing |
| [Orbiting Scythes](Orbiting_Scythes.md) | `Scythe` | 4 | 0 | 50 | 2 | 0 | 16 | pierces 99, bounces 99 (keeps 100% speed), proximity 10 m, explodes when time runs out, orbits |
| [Sentry Turret](Sentry_Turret.md) | `SentryTurret` | 10 | 0.1 | 150 | 0.5 | 0 | 10 | - |
| [Sniper Turret](Sniper_Turret.md) | `SniperTurret` | 100 | 0.1 | 150 | 0.5 | 0 | 10 | - |
| [Mortar Turret](Mortar_Turret.md) | `MortarTurret` | 150 | 15 | 40 | 4 | 2 | 10 | - |
| [Wave Turret](Wave_Turret.md) | `WaveTurret` | 25 | 0 | 30 | 3 | 0 | 16 | pierces 99, proximity 5 m |
| [Beam Turret](Beam_Turret.md) | `BeamTurret` | 0 | 0 | 10 | 5 | 0 | 50 | pierces 99, carries a beam |

Turret damage is also scaled by the turret mod's level and [Enhanced Turrets](Enhanced_Turrets.md); see [Turrets](Turrets.md). Enemy projectiles use the same system; see [Enemy Attacks](Enemy_Attacks.md).

## See also

- [Shooting](Shooting.md) - fire rate, spread, formations, falloff
- [Weapons](Weapons.md), [Abilities](Abilities.md), [Weapon Mods](Weapon_Mods.md), [Ability Mods](Ability_Mods.md)
- [Explosions](Explosions.md), [Damage](Damage.md), [Status Effects](Status_Effects.md), [Knockback](Knockback.md)

<details><summary>Sources</summary>

Addresses are in `CrabChampions-Win64-Shipping.exe`. Projectiles are `ACrabProjectile`; the mods on a projectile are `FCrabProjectileModInfo` at +0x280.

- Init `0x140d49520` (copies data fields, owner's mod and perk arrays, lesser-type damage multiplier = level scale `0x140d49280`, final stats at `0x140d4ac4c`); weapon-mod setup for main shots and Duplicates only `0x140d45be0` (weapon damage multiplier `0x140d08090`, Sharp Shot, element rolls, Splash Damage radius); ability-mod setup `0x140d44d50`.
- Proximity / aura tick (0.05 s) `0x140d465f0` (stacks x0.05 rounded).
- Movement `0x140c7ac20` / velocity `0x140c78960` (gravity = world gravity x GravityScale; with acceleration a: velocity x (1 + a x frame time), gravity x (speed - launch speed) / (10000 - launch speed)); start values and speed limit `0x140c7a460`. World gravity -2450: read from the running game. Pierced enemies are ignored for 0.1 s: timer `0x140d4db60`.
- Hit `0x140d4c090` (pierce, glue 0.5 s / 1 s, landing fuse timer +0x450, on-hit spawns); explode `0x140d46990` (rocket jump: radius > 400, within 1000 units, launch 7500; extra projectiles in a 25 x (1 - Grip Tape) degree cone; lesser projectiles skip mod spawns); damage `0x140d46430` (Streak / Efficient Shot for main shots only).
- Split Shot copies `0x140d4d510` / `0x140d4e350`; Scatter / Targeting copies in `0x140d4c090`.
- Tables: data/projectiles.json.

</details>
