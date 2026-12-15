# Melee

Melee is your third attack, next to your [weapon](Weapons.md) and [ability](Abilities.md). It hits everything around your melee weapon, has a cooldown, and can be changed by [melee mods](Melee_Mods.md). There are 6 [melee weapons](Melee_Weapons.md).

## How a melee attack works, step by step

1. **Press melee.** Nothing happens unless the melee cooldown is exactly ready. If you are aiming, aiming stops.
2. **Cooldown starts.** `cooldown = max(0.025 s, weapon cooldown x (1 + 0.4 x Iron Claws level) x 0.8^Blender level)` (see [Iron Claws](Iron_Claws.md), [Blender](Blender.md)).
3. **Animation and launch.** The swing animation plays. Weapons with a launch push you right away: [Katana](Katana.md) and [Baseball Bat](Baseball_Bat.md) forward and up, [Hammer](Hammer.md) and [Pickaxe](Pickaxe.md) straight up. [Thrusters](Thrusters.md) adds a forward boost to any melee weapon.
4. **Slam (Hammer, Pickaxe only).** After a short delay you are pushed down. As soon as the ground is within 20 m below you (checked every 0.1 s), the slam animation plays. The jump itself does **no damage**: only the slam animation has a hit in it.
5. **The hit.** At set moments in the animation (see [Hit timing](#hit-timing)), a hit happens at the weapon's damage point (a socket on the weapon model). Everything that can take damage within the range is hit (see below). The [Dagger](Dagger.md) hits **5 times** per swing and the [Katana](Katana.md) **4 times**; the others once.
6. **Extras.** Hammer: damage area on the ground and a bounce back up. Pickaxe: a line of quakes. Some weapons shake the camera.
7. **End.** When the animation ends, the game turns aiming and firing back on if you still hold those buttons.

**Holding the button** attacks again exactly when the cooldown ends. **Tapping** is a little slower: the cooldown counter only counts down every 0.25 s, so a tap can wait up to 0.25 s longer.

## Hit timing

Every hit in this table is a full hit: full damage, knockback, elemental stacks and its own [crit](Critical_Hits.md) roll.

| Weapon | Hits per swing | When, after pressing the button | Damage per swing | Damage per second (holding, no items) |
|---|---|---|---|---|
| [Claw](Claw.md) | 1 | 0.10 s | 100 | 50 |
| [Dagger](Dagger.md) | **5** | 0, 0.08, 0.17, 0.25 and 0.33 s | 160 | **160** |
| [Katana](Katana.md) | **4** | 0, 0.13, 0.25 and 0.37 s | 132 | 33 |
| [Baseball Bat](Baseball_Bat.md) | 1 | 0.35 s | 25 | 5 |
| [Hammer](Hammer.md) | 1 | about 0.8 to 0.9 s (0.5 s before the slam starts, up to 0.1 s for the ground check, 0.29 s) | 150 + damage area | 25 + damage area |
| [Pickaxe](Pickaxe.md) | 1, then the quakes | about 0.7 to 0.8 s (0.4 s, up to 0.1 s, 0.28 s); the 8 quakes start with the hit and take 0.7 s | 50 + 40 per quake | 10 + quakes |

- The Hammer and Pickaxe times are for a jump from flat ground. Higher up, the slam waits until the ground is within 20 m.
- On flat ground the Hammer's hit goes off while you are still about 6 to 10 m up. Its 25 m radius reaches the ground anyway.
- Swinging again restarts the animation and drops hits that have not happened yet. With [Blender](Blender.md) level 5 or more the Dagger's cooldown is shorter than its last hit (0.33 s), so from there on it probably loses hits from the end of each swing.

The times come from the animation files of the running game; how many hits land was not counted in a fight.

## The hit

| Rule | Value |
|---|---|
| Shape | Full sphere around the weapon's damage point. Not a cone: enemies behind you are hit too. |
| Radius | weapon range x (1 + 0.2 x [Big Claws](Big_Claws.md) level) x sqrt(1 + [Magnify](Magnify.md)) x 2 with [AOE Ring](AOE_Ring.md) |
| Line of sight | Not needed: melee hits through walls. |
| Damage | weapon damage x (1 + Sharp + Iron + Time) x (1 + Brawler) |
| Damage type | Melee |
| Damage falloff | None: full damage anywhere in the radius. |
| Knockback | weapon knockback x (1 + 0.4 x [Knockback Claws](Knockback_Claws.md) level) |
| Knockback falloff | 100% within 1 m (from the closest point of the enemy's body), then down to 50% at the edge. [Sweet Spot](Sweet_Spot.md) removes it. |
| Elemental stacks | round(mod value x weapon's melee mod debuff multiplier), from [Fire](Fire_Claws.md) / [Ice](Ice_Claws.md) / [Lightning](Lightning_Claws.md) / [Poison](Poison_Claws.md) / [Arcane](Arcane_Claws.md) / [Prismatic Claws](Prismatic_Claws.md) |
| What it hits | Enemies, [destructibles](Destructibles.md), [turrets](Turrets.md), [totems](Totems.md), physics objects |

The **melee mod debuff multiplier** ("Elemental x" in the weapon table below) is only used for elemental stacks. Your [element strength](Status_Effects.md#element-strength) then multiplies the stacks again. Example with [Fire Claws](Fire_Claws.md) level 1 (25 stacks): Claw x4 = 100, Dagger x0.66 = 17, Katana x1.5 = 38, Pickaxe x2 = 50, Bat x5 = 125, Hammer x6 = 150. That is per hit: a whole Dagger swing adds 5 x 17 = 85 and a whole Katana swing 4 x 38 = 152.

### After the hit lands

A melee hit then goes through the same rules as a gun hit (see [Damage](Damage.md)):

- your global damage multiplier (perks like [Glass Cannon](Glass_Cannon.md) or [Damage Combo](Damage_Combo.md)) applies,
- it **can be a [critical hit](Critical_Hits.md)**,
- the enemy's own damage reduction, [armor](Health.md) and so on apply.

### How melee hits differ from gun hits

Your gun's shots find their targets on your own machine, which then tells the server "I hit this". Melee does not work that way. The server plays a copy of your swing and finds the targets itself when the hit moment comes, then hands the damage straight to each target. In [multiplayer](Multiplayer.md) this means a client's melee hit is placed where the server thinks the crab is.

The melee cooldown is only checked on your own machine.

## Special rules for Melee damage

Damage with the Melee type (the main hit and the [Pickaxe](Pickaxe.md)'s quakes) has extra effects:

| Rule | Effect |
|---|---|
| [Shielded](Enemy_Buffs.md) enemies | A shielded enemy ignores normal damage. A melee hit breaks the shield and still deals its damage. |
| Barrels and landmines | Explosive, homing and chaotic barrels and landmines are immune to Melee damage, so melee never sets them off. |
| "Recently meleed" | The enemy remembers when it last took melee damage. [Vampire](Vampire.md) and [Crystal Claws](Crystal_Claws.md) check for a melee hit in the last 3 s. |
| [Potent Claws](Potent_Claws.md) | Triggers on Melee damage only. |

The [Hammer](Hammer.md)'s damage area deals Lesser damage, so none of these apply to it.

A melee hit also **stops the charge** of a [Grub](Grub.md), [Elite Ramming Grub](Elite_Ramming_Grub.md) or [Immortal Snail](Immortal_Snail.md).

## Melee weapons

| Weapon | Damage per hit | Cooldown | Range | Knockback | Elemental x | Launch | Slam | Extra |
|---|---|---|---|---|---|---|---|---|
| [Claw](Claw.md) | 100 | 2 s | 20 m | 7500 | x4 | - | - | - |
| [Dagger](Dagger.md) | 32 (x5 hits) | 1 s | 12.5 m | 1000 | x0.66 | - | - | - |
| [Katana](Katana.md) | 33 (x4 hits) | 4 s | 22.5 m | 1000 | x1.5 | 25 m/s forward, 20 m/s up | - | - |
| [Baseball Bat](Baseball_Bat.md) | 25 | 5 s | 25 m | 7500 | x5 | 5 m/s forward, 15 m/s up | - | free [Knockback Claws](Knockback_Claws.md) level 3 |
| [Hammer](Hammer.md) | 150 | 6 s | 25 m | 7500 | x6 | 50 m/s up | after 0.5 s, +40 m/s down | damage area; bounce back 25 m/s up |
| [Pickaxe](Pickaxe.md) | 50 | 5 s | 7.5 m | 750 | x2 | 25 m/s up | after 0.4 s, +10 m/s down | 8 quakes out to 60 m |

Launch speeds: the forward part is added to your current speed; the upward part replaces your vertical speed.

### Hammer damage area

| | |
|---|---|
| Damage | 4 x melee damage multiplier, Lesser type, every 0.1 s |
| Lasts | 2 s |
| Radius | 7.5 m x (1 + Big Claws), then Magnify / AOE Ring |
| Needs | ground within 20 m below the hit |

### Pickaxe quakes

| | |
|---|---|
| Count | 8, one every 0.1 s |
| Positions | every 7.5 m in the direction you face, from 7.5 m to 60 m |
| Damage | 40 x melee damage multiplier, Melee type, no falloff |
| Radius | 5 m x (1 + Big Claws), then Magnify / AOE Ring |
| Knockback | 750 x (1 + Knockback Claws) + 500 |
| Needs | ground within 50 m below each point |
| Carries | elemental claw stacks (x2), Time Claws over-time damage |

## What changes melee

### Melee mods

| Mod | Effect |
|---|---|
| [Sharp Claws](Sharp_Claws.md) | +100% melee damage per level |
| [Iron Claws](Iron_Claws.md) | +300% melee damage per level, +40% cooldown per level |
| [Time Claws](Time_Claws.md) | +150% melee damage per level; 5% dealt at once, 95% over time |
| [Brawler](Brawler.md) | melee damage x(1 + level); gun damage x0.8 per level |
| [Big Claws](Big_Claws.md) | +20% melee radius per level |
| [Knockback Claws](Knockback_Claws.md) | +40% melee knockback per level |
| [Blender](Blender.md) | cooldown x0.8 per level |
| [Fire](Fire_Claws.md) / [Poison Claws](Poison_Claws.md) | 25 stacks per level x weapon multiplier |
| [Ice](Ice_Claws.md) / [Lightning](Lightning_Claws.md) / [Arcane Claws](Arcane_Claws.md) | 50 stacks per level x weapon multiplier |
| [Prismatic Claws](Prismatic_Claws.md) | 25 stacks of all five per level x weapon multiplier |
| [Potent Claws](Potent_Claws.md) | melee hit doubles all stacks on the enemy; per-enemy cooldown 10 - level s |
| [Hard Landing](Hard_Landing.md) | 15% per level: enemy explodes on knockback damage (25 m, 100 x melee damage multiplier) |
| [Crystal Claws](Crystal_Claws.md) | +75% crystals per level if meleed in the last 3 s |
| [Vampire](Vampire.md) | heal 5 per level (x1/x2/x5/x10 by enemy size) on kills meleed in the last 3 s |

### Perks and relics

| Item | Effect on melee |
|---|---|
| [Thrusters](Thrusters.md) | every melee also boosts you 35 m/s forward and 15 m/s up; at most once per second |
| [Magnify](Magnify.md) | melee radius x sqrt(1 + 30% per level) (it grows the area by its %) |
| [AOE Ring](AOE_Ring.md) | melee radius x2 |
| [Sweet Spot](Sweet_Spot.md) | no knockback falloff (melee already has no damage falloff) |
| [Time Ring](Time_Ring.md) | the over-time part of [Time Claws](Time_Claws.md) hits x2.5 |
| [Heavy Impact](Heavy_Impact.md) | more knockback damage after melee knockback |
| [Melee Specialist](Melee_Specialist.md) | melee mods appear much more often |
| Global damage perks and [crit](Critical_Hits.md) items | apply to melee hits like to any other hit |

## Parrying

There is no melee parry or block in the code. In Crab Champions "parry" means dashing right before you would be hit (see [Ring Of Parrying](Ring_Of_Parrying.md) and [Movement](Movement.md)). Melee also cannot hit or deflect enemy projectiles: projectiles cannot take damage.

## Hidden numbers

| Number | Where it is used |
|---|---|
| 0.025 s | shortest possible melee cooldown |
| 0.25 s | the cooldown counter counts down in steps of this size (holding the button skips the wait) |
| 1 m (100 units) | full knockback within this distance of the hit point |
| 50% | knockback left at the edge of the radius |
| 20 m (2000 units) x your size | slam ends when the ground is this close below you |
| 25 m/s (2500) | upward part of the Hammer's bounce after its slam |
| 3500 / 1500, 1 s | Thrusters forward / upward boost and its cooldown |
| 3 s | "recently meleed" window for Vampire and Crystal Claws |
| Claw + Blender level 13+ | the hit is dealt as soon as the swing starts |

## See also

- [Melee Weapons](Melee_Weapons.md)
- [Melee Mods](Melee_Mods.md)
- [Damage](Damage.md)
- [Knockback](Knockback.md)
- [Status Effects](Status_Effects.md)
- [Critical Hits](Critical_Hits.md)
- [Controls](Controls.md)

<details><summary>Sources</summary>

- Input / start: `0x140cefcf0` -> `0x140cf72c0` (local only; cooldown PlayerC+0xA44 must be 0; cooldown = max(0.025, Cooldown x (1 + Iron Claws debuff) x (1 - Blender buff)); Thrusters 3500 / 1500, 1 s gate PlayerC+0xA40; launch; `ServerMelee` -> `MulticastMelee` `0x140cfd130` / `0x140cf7c30`; hold-to-repeat timer `0x140cf4310`). Cooldown tick every 0.25 s `0x140d00730` (melee part; the 0xA28 field in the same tick is the ability cooldown).
- `Melee()` `0x140cfe450` (montage, slam timer; Claw + Blender level > 12 hits at once); slam `0x140cf7830`, slam ground check (2000 x scale) in `0x140d00a10`; hit notify `0x140cf0e60` -> `MeleeHit` `0x140cf2760` (authority: radial damage with no line-of-sight check, damage area, line strikes; self knockback `SlamSelfKnockbackStrength`).
- Damage info `0x140cf2fe0` (knockback x (1 + Knockback Claws), Time Claws DOT tag, elemental stacks round(buff x `MeleeModDebuffMultiplier`)); damage multiplier `0x140cf6830`; range multiplier `0x140cf6920`.
- Hit times: read from the running game (time of each `Melee` event / play rate; only the Katana has a rate other than 1, 0.85). Montages per weapon: `Montage` and `SlamMontage` in the melee weapon data assets. The jump animations `AM_Crab_Melee_Hammer` and `AM_Crab_Pickaxe_WindUp` have no `Melee` event. `AnimNotify_Melee` `0x140cf0e60` calls `MeleeHit` with no once-per-swing check.
- Pickaxe line `0x140cf7050` / `0x140cfdfb0`; strikes `0x140d1b860`, explode `0x140d1c3e0`. Hammer area `0x140d1a310`.
- Melee-type rules: Shielded break `0x140c850a0`; recent melee time enemy+0x96C, Potent Claws `0x140c85540` / cooldown `0x140d07930`; Vampire `0x140cc4c50` / `0x140cf7780`.
- Weapon data: data/melee_weapons.json (`Damage`, `Cooldown`, `Range`, `KnockbackStrength`, `MeleeModDebuffMultiplier`, `LaunchSpeed`, `LaunchHeight`, `SlamDelay`, `SlamSpeed`).

</details>
