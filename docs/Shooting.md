# Shooting

How your weapon fires: fire rate, magazine and reload, spread, recoil, aiming, formations (several projectiles per shot), damage falloff with distance, and the items that change each of these. What happens to a shot after it leaves the gun is on [Projectiles](Projectiles.md).

All numbers come from the game's weapon data and its code (see Sources at the end). Names in `code font` are the weapon data fields shown on each [weapon](Weapons.md) page. Distances: 100 units = 1 m.

## One shot, step by step

1. **Press fire.** If you fired recently, the game waits until the normal time between shots has passed, so clicking faster than the fire rate does nothing.
2. **Can you shoot?** You cannot shoot while frozen (carrying [ice](Status_Effects.md#ice) stacks), while eliminated, while reloading, or with an empty magazine. An empty click plays the "empty" sound.
3. **Build the formation.** The game decides how many projectiles this shot fires and where (see [Formations](#formations)), rolling chance-based formation mods such as [Double Shot](Double_Shot.md).
4. **Spawn the projectiles.** Each one gets a start point, a direction and a random spread (see [Spread](#spread) and [Where shots come from](#where-shots-come-from)).
5. **Roll extra projectiles** from chance-based [weapon mods](Weapon_Mods.md) such as [Fireball Shot](Fireball_Shot.md).
6. **Grow the spread** and **kick the camera** (recoil).
7. **Use 1 ammo** (unless something prevents it, see [Ammo](#magazine-reload-and-ammo)).
8. **Schedule the next shot** if you still hold the trigger. If the magazine is now empty, the reload starts by itself 0.25 s later.

## Fire modes and fire rate

There are two fire modes:

- **Automatic** (most weapons): while you hold the trigger, one shot every `1 / fire rate` seconds.
- **Burst** ([Burst Pistol](Burst_Pistol.md), [Burst Rifle](Burst_Rifle.md), [Poison Cannon](Poison_Cannon.md)): a burst of `ShotsPerBurst` shots, `TimeBetweenBurstShots` apart. After the last shot of the burst the weapon waits `1 / fire rate` and, if you still hold the trigger, starts the next burst. So one burst cycle takes `(ShotsPerBurst - 1) x burst gap + 1 / fire rate`.

There is no semi-automatic mode; every weapon keeps firing while the trigger is held.

**Fire rate formula** (recomputed whenever your items change, and after every shot when you own [Escalating Shot](Escalating_Shot.md)):

```
multiplier = 1
           - Heavy Hitter debuff
           + Rapid Fire + Supercharged + Juiced            (buffs)
           + Escalating Shot buff x shots fired since you pressed the trigger
           + Adrenaline Amulet buff  (only during its 6 s after a kill)
           - Ring Of Power debuff
           + Turbo Ring stored bonus + Trigger Ring buff
if you own Escalating Shot: multiplier x 0.66
multiplier = at least 0.05
shots per second = min(multiplier x BaseFireRate, 500)
time between burst shots = max(TimeBetweenBurstShots / multiplier, 0.01 s)
```

All bonuses add together before multiplying (so +12% and +25% make +37%). The Escalating counter resets when you release the trigger or reload. It has no cap of its own; only the global cap of 500 shots per second limits it. Links: [Heavy Hitter](Heavy_Hitter.md), [Rapid Fire](Rapid_Fire.md), [Supercharged](Supercharged.md), [Juiced](Juiced.md), [Adrenaline Amulet](Adrenaline_Amulet.md), [Ring Of Power](Ring_Of_Power.md), [Turbo Ring](Turbo_Ring.md), [Trigger Ring](Trigger_Ring.md).

## Magazine, reload and ammo

**Magazine size**

```
magazine = BaseClipSize x (1 + Big Mag buff - High Caliber debuff), rounded, at least 1
with Ammo Cache: x 2
```

([Big Mag](Big_Mag.md), [High Caliber](High_Caliber.md), [Ammo Cache](Ammo_Cache.md).) No current weapon has an infinite magazine (the `bInfiniteClipSize` flag exists but is off for all of them).

**Reload**

```
reload time = ReloadDuration x max(0.33, 1 - Juiced buff - Adrenaline Amulet buff - Ring Of Reloading buff)
```

- So reload can never be faster than 33% of the base time.
- [Adrenaline Amulet](Adrenaline_Amulet.md)'s reload bonus is **always on** in the code (only its fire-rate bonus waits for a kill). Not tested in game.
- The reload animation plays for the reload time; the magazine refills **0.25 s after** it ends. Then you can fire at once.
- When you empty the magazine by shooting, the reload starts by itself **0.25 s** after the last shot. You can also reload by hand at any time the magazine is not full.
- Finishing a reload also resets your spread to 0.
- Starting a reload triggers reload effects: [Reload Arc](Reload_Arc.md), [Sonic Boom](Sonic_Boom.md) and the [Seagle](Seagle.md)'s blast. [Ammo Ring](Ammo_Ring.md) makes dashing reload your weapon.

**Ammo use.** Each shot uses 1 ammo, however many projectiles it fires. No ammo is used during [All You Can Eat](All_You_Can_Eat.md)'s time after a kill. [Efficient Shot](Efficient_Shot.md) can give 1 ammo back when a main shot hits (see [Projectiles](Projectiles.md#main-shots-and-lesser-projectiles)).

## Spread

Spread is a random cone around your aim direction. The number is the **full width of the cone in degrees**; each projectile picks a random direction inside it (so up to half the number away from the centre).

```
spread scale = (1 + Blind Fire debuff) x (1 - Grip Tape buff)      (x 0.5 for AboveCrosshair weapons)
base cone    = BaseSpread x spread scale   (+ 2.5° with Firepower)
firing spread: after each shot  += FiringSpreadIncrement x spread scale, never above MaxSpread
               every 0.1 s       -= SpreadRecovery, never below 0
               after a reload    = 0
cone = (base cone + firing spread) x SlidingSpreadMultiplier (if sliding) x AimingSpreadMultiplier (if aiming)
```

- Recovery runs 10 times a second, so a weapon recovers `10 x SpreadRecovery` degrees per second.
- All weapons have `SlidingSpreadMultiplier` 2: sliding doubles your spread. The aiming multiplier differs per weapon (0.01 for [Sniper](Sniper.md) and [Marksman Rifle](Marksman_Rifle.md), 0.8 for [Minigun](Minigun.md); see the table below).
- [Grip Tape](Grip_Tape.md) is capped at 100%, which removes spread (and recoil) completely. [Blind Fire](Blind_Fire.md) widens it.
- Only main shots get this spread. Extra projectiles from weapon mods fly straight, except [Shotgun Blast](Shotgun_Blast.md) pellets (a fixed 10° cone).
- [Ice Staff](Ice_Staff.md) works differently: see below.

## Recoil

Every shot kicks the camera:

```
recoil scale = (1 + min(Recoil Shot debuff, 5)) x (1 - Grip Tape buff)
upward kick  = random between 0.5 and 1.0 x VerticalRecoil x recoil scale
sideways kick = random between -1 and +1 x HorizontalRecoil x recoil scale
```

The kick is applied smoothly: it fades at `RecoilInterpSpeed`, while a recovery pull at `RecoilRecoveryInterpSpeed` brings the camera back. Over time the two cancel out, so **the camera returns to where you were aiming**; recoil only throws off quick follow-up shots. [Recoil Shot](Recoil_Shot.md) raises recoil, [Grip Tape](Grip_Tape.md) lowers it.

## Aiming

- Aiming multiplies spread by the weapon's `AimingSpreadMultiplier`.
- It zooms the camera: field of view x0.85 for every weapon except the Sniper (x0.5).
- **Arc formations tighten while aiming:** SmallArc becomes SmallArcTightSpread (±10° to ±2.5°) and LargeArc becomes LargeArcTightSpread (±15° to ±3°). This affects the [Crossbow](Crossbow.md), the [Lightning Scepter](Lightning_Scepter.md) and [Arc Shot](Arc_Shot.md).
- Aiming is also the condition for [Steady Shot](Steady_Shot.md) and [Full Focus](Full_Focus.md); [Trick Shot](Trick_Shot.md) wants the opposite (hip-fire).
- Dual-wield weapons cannot aim (see below).

## Where shots come from

**Start point (`ShotSpawnType` Muzzle).** Shots start at the gun: either the weapon's root, 0.25 m forward and 0.15 m up (`bFireFromRoot`, most weapons), or the muzzle socket of its mesh ([Arcane Wand](Arcane_Wand.md), [Lightning Scepter](Lightning_Scepter.md)). The game traces a line from the camera through the crosshair (up to 500 m) and aims each shot from the muzzle at the point it hits, so shots land where the crosshair points even though the gun is off to the side. If nothing is hit, shots fly parallel to the camera.

With [Portal Amulet](Portal_Amulet.md), shots start at the nearest enemy within 200 m instead of at your gun.

**AboveCrosshair ([Ice Staff](Ice_Staff.md) only).** The game finds the point under your crosshair (sphere trace, up to 500 m), and spawns the shot 25 m above it (lower if something is in the way), falling straight down. There is no cone spread; instead each shot is shifted sideways by a random amount up to ±(firing spread x 0.5 m) in each direction, so the first shot lands exactly on target. AboveCrosshair weapons also halve the spread scale (and formation angles). With Portal Amulet, Ice Staff shots are fired from the nearest enemy like a normal weapon.

**Direction (`ShotDirType`).**

- **CameraDir** (most weapons): straight along your aim.
- **LobDir** ([Arcane Wand](Arcane_Wand.md), [Lightning Scepter](Lightning_Scepter.md)): your aim is bent upward. The game traces 50 m ahead; the farther the hit (or if nothing is hit), the more it bends, up to 25% of the way to straight up (about 18° above a level aim). A target 25 m away gets about 8°. Gravity then brings the shot down.

**Self knockback.** Weapons have a `SelfKnockbackStrength` that would push you backwards on every shot (strength x 1500), but it is 0 for every current weapon. The [Seagle](Seagle.md)'s knockback comes from its reload blast instead (strength 2500).

## Formations

A **formation** is the pattern of projectiles one shot fires. Each entry has a sideways offset and an up offset (multiplied by the spacing) and, for arcs and rings, a turn angle.

```
spacing = FormationSpacing x spread scale
```

Shots without a turn angle do not fly exactly parallel: each one aims at the point `FormationExpansionDampening` units straight ahead of its own offset start, so they drift apart by `atan(offset / dampening)`. A big dampening keeps them close together. Example: [Marksman Rifle](Marksman_Rifle.md) bullets are 5 units apart with dampening 250, so they separate by about 1.1°.

| Formation | Shots | Pattern (offsets in spacing units) |
|---|---|---|
| Single | 1 | centre |
| Double | 2 | -1, +1 sideways |
| Triple | 3 | -1, 0, +1 sideways |
| Quad | 4 | -1, -0.5, +0.5, +1 sideways |
| SmallCluster / MediumCluster / LargeCluster | 3 / 6 / 12 | all at the centre (only spread separates them) |
| SmallArc | 3 | turned -10°, 0°, +10° |
| SmallArcTightSpread | 3 | -2.5°, 0°, +2.5° |
| MediumArcTightSpread | 5 | -2°, -1°, 0°, +1°, +2° |
| LargeArc | 7 | -15° to +15°, 5° apart |
| LargeArcTightSpread | 7 | -3° to +3°, 1° apart |
| TripleArc | 21 | three rows (down, centre, up) of LargeArc |
| Box | 4 | four corners (±1, ±1) |
| Triangle | 7 | triangle outline |
| X | 5 | four corners and the centre |
| Square | 9 | 3 x 3 grid |
| LargeSquare | 17 | 3 x 3 grid plus 8 points at distance 2 |
| Circle | 9 | circle of radius 1, every 40° |
| LargeCircle | 18 | circles of radius 1 and 2 |
| Line | 5 | vertical line, -2 to +2 |
| Cross | 9 | vertical and horizontal lines |
| Ring / MediumRing / LargeRing | 4 / 16 / 32 | fired in all directions around you (90°, 22.5°, 11.25° apart) |
| Random | varies | one of the formations from Double to LargeRing, picked at random each time |

Arc and ring angles are multiplied by an angle scale (the spread scale for the weapon's own formation and for the fans of [Arc Shot](Arc_Shot.md), [Dagger Arc](Dagger_Arc.md), [Piercing Wave](Piercing_Wave.md), [Arcane Blast](Arcane_Blast.md), [Mace Shot](Mace_Shot.md) and [Sharpened Axe](Sharpened_Axe.md); 1 for the others), so [Grip Tape](Grip_Tape.md) narrows a [Crossbow](Crossbow.md) fan.

**Formation mods.** On every shot the game rolls each chance-based formation mod you own. Every one that succeeds adds its formation:

| Mod | Adds | Spacing |
|---|---|---|
| [Double Shot](Double_Shot.md) | Double (+2 shots) | weapon spacing |
| [Triple Shot](Triple_Shot.md) | Triple (+3) | weapon spacing |
| [Arc Shot](Arc_Shot.md) | LargeArc (+7) | weapon spacing |
| [X Shot](X_Shot.md) | X (+5) | weapon spacing x 4 |
| [Square Shot](Square_Shot.md) | Square (+9) | weapon spacing x 10 |

- If at least one mod triggers and the weapon's own formation is Single, the single centre shot is replaced (Double Shot gives 2 shots, not 3).
- If the weapon has its own formation (for example the [Marksman Rifle](Marksman_Rifle.md)'s Triple), it is added as well: Triple + Double Shot = 5 shots.
- Several mods can trigger on the same shot; all their formations are added.
- [Firepower](Firepower.md) always adds one extra centre shot per level and +2.5° base spread.
- Because spacing comes from the weapon, mod formations look different per weapon. The [Lightning Scepter](Lightning_Scepter.md) has spacing 0, so its Double Shot copies start on top of each other.

## Dual wield

[Dual Pistols](Dual_Pistols.md), [Dual Shotguns](Dual_Shotguns.md) and [Laser Cannons](Laser_Cannons.md) put one gun in each claw. Each gun is a separate weapon with its **own magazine, spread, recoil and reload**. The fire button fires one gun and the aim button fires the other, so you cannot aim with these weapons. On a controller the two are swapped, so the right trigger fires the same gun as the right mouse button. The game switches by itself when it sees a controller button. Holding both doubles the damage. Damage falloff uses the first gun's numbers (both guns are identical anyway).

## Chamber clearing

[Sniper](Sniper.md) (0.25 s) and [Popcorn Shotgun](Popcorn_Shotgun.md) (0.5 s) play a bolt or pump animation and sound a moment after each shot (`PostFireClearChamberDelay`). It is only cosmetic: it does not slow firing.

## Damage falloff with distance

**Bullet falloff.** Hits with a small damage radius (199 units or less, i.e. most bullets) lose damage with the distance between you and the point of impact:

```
range scale = 1 + 1.5 x Fast Shot buff                     (Fast Shot buff = 0.25 per level)
a = (distance² - range scale x Min²) / (range scale x (Max² - Min²)), clamped to 0..1
damage x (1 - 0.5 x a)
```

- `Min` and `Max` are the weapon's `MinDistanceDamageFalloff` / `MaxDistanceDamageFalloff`. Up to Min you deal full damage; at Max and beyond you deal **50%** (the minimum).
- The game compares **squared** distances, so damage drops slowly just past Min and faster near Max. Example [Auto Rifle](Auto_Rifle.md) (40 to 250 m): 100 m = 93%, 145 m = 84%, 200 m = 69%, 250 m = 50%.
- [Fast Shot](Fast_Shot.md) multiplies the squared distances, so the range grows by the square root: x1.17 at level 1, x1.32 at level 2, x1.46 at level 3.
- It only applies to damage dealt by players (enemies have no falloff) and uses the numbers of your weapon, so it also covers other small hits you cause, such as extra projectiles from weapon mods. Hazard damage is never affected.
- The distance is measured from your crab (not the gun) to the hit point.
- [Sweet Spot](Sweet_Spot.md) removes it.

**Explosion falloff.** Hits with a radius over 199 units are treated as explosions instead and ignore the weapon's falloff range. Damage goes from 100% within 1 m of the centre down to **25%** at the edge of the radius (knockback down to 50%). [Sweet Spot](Sweet_Spot.md) removes this too. See [Explosions](Explosions.md).

![Distance damage falloff (bullet hits)](img/weapons_falloff.svg)

## Weapon mod trigger roll multiplier

Every weapon has a `WeaponModTriggerRollMultiplier`. It multiplies the trigger chance of every chance-based [weapon mod](Weapon_Mods.md) fired from that weapon (formation mods, extra-projectile mods, elemental and on-hit mods):

```
chance % = mod chance x (1 + Lucky Shot buff + Dice Shot buff) x WeaponModTriggerRollMultiplier
the mod triggers if chance >= 100, otherwise if a random number 0-100 is below it
```

Slow weapons get big multipliers so they trigger mods about as often per second as fast ones: x7 for [Sniper](Sniper.md) and [Rocket Launcher](Rocket_Launcher.md), x1 for [SMG](SMG.md) and [LMG](LMG.md). The [Proc Generator](Proc_Generator.md) has x100, so any mod with at least 1% chance always triggers. [Ring Of Favoritism](Ring_Of_Favoritism.md) can add to the bonus. [Knockback Shot](Knockback_Shot.md) also scales with this multiplier.

## All weapons compared

Base values, before any items. "DPS firing" = projectiles per shot x damage x shots per second, assuming every projectile hits and no falloff. "DPS with reloads" = damage of a full magazine / (time to empty it + 0.25 s + reload time + 0.25 s). Several weapons deal most of their damage in other ways (proximity damage, burning ground, poison clouds); see each weapon's page.

| Weapon | Mode | Projectiles x damage | Shots/s | Mag | Reload (s) | DPS firing | DPS with reloads | Falloff (m) | Base spread | Aim spread | Mod roll |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Arcane Wand](Arcane_Wand.md) | Auto | 25 | 2 | 8 | 1.25 | 50 | 38.1 | explosion | 0.2° | x0.4 | x5.5 |
| [Auto Rifle](Auto_Rifle.md) | Auto | 15 | 10 | 40 | 1.25 | 150 | 106.2 | 40 to 250 | 1° | x0.4 | x2.5 |
| [Auto Shotgun](Auto_Shotgun.md) | Auto | 6 x 8 | 4 | 12 | 1.25 | 192 | 128 | 5 to 100 | 3° | x0.33 | x3.5 |
| [Blade Launcher](Blade_Launcher.md) | Auto | 10 | 3 | 9 | 1.25 | 30 | 20.4 | explosion | 4° | x0.4 | x5 |
| [Burst Pistol](Burst_Pistol.md) | Burst of 5 | 10 | 11.11 | 35 | 1 | 111.1 | 79.5 | 50 to 250 | 1.5° | x0.25 | x4 |
| [Burst Rifle](Burst_Rifle.md) | Burst of 3 | 3 | 6.21 | 30 | 1 | 18.6 | 15 | 50 to 250 | 0.2° | x0.4 | x2.5 |
| [Cluster Launcher](Cluster_Launcher.md) | Auto | 6 x 9 | 2.25 | 8 | 1.75 | 121.5 | 80.6 | explosion | 10° | x0.4 | x4 |
| [Crossbow](Crossbow.md) | Auto | 7 x 15 | 2 | 12 | 1 | 210 | 180 | 75 to 250 | 0.5° | x0.1 | x5 |
| [Dual Pistols](Dual_Pistols.md) | Auto, dual | 8 | 6 | 20 | 1 | 48 per gun | 34.3 per gun | 40 to 160 | 1° | can't aim | x4 |
| [Dual Shotguns](Dual_Shotguns.md) | Auto, dual | 6 x 16 | 1.2 | 5 | 1 | 115.2 per gun | 99.3 per gun | 10 to 60 | 4° | can't aim | x4 |
| [Flamethrower](Flamethrower.md) | Auto | 2 | 12 | 40 | 1.25 | 24 | 16 | explosion | 2° | x0.4 | x2.875 |
| [Ice Staff](Ice_Staff.md) | Auto | 12 | 10 | 25 | 1.25 | 120 | 72.3 | explosion | 1° | x0.33 | x3.5 |
| [LMG](LMG.md) | Auto | 12 | 6.5 | 64 | 1.75 | 78 | 64.3 | 50 to 250 | 5° | x0.1 | x1 |
| [Laser Cannons](Laser_Cannons.md) | Auto, dual | 4 | 16 | 50 | 1.25 | 64 per gun | 41.6 per gun | 50 to 200 | 0.2° | can't aim | x1.5 |
| [Lightning Scepter](Lightning_Scepter.md) | Auto | 3 x 3 | 7 | 25 | 2 | 63 | 38 | explosion | 5° | x0.4 | x3 |
| [Marksman Rifle](Marksman_Rifle.md) | Auto | 3 x 15 | 2.75 | 12 | 1.25 | 123.8 | 93.9 | 100 to 500 | 2° | x0.01 | x5 |
| [Minigun](Minigun.md) | Auto | 3 | 16.5, rising | 200 | 2.25 | 49.5, rising | 64 | 50 to 250 | 0.1° | x0.8 | x1.5 |
| [Orb Launcher](Orb_Launcher.md) | Auto | 15 | 15 | 42 | 1 | 225 | 148.8 | 10 to 140 | 1.5° | x0.6 | x2 |
| [Poison Cannon](Poison_Cannon.md) | Burst of 3 | 4 | 1.36 | 6 | 2.5 | 5.5 | 4.4 | explosion | 15° | x0.4 | x5 |
| [Popcorn Shotgun](Popcorn_Shotgun.md) | Auto | 5 x 1 | 0.65 | 6 | 2.5 | 247 (with popcorn) | 213 (with popcorn) | 50 to 250 | 5° | x0.4 | x4 |
| [Proc Generator](Proc_Generator.md) | Auto | 1 | 8 | 22 | 1.25 | 8 | 5 | 50 to 250 | 4° | x0.4 | x100 |
| [Rocket Launcher](Rocket_Launcher.md) | Auto | 150 | 0.6 | 5 | 1.75 | 90 | 84.1 | explosion | 0.1° | x0.4 | x7 |
| [SMG](SMG.md) | Auto | 2 | 16 | 40 | 0.75 | 32 | 21.7 | 50 to 250 | 3° | x0.4 | x1 |
| [Seagle](Seagle.md) | Auto | 28 | 4 | 10 | 2 | 112 | 58.9 (94 with reload blast) | 50 to 250 | 2° | x0.25 | x4 |
| [Shrapnel Shotgun](Shrapnel_Shotgun.md) | Auto | 12 x 12 | 1.25 | 12 | 2.5 | 180 | 146.4 | explosion | 15° | x0.4 | x5 |
| [Sniper](Sniper.md) | Auto | 150 | 0.9 | 6 | 2 | 135 | 111.7 | 1000 to 2000 | 1° | x0.01 | x7 |

![Base hit damage per second (no items, every shot hits, no falloff)](img/weapons_base_dps.svg)

## Items that change shooting

| Stat | Items |
|---|---|
| Fire rate | [Rapid Fire](Rapid_Fire.md), [Supercharged](Supercharged.md), [Juiced](Juiced.md), [Escalating Shot](Escalating_Shot.md), [Adrenaline Amulet](Adrenaline_Amulet.md), [Turbo Ring](Turbo_Ring.md), [Trigger Ring](Trigger_Ring.md) (up); [Heavy Hitter](Heavy_Hitter.md), [Ring Of Power](Ring_Of_Power.md) (down) |
| Magazine | [Big Mag](Big_Mag.md), [Ammo Cache](Ammo_Cache.md) (up); [High Caliber](High_Caliber.md) (down) |
| Reload | [Juiced](Juiced.md), [Ring Of Reloading](Ring_Of_Reloading.md), [Adrenaline Amulet](Adrenaline_Amulet.md); [Ammo Ring](Ammo_Ring.md) (dash to reload) |
| Ammo use | [All You Can Eat](All_You_Can_Eat.md), [Efficient Shot](Efficient_Shot.md) |
| Spread | [Grip Tape](Grip_Tape.md) (less); [Blind Fire](Blind_Fire.md), [Firepower](Firepower.md) (more) |
| Recoil | [Grip Tape](Grip_Tape.md) (less); [Recoil Shot](Recoil_Shot.md) (more) |
| Projectiles per shot | [Double Shot](Double_Shot.md), [Triple Shot](Triple_Shot.md), [Arc Shot](Arc_Shot.md), [X Shot](X_Shot.md), [Square Shot](Square_Shot.md), [Firepower](Firepower.md) |
| Falloff | [Fast Shot](Fast_Shot.md) (longer), [Sweet Spot](Sweet_Spot.md) (none) |
| Mod trigger chance | [Lucky Shot](Lucky_Shot.md), [Dice Shot](Dice_Shot.md), [Ring Of Favoritism](Ring_Of_Favoritism.md) |
| Shot origin | [Portal Amulet](Portal_Amulet.md) |
| On reload | [Reload Arc](Reload_Arc.md), [Sonic Boom](Sonic_Boom.md) |

## See also

- [Projectiles](Projectiles.md) - what happens after a shot is fired
- [Weapons](Weapons.md) - every weapon
- [Weapon Mods](Weapon_Mods.md)
- [Damage](Damage.md), [Critical Hits](Critical_Hits.md), [Explosions](Explosions.md)
- [Movement](Movement.md) (sliding), [Controls](Controls.md)

<details><summary>Sources</summary>

Addresses are in `CrabChampions-Win64-Shipping.exe`. Weapons are `ACrabWeapon`.

- Fire rate, magazine: `UpdateWeaponStats` `0x140d4eb00` (Heavy Hitter debuff, Rapid Fire, Escalating Shot x shots, Supercharged, Juiced; Adrenaline Amulet only while active `0x140cf6390`; Ring of Power debuff; Turbo Ring AccumulatedBuff; Trigger Ring; x0.66 with Escalating Shot; min 0.05; interval 1 / min(mult x BaseFireRate, 500); burst gap max(gap / mult, 0.01); mag max(1, round(BaseClipSize x (1 + Big Mag - High Caliber))) x2 Ammo Cache).
- Fire / timing: `Fire` `0x140d4f410`, `StartFire` `0x140d52b60`, `StopFire` `0x140d52ee0` (resets the Escalating counter), can-act check `0x140c98830` (frozen / eliminated).
- Reload: start `0x140d52dd0` (auto 0.25 s after empty), time `0x140d50ef0` (Juiced, Adrenaline Amulet with no active check, Ring of Reloading; min 0.33), finish `0x140d52f80` -> `0x140d4ea30` (0.25 s later; ammo full, spread 0). Reload effects `0x140d53320` (Reload Arc, Seagle blast).
- Ammo: `0x140d53580` (All You Can Eat, infinite clip flag). Efficient Shot `0x140d4ead0`.
- Spread / formations: `BuildShotFormation` `0x140d4ee40`, formation table `0x140d18090`, spawn shots `0x140d51ba0`, shot direction `0x140d50660`, sliding / aiming multiplier `0x140d50a60`, muzzle `0x140d50120` (Portal Amulet 200 m).
- Falloff: area function `0x140d0fc30` (squared distances from the causer's root, factor 1 + 1.5 x Fast Shot; weapon falloff squares stored by `0x140d513d0`).
- Mod rolls: `0x140d15470` via `0x140d50b50` (`WeaponModTriggerRollMultiplier`).
- Dual wield: fire `0x140cfea10`, aim `0x140cfe320` / `0x140cf4b90` (Weapons[0] / Weapons[1], swapped when PlayerController+0x616 "last input was a gamepad", set in `0x140ceb950`).

</details>
