# Movement

How the [crab](Crab.md) moves: walking, jumping (the "flip"), dashing, sliding, launch pads, water, ice and falling off the island. All numbers come from the game's data and code. Distances are in metres (100 units = 1 m).

## Quick numbers

| Move | Value |
|---|---|
| Walk speed | 10.5 m/s (1050 units/s) |
| Acceleration | 65 m/s² (6500 units/s²) |
| Ground friction | 6 (0.2 on ice) |
| Air control | 1 (full steering in the air) |
| Gravity | 58.8 m/s² (5880 units/s²: gravity scale 2.4 × world gravity 2450) |
| Highest falling speed | 100 m/s |
| Highest step | 0.25 m (25 units) |
| Steepest slope you can walk on | 60° |
| Jump (flip) | 25 m/s straight up: **5.3 m** high, 0.85 s in the air |
| Dash | 20.5 m/s in one of 4 directions + 10 m/s up |
| Dash charges | 1 (+1 per [Stamina](Stamina.md) level) |
| Dash recharge | 0.5 s per charge |
| Dash dodge window | 0.3 s |
| Slide top speed | ×2.3 walk speed (×1.3 more when sliding forward or backward) |
| Launch pad | 75 m/s along the pad's up direction: about 48 m high |

## Walking

- Your top speed is **walk speed × speed multiplier**. Base walk speed is 1050 units/s (10.5 m/s).
- You speed up at 6500 units/s², so you reach full speed in about 0.16 s.
- When you let go of the keys you stop fast: friction takes away about half your speed every 0.1 s.
- You climb steps up to 0.25 m without jumping and can walk up slopes of up to 60°.
- The game re-checks your speed and the ground under you every 0.1 s.

### Speed multiplier

The multiplier is built in this order:

1. Start at **1**. If you are frozen it is **0** (you cannot move). In water it is multiplied by the biome's water speed (0.75 on every biome).
2. On **ice** ground: **+3.25** (so 4.25× speed).
3. While **sliding**: × the slide curve (see [Sliding](#sliding)).
4. If a **banana** is active: × 2.5, and item effects below are skipped.
5. Otherwise × the item multiplier:
   `1 + Speed Demon + Ring Of Swiftness − Weightlifter − Ring Of Tankiness − Hoarder Backpack × (number of items)`, never below 0.01.
   - [Speed Demon](Speed_Demon.md): +15% per level.
   - [Ring Of Swiftness](Ring_Of_Swiftness.md): +150%.
   - [Weightlifter](Weightlifter.md): −8% per level.
   - [Ring Of Tankiness](Ring_Of_Tankiness.md): −50%.
   - [Hoarder Backpack](Hoarder_Backpack.md): −1% for every weapon mod, ability mod, melee mod, perk and relic you own.
6. The **Heavy Crab** [challenge modifier](Challenge_Modifiers.md): × 0.75.

Example: with Speed Demon level 2 you move at 1050 × 1.30 = 1365 units/s (13.65 m/s).

[Speed Is Power](Speed_Is_Power.md) turns bonus movement speed into damage.

## Jumping (the flip)

There is **no double jump**. The Jump key does two different things:

- **On the ground: a flip.** You are launched straight up at **2500 units/s** (25 m/s). Your sideways speed is kept. The flip animation follows the direction you are holding (forward, back, left, right). Jumping ends a slide.
- **In the air: a dash** (see below).

Coyote time: if you walk off a ledge, you can still flip for **0.25 s** after leaving the ground (as long as you have not flipped since you last landed).

### How high and how far

The game's world gravity is 24.5 m/s², 2.5 times that of Earth, and the crab falls at 2.4 times that: **58.8 m/s²**. So jumps are short and quick:

| Flip from flat ground | Height | Time in the air | Distance at walk speed |
|---|---|---|---|
| Normal | 5.3 m | 0.85 s | 8.9 m |
| [Ring Of Gravity](Ring_Of_Gravity.md) | 12.8 m | 2.04 s | 21.4 m |
| Heavy Crab [challenge](Challenge_Modifiers.md) (walk speed ×0.75) | 4.6 m | 0.74 s | 5.8 m |

![Flip height over time (flat ground)](img/player_flip_height.svg)

Nothing slows you down in the air, so the sideways speed you jump with is kept until you land. Jumping out of a [slide](#sliding) therefore carries you much further.

## Dashing

Press Jump **while in the air** to dash. There is no separate dash key.

| Rule | Value |
|---|---|
| Direction | The direction you are holding, snapped to forward, back, left or right. No input = forward. Directions are relative to where the crab faces. |
| Push | 20.5 m/s (2050 units/s) in that direction **plus** 10 m/s (1000 units/s) upward |
| Adds to your speed? | Yes sideways (it adds to your current sideways speed). Upward: if you are falling, your fall is cancelled first; if you are rising, it adds. |
| Duration | 0.3 s. After that your whole speed is multiplied by **0.65** (slowed down). |
| Height change | From a level flight a dash rises 0.85 m at most and ends about 0.35 m higher than it began, so it roughly holds your height. |
| Charges | 1. [Stamina](Stamina.md) gives +1 per level. |
| Recharge | One charge comes back 0.5 s after the dash ends, then one more every 0.5 s. It recharges in the air too. |
| Minimum gap | 0.25 s between two dashes |
| After a launch pad | You cannot dash for 0.5 s. A dash within 1 s of being launched does not slow you down at the end. |

### Dash dodge (parry)

For the **0.3 s** of a dash, every enemy or hazard hit that has damage is blocked. Only damage marked "unblockable" still hits, and so do hits that carry only [status effect](Status_Effects.md) stacks with 0 damage (for example burning or freezing ground). A blocked hit plays a block effect. This is the "parry" that [Ring Of Parrying](Ring_Of_Parrying.md) heals you for (at most once every 0.5 s). See [Health](Health.md#blocking).

### Items that work with the dash

- [Dagger Dash](Dagger_Dash.md): dashing throws an arc of daggers.
- [Ice Dash](Ice_Dash.md) and [Lightning Dash](Lightning_Dash.md): dashing hurts, freezes or shocks and knocks back nearby enemies.
- [Ring Of Repulsion](Ring_Of_Repulsion.md): dashing pushes away enemy projectiles within 15 m.
- [Ammo Ring](Ammo_Ring.md): dashing reloads your weapon.

## Sliding

Press **Slide** while moving on the ground.

- You must be holding a movement key, be on the ground and not be frozen.
- While sliding, acceleration jumps to 20000 units/s², so you turn and reach top speed almost instantly.
- Top speed follows the slide curve below. Sliding **forward or backward** is a further **×1.3** faster than sliding sideways.
- The slide **ends** when you let go of all movement keys, when you jump, or after **6 s**. Letting go of the Slide key does **not** end it.
- On **ice** a slide never ends on its own.
- **Auto Slide** (on by default in Settings): when you land while moving, a slide starts by itself. Holding Slide when you land does the same.

![Slide speed while sliding (base 10.5 m/s walk)](img/player_slide_speed.svg)

The slide multiplier rises from 1 to **2.3** in the first 0.1 s, then slowly falls to **1.25** at 6 s.

| Time sliding | Multiplier | Sideways speed | Forward/back speed |
|---|---|---|---|
| 0.1 s | 2.30 | 24.2 m/s | 31.4 m/s |
| 1 s | 2.27 | 23.8 m/s | 31.0 m/s |
| 2 s | 2.18 | 22.9 m/s | 29.7 m/s |
| 3 s | 2.03 | 21.3 m/s | 27.7 m/s |
| 4 s | 1.82 | 19.1 m/s | 24.8 m/s |
| 5 s | 1.56 | 16.4 m/s | 21.3 m/s |
| 6 s | 1.25 | 13.1 m/s | 17.1 m/s |

(Speeds are without items.)

Slide items: [Powerslide](Powerslide.md) (damages nearby enemies) and [Fireslide](Fireslide.md) (fiery sparks).

## Air control and gravity

- Air control is **1**: you can steer fully in the air.
- Things that change gravity:
  - [Ring Of Gravity](Ring_Of_Gravity.md): gravity scale 1 instead of 2.4 (24.5 m/s², about 42% of normal), so jumps go 2.4× higher.
  - Heavy Crab challenge modifier: gravity ×1.15 (67.6 m/s²). It **cancels** Ring Of Gravity.
  - Water: gravity ×0.25 (14.7 m/s²) while your body is under water.

### Aiming in the air (slow motion)

If you **aim while in the air**, you slow down to as little as **10% speed** for a short time while the rest of the world keeps going. You hang in the air.

- You have a budget of **2 s** of air aiming. It refills when you land.
- For the first 0.5 s of aiming you slow down towards 10%. You stay slowed until only 0.5 s of the budget is left, then return to normal speed.
- Letting go of Aim returns you to normal speed at once.

[Aerial Shot](Aerial_Shot.md) rewards shooting while airborne.

### Lightning Scepter hover

While holding fire with the [Lightning Scepter](Lightning_Scepter.md) in the air (after 0.4 s in the air) you float upward:

| Time in the air | Upward speed |
|---|---|
| 0.4 – 1 s | 4 m/s |
| 1.5 s | 6 m/s |
| 2 s | 4.8 m/s |
| 2.5 s | 2 m/s |
| 2.75 s and later | 0 (you start falling) |

## Launch pads

- A launch pad catches anything within **5 m** (500 units).
- It launches you at **75 m/s** (7500 units/s) along the pad's up direction. Your old speed is replaced.
- The same crab cannot be launched again for 0.5 s.
- A pad that points straight up throws you **47.8 m** high and you are back at the start height after 2.55 s. With [Ring Of Gravity](Ring_Of_Gravity.md) it is 115 m and 6.1 s.

## Other pushes

- Enemy hits can [knock you back](Knockback.md). The player never takes knockback damage. Knockback ends when you land (unless you are frozen).
- [Thrusters](Thrusters.md): using your melee weapon boosts you forward.
- [Ring Of Rocket Jumping](Ring_Of_Rocket_Jumping.md): your own explosions throw you into the air.

## Ground types

| Ground | Effect |
|---|---|
| Sand (default) | normal |
| Rock | normal (different slide effect) |
| **Ice** | friction 0.2 instead of 6, braking friction 0.1, **+3.25 speed multiplier**, slides never end |

Being frozen also gives ice-like friction and stops you moving.

## Water

You count as in the water when your body is below sea level.

- Speed ×0.75 (every biome).
- Gravity ×0.25 (14.7 m/s²) and almost no air control (0.01). Both are back to normal as soon as you leave the water.
- In the [Volcanic](Volcanic.md) biome the water also sets you on [fire](Status_Effects.md#fire) (15 stacks).

## Falling and out of bounds

Each island has a boundary: an outline around the island, a floor 50 m below (−5000 units) and a ceiling 200 m up (20000 units).

- Below the floor or above the ceiling: you are rescued **at once**.
- Outside the outline: you are rescued after **5 s**.
- Rescue: you are teleported back to a spawn point.
  - While the island is running and more than 2 s after it started, you also take a [Hazard](Damage.md#damage-types) hit of **10% of your max health** (at least 10), then get **3 s** of invulnerability (see [Health](Health.md#out-of-bounds)).
  - On a [Parkour](Parkour.md) island you are put back at your last checkpoint with no damage.
- A rescue cannot happen more than once per second.

### Fall damage

Normally there is **no fall damage**. Only [Leap Of Faith](Leap_Of_Faith.md) turns it on:

- Triggers when you land faster than 45 m/s downward: a drop of more than **17.2 m** from a standstill (41 m with [Ring Of Gravity](Ring_Of_Gravity.md), 15 m with Heavy Crab). A normal flip never does it; a launch pad does, unless you [dash](#dashing) just before landing (a dash cancels your fall).
- Damage = Leap Of Faith's debuff % of your max health (Hazard damage, see [Health](Health.md#fall-damage)).
- Only while an island is in progress and more than 3 s after it started, not on Parkour or Crab Island, and not while a [Hammer](Hammer.md) or [Pickaxe](Pickaxe.md) slam animation is playing.

## See also

- [Crab](Crab.md)
- [Controls](Controls.md)
- [Multiplayer](Multiplayer.md)
- [Knockback](Knockback.md)
- [Status Effects](Status_Effects.md)
- [Challenge Modifiers](Challenge_Modifiers.md)

<details><summary>Sources</summary>

- Live values of the running game: `GravityScale` 2.4, `WorldGravityZ` -2450, `MaxStepHeight` 25, `WalkableFloorAngle` 60, `MaxAcceleration` 6500, `GroundFriction` 6, `AirControl` 1, `FallingLateralFriction` 0, `BrakingDecelerationFalling` 0, `BrakingDecelerationWalking` 0. `JumpZVelocity` 420 is not used: the flip launch replaces it. Highest falling speed: `DefaultTerminalVelocity` 10000 in `DefaultEngine.ini`.
- Heights and times on this page are worked out from these: height = speed² / (2 × gravity), air time = 2 × speed / gravity. They were not measured by jumping in the game.
- Data: data/player.json (`BaseWalkSpeed` 1050, `MaxAcceleration` 6500, `GroundFriction` 6, `AirControl` 1, `BaseGravityScale` 2.4, `FlipHeight` 2500, `StopFlipDelay` 0.15, `DashSpeed` 2050, `DashHeight` 1000, `BaseDashCooldown` 0.5, `PostDashVelocityMultiplier` 0.65, `SlideMaxAcceleration` 20000); biome `UnderwaterSpeedMultiplier`.
- Jump: `ACrabPlayerC` Jump override `0x140cfea80` (flip on ground, dash in air, coyote time 0.25 s); flip start `0x140c9b9e0`.
- Dash: `0x140cf51e0` (charge, 0.25 s gap, 0.5 s after a launch pad), `0x140cf5530` (dashing flag 0.3 s, Ring of Repulsion 1500), end `0x140cff530` (x0.65), recharge `0x140cfe830` / `0x140cf6200`, max dashes `0x140cf9d50` (1 + Stamina), server side `0x140cfc630`.
- Dash parry: player receive `0x140cf93b0` (needs Damage > 0, not Unblockable).
- Slide: start `0x140cff170`, stop `0x140cff6c0`, timer in tick `0x140cffca0`; slide curve `FC_SlideSpeed`.
- Speed: `0x140cf48b0`, item multiplier `0x140d074f0`, `0x140c980c0`; Heavy Crab sets gravity to base × 1.15 after the Ring Of Gravity step `0x140cf4a0f`; ice / frozen friction `0x140c993e0`; water `0x140c9b610`, `0x140c9cc20`.
- Bounds: `0x140c96be0` (Z -5000 / 20000, outline), handler `0x140cff780` (time since island start > 2 s; damage max(10% max health, 10), Hazard; invulnerability `0x140cff230` 3 s).
- Fall damage: player Landed `0x140cf6eb0` (time since island start > 3 s, slam montage check `0x140c989d0`), `0x140cfc940`.
- Launch pad: `0x140cd54c0` (radius 500, 7500 units/s, 0.5 s per crab).

</details>
