# Enemy Attacks

Every enemy has a list of attacks and uses them one at a time; this page explains how they work and lists them all.

The game calls an attack an **action**: a small data file that says what the attack does.

## How enemies attack

1. **First attack.** A new enemy plays its spawn animation, then waits **2 s** (1 s with the Ultra Chaos [difficulty modifier](Difficulty_Modifiers.md)). So the first attack starts about 2.4 to 4.3 s after it appears (see each enemy page). An enemy that was [frozen](Status_Effects.md#ice) stops its attack and waits these 2 s again when it thaws.
2. **Choosing an attack.** The enemy looks at all its attacks and keeps the ones it can use right now:
   - you are within the attack's **range** (most have no range limit),
   - it can **see** you, if the attack needs line of sight,
   - it stands on the ground, if the attack needs that,
   - summon attacks: fewer summons alive than the maximum,
   - launch attacks: you are more than 40 m away and nothing is within 50 m above the enemy.

   Then it rolls between them by **weight**: an attack with weight 2 is picked twice as often as one with weight 1. A weight of 5,000 or 25,000 means "practically always this one when in range". The last attack used does not matter. If nothing is usable, it waits and tries again.
3. **The attack.** It plays an animation. At a fixed moment in it the attack fires: the **wind-up** in the table below. If the attack has a **repeat** time, it fires again and again at that pace until the animation ends. Some attacks stop the enemy's movement.
4. **The wait.** After the attack the enemy waits a random time between its two TimeBetweenActions values, **divided by the action speed** (0.75 normally, so 1.33× longer; see [Enemy Scaling](Enemy_Scaling.md#speed)), plus 0.01–0.25 s that is rolled once per enemy. Then back to step 2.

Enemies attack the **nearest living player** and stay on that player until they die.

The [Frenzied](Enemy_Buffs.md) buff halves the wait and plays the animation twice as fast: the wind-up is half as long. The repeat time does not change, so a repeating attack fires only about half as many times.

All damage numbers are **base** values. Each hit, strike and hazard zone, and the status-effect stacks it adds, is multiplied by the [enemy damage multiplier](Enemy_Scaling.md#damage) (0.73 on island 1, about 7.2 on island 28).

- **Elements.** Enemies with an element ([Ice](Status_Effects.md#ice), [Fire](Status_Effects.md#fire), [Lightning](Status_Effects.md#lightning), [Poison](Status_Effects.md#poison)) add their stacks (listed on the enemy page as "Element") to every claw, slam, ram, blast and projectile. Strikes and hazard zones do not get them: they only add the stacks listed for the attack itself.
- **Distance.** Claws, slams and rams do full damage anywhere in their radius. Projectile blasts with a radius above 2 m and slug explosions do full damage within 1 m and only 25% at the edge (see [Explosions](Explosions.md)).
- **Hit cooldown.** You can only be hurt once every 0.15 s (see [Damage](Damage.md)), however fast an attack hits.

## Where enemies stand to attack

Melee crabs, most grubs and slugs run straight at you, and a few enemies go to where you are heading ("Movement" on each enemy page). The others look for a **firing spot** in a ring around you (see "Firing spots" on each enemy page):

| Ring | Distance from you | Which spots it likes best | Used by |
|---|---|---|---|
| Close | 12.5–30 m | the ones nearest to you | all small ants |
| Close or ranged | 12.5–30 m or 25–60 m | close: nearest to you; ranged: nearest to the enemy itself | most skulls, elites, hornets, pumpkins, limpets and gun crabs, and the [Giant Ant](Giant_Ant.md) |
| Far | 50–75 m | the ones farthest from you | [Ancient Rock](Ancient_Rock.md), [Homing Grub](Homing_Grub.md), [Laser Crab](Laser_Crab.md), [Minigun Crab](Minigun_Crab.md), [Starfish](Starfish.md) |

The game has three ways of moving (the names are the game's own):

| Movement | What it does | Enemies |
|---|---|---|
| `MoveToRangedActionLoc` | looks for a firing spot, as in the table above | 34 |
| `MoveDirectlyToEnemy` | runs straight at you | 20 |
| `MoveToPredictedEnemyLoc` | runs to where you are heading | 7 |

- Only spots with a **clear line to you** count. So cover does not keep a shooter away: it walks to where it can see you.
- The game tests 20 to 32 points in the ring and takes a random one from the best 25%.
- Enemies with two rings pick one at random, and may switch every 0.5–2 s (25% chance each time).
- They look for a new spot again and again (every 1–6 s for most, see "new move" on the enemy page). They can attack on the way there.

## Targeting

| Target type | Meaning |
|---|---|
| PredictedLoc | aims at where you will be, based on your movement |
| CurrentLoc | aims at where you are now |
| Up | fires upward first (shots then fall or home in) |
| None | not aimed: fires in the enemy's facing direction / all around |

## Action types

| Type | What it does |
|---|---|
| **AOE** (melee/slam) | Instantly damages everything within a radius around the enemy (claws, slams). Some leave a hazard zone. |
| **Projectile** | Fires projectiles in a **formation** (see below). Projectiles explode on hit for their damage in a blast radius; some arc (gravity), bounce, home in, explode after their lifetime, leave hazard zones, carry beams or drop objects (landmines, barrels, resin hives). |
| **Fire weapon** | Fires the enemy's gun (crab gunners). Each shot uses the gun's formation and projectile. |
| **Strike** | Marks spots on the ground; after a delay each spot explodes (Hazard damage). With "line" strikes, a row of strikes walks toward the target one after another. |
| **Proximity explode** | Slugs and Pufferfish: when close enough (15–25 m) and on the ground they start a short fuse, then explode and die. If no player is within 1.5 × the blast radius when the fuse ends, they do not explode and try again. They also explode when something else kills them; if you killed them, that blast counts as your damage and does not hurt you. |
| **Ram** | After a wind-up it charges at up to 5 × its base walk speed (62.5 m/s for grubs; loops and Speedy do not change this) and hits everything near it again and again. A [melee](Melee.md) hit from you stops the charge. |
| **Launch** | Jumps high into the air, then dives at the target and slams on landing. |
| **Spawn** | Calls lesser enemies (no drops, not needed to clear the island), up to a maximum alive. |

Hazard zones ("damage areas") deal damage and/or add status stacks every 0.25 s while you are in them (most only while you stand on the ground). Energy rings are expanding rings that hurt when they touch you. Beams hit every 0.016 s while you touch them, but you are only hurt once every 0.15 s, so about 6 times per second.

## Formations

How many projectiles (or strikes) one shot makes (read from the game's code):

| Formation | Count | Formation | Count |
|---|---|---|---|
| Single | 1 | Box | 4 |
| Double | 2 | Triangle | 7 |
| Triple | 3 (row) | X | 5 |
| SmallCluster | 3 (same spot, scattered by spread) | Square | 9 |
| SmallArc | 3 (fan) | LargeSquare | 17 |
| LargeArc | 7 (wide fan) | Line | 5 |
| Circle | 9 (40° apart) | Ring | 4 (all around) |
| LargeCircle | 18 (two circles) | MediumRing | 16 (all around) |
| | | LargeRing | 32 (all around) |

Some attacks fire the formation one projectile after another instead of all at once. Spread adds random scatter.

## Damage of enemy objects

| Object | Damage |
|---|---|
| Homing barrel (from [Elite Barrel Skull](Elite_Barrel_Skull.md)) | 25 in a 12.5 m blast; rolls after you |
| Landmine (from [Elite Landmine Limpet](Elite_Landmine_Limpet.md)) | arms when you are within 12.5 m, explodes 0.75 s later: 50 damage in a 10 m blast, leaves a fire zone |
| Resin hive (from [Elite Hornet](Elite_Hornet.md)) | 150 health; breaks into a [Hornet](Hornet.md) |

See [Destructibles](Destructibles.md) for full stats.

## Enemies that take reduced damage

Some enemies have a **damage factor** below 1. It multiplies both the damage **and** the status-effect stacks of every hit they take:

| Enemy | Damage factor |
|---|---|
| [Limpet](Limpet.md) while not attacking | 0.25 (takes a quarter) |
| [Elite Landmine Limpet](Elite_Landmine_Limpet.md) while not attacking | 0.2 (takes a fifth) |
| Both, while attacking (from the first moment of the attack) | 1 (full damage) |
| Any enemy with the Thick Skin [challenge](Challenge_Modifiers.md) | starts at 0.5 |
| [Elites](Elite_Enemies.md) and [bosses](Bosses.md) while [looping](Looping.md) | starts at 0.5 |

The 0.5 start recovers by 0.00625 every 0.25 s, so it is back to full damage after about 20 s. The two limpets do not recover this way: from their first attack on they switch between their own idle value and 1. So the best time to hit a limpet is while it attacks. See [Damage](Damage.md#enemy-damage-reduction).

## All enemy attacks

- **Count** = projectiles or strikes each time it fires. "One by one" = each repeat fires only the next one of the pattern.
- **Wind-up** = seconds from the start of the attack to the first hit, shot, charge or strike marker. For strikes the second number is the first explosion.
- **Repeat** = seconds between repeats. **Times** = how often it fires in one attack (attacks faster than 0.05 s depend on the frame rate, so this is the most it can be).
- **Length** = how long the attack lasts, in seconds.

Times are read from the game's animations. With the [Frenzied](Enemy_Buffs.md) buff, halve the wind-up and the length.

| Enemy | Attack | Type | Count | Damage | Radius | Wind-up | Repeat | Times | Length | Weight |
|---|---|---|---|---|---|---|---|---|---|---|
| [Ancient Rock](Ancient_Rock.md) | Strike | Strike | 7 × line of 3 | 40 | 20 m | 0.47 / 2.5 | – | 1 | 5.8 | 1 |
| [Ancient Rock](Ancient_Rock.md) | Slam | AOE | 1 | 40 | 30 m | 1.1 | – | 1 | 2.5 | 25000 |
| [Ant](Ant.md) | Single | Projectile | 1 (Single) | 10 | 2.5 m | 0.04 | 0.3 | 4 | 1 | 1 |
| [Barrage Skull](Barrage_Skull.md) | BarrageSkull | Projectile | 3 (Triple) | 12 | 2.5 m | 2.9 | 0.15 | 7 | 3.8 | 1 |
| [Blocker Crab](Blocker_Crab.md) | Melee_L | AOE | 1 | 15 | 4 m | 0.33 | – | 1 | 0.6 | 1 |
| [Blocker Crab](Blocker_Crab.md) | Melee_R | AOE | 1 | 15 | 4 m | 0.23 | – | 1 | 0.6 | 1 |
| [Blocker Skull](Blocker_Skull.md) | Double | Projectile | 2 (Double) | 10 | 2 m | 0.43 | – | 1 | 1.2 | 1 |
| [Chaotic Grub](Chaotic_Grub.md) | Circle | Projectile | 9 (Circle) | 12 | 5 m | 0.83 | 0.66 | 7 | 5 | 1 |
| [Chaotic Grub](Chaotic_Grub.md) | RepeatingSlam | Projectile | 16 (MediumRing) | 12 | 5 m | 0.75 | – | 8 | 9.6 | 0.4 |
| [Crab](Crab_Enemy.md) | Melee_L | AOE | 1 | 15 | 4 m | 0.33 | – | 1 | 0.6 | 1 |
| [Crab](Crab_Enemy.md) | Melee_R | AOE | 1 | 15 | 4 m | 0.23 | – | 1 | 0.6 | 1 |
| [Elite Barrel Skull](Elite_Barrel_Skull.md) | Bomb | Projectile | 32 (LargeRing) | 15 | 15 m | 2 | – | 1 | 2.6 | 1 |
| [Elite Barrel Skull](Elite_Barrel_Skull.md) | Barrel | Projectile | 1 (Single) | 15 | 2.5 m | 0.13 | 0.075 | 12 | 0.96 | 1 |
| [Elite Barrel Skull](Elite_Barrel_Skull.md) | Heavy | Projectile | 3 (Triple) | 15 | 2.5 m | 0.13 | 0.3 | 3 | 0.96 | 1 |
| [Elite Beam Skull](Elite_Beam_Skull.md) | Homing | Projectile | 3 (Triple) | 15 | 1.25 m | 2 | 0.02 | 31 | 2.6 | 1 |
| [Elite Beam Skull](Elite_Beam_Skull.md) | HorizontalBeam | Projectile | 1 (Single) | 12/tick (beam) | 3 m wide | 0.11 | – | 1 | 2.4 | 1 |
| [Elite Beam Skull](Elite_Beam_Skull.md) | PillarBeam | Projectile | 3 (SmallArc) | 12/tick (beam) | 2 m wide | 0.02 | 0.33 | 24 | 7.9 | 1 |
| [Elite Beam Skull](Elite_Beam_Skull.md) | ShotgunBeam | Projectile | 3 (SmallCluster) | 10/tick (beam) | 4 m wide | 2 | – | 1 | 2.6 | 1 |
| [Elite Beam Skull](Elite_Beam_Skull.md) | SpinningBeam | Projectile | 16 (MediumRing) | 12/tick (beam) | 5 m wide | 0.28 | – | 1 | 2.5 | 1 |
| [Elite Beam Skull](Elite_Beam_Skull.md) | VerticalBeam | Projectile | 1 (Single) | 12/tick (beam) | 3 m wide | 0.11 | – | 1 | 2.4 | 1 |
| [Elite Fire Crab](Elite_Fire_Crab.md) | Ring | Projectile | 16 (MediumRing) | 15 | 10 m | 0.23 | – | 1 | 0.6 | 1 |
| [Elite Fire Crab](Elite_Fire_Crab.md) | FireWeapon | Fire weapon | 1 (Single) | 5 | 0.5 m | 0.27 | 0.1 | 64 | 6.7 | 1 |
| [Elite Fire Crab](Elite_Fire_Crab.md) | Launch | Launch | 1 | 50 | 10 m | 1.3 | – | 1 | 2.8 | 0.15 |
| [Elite Fire Crab](Elite_Fire_Crab.md) | Melee | AOE | 1 | 50 | 7.5 m | 0.23 | – | 1 | 0.6 | 5000 |
| [Elite Fire Crab](Elite_Fire_Crab.md) | SpawnLesserEnemy | Spawn | 1 | – | max 6 alive | 0.45 | – | 1 | 1.6 | 0.125 |
| [Elite Fire Skull](Elite_Fire_Skull.md) | Double | Projectile | 9 (Square) | 20 | 15 m | 0.13 | – | 1 | 0.96 | 1 |
| [Elite Fire Skull](Elite_Fire_Skull.md) | Fan | Projectile | 7 (LargeArc) | 15 | 5 m | 0.02 | 0.66 | 12 | 7.9 | 1 |
| [Elite Fire Skull](Elite_Fire_Skull.md) | Strike | Strike | 1 (Single) | 20 | 12.5 m | 0.12 / 1.1 | 0.33 | 15 | 4.8 | 0.25 |
| [Elite Fire Skull](Elite_Fire_Skull.md) | HomingArc | Projectile | 7 (LargeArc) | 15 | 5 m | 2 | 0.2 | 4 | 2.6 | 1 |
| [Elite Fire Skull](Elite_Fire_Skull.md) | IterationX | Projectile | 5 (Line) | 15 | 5 m | 0 | 0.33 | 11 | 3.5 | 0.5 |
| [Elite Hornet](Elite_Hornet.md) | Flip | Projectile | 4 (Ring) | 20 | 5 m | 0.35 | 1 | 5 | 5 | 1 |
| [Elite Hornet](Elite_Hornet.md) | Fan | Projectile | 1 (Single) | 20 | 5 m | 0.17 | 0.3 | 26 | 7.9 | 1 |
| [Elite Hornet](Elite_Hornet.md) | ResinHornet | Projectile | 1 (Single) | 20 | 5 m | 0.35 | 0.4 | 5 | 2 | 0.5 |
| [Elite Hornet](Elite_Hornet.md) | EpicCircle | Projectile | 18 (LargeCircle), one by one | 15 | 7.5 m | 0.17 | 0.025 | 308 | 7.9 | 1.5 |
| [Elite Ice Skull](Elite_Ice_Skull.md) | Arc | Projectile | 7 (LargeArc), one by one | 15 | 3 m | 0.18 | 0.04 | 156 | 6.4 | 1 |
| [Elite Ice Skull](Elite_Ice_Skull.md) | DelayedHoming | Projectile | 3 (Triple) | 15 | 5 m | 0.08 | 0.4 | 25 | 10 | 0.5 |
| [Elite Ice Skull](Elite_Ice_Skull.md) | Single | Projectile | 1 (Single) | 15 | 12.5 m | 0.18 | 0.5 | 13 | 6.4 | 1 |
| [Elite Ice Skull](Elite_Ice_Skull.md) | Strike | Strike | 1 × line of 12 | 20 | 7.5 m | 0.12 / 0.22 | – | 1 | 0.96 | 1 |
| [Elite Landmine Limpet](Elite_Landmine_Limpet.md) | Single | Projectile | 4 (Box) | 15 | 2 m | 1.6 | 0.5 | 8 | 5.3 | 2 |
| [Elite Landmine Limpet](Elite_Landmine_Limpet.md) | Ring | Projectile | 16 (MediumRing) | 15 | 2 m | 1.3 | – | 2 | 4 | 1 |
| [Elite Landmine Limpet](Elite_Landmine_Limpet.md) | SpawnLesserEnemy | Spawn | 1 | – | max 4 alive | 1.3 | – | 2 | 4 | 0.2 |
| [Elite Lightning Crab](Elite_Lightning_Crab.md) | Square | Projectile | 17 (LargeSquare) | 15 | 1.5 m | 0 | 0.5 | 4 | 2 | 1 |
| [Elite Lightning Crab](Elite_Lightning_Crab.md) | Circle | Projectile | 9 (Circle) | 15 | 1.5 m | 0.67 | 0.3 | 10 | 3.6 | 1 |
| [Elite Lightning Crab](Elite_Lightning_Crab.md) | Arc | Projectile | 7 (LargeArc) | 15 | 1.5 m | 0.06 | 0.5 | 8 | 4 | 1 |
| [Elite Lightning Crab](Elite_Lightning_Crab.md) | Melee | AOE | 1 | 50 | 7.5 m | 0.23 | – | 1 | 0.6 | 5000 |
| [Elite Lightning Crab](Elite_Lightning_Crab.md) | Strike | Strike | 9 × line of 3 | 20 | 10 m | 0.33 / 2.3 | – | 1 | 0.6 | 0.25 |
| [Elite Poison Grub](Elite_Poison_Grub.md) | Slam | Projectile | 32 (LargeRing) | 15 | 5 m | 1.1 | – | 1 | 1.8 | 0.5 |
| [Elite Poison Grub](Elite_Poison_Grub.md) | RepeatingSlam | Projectile | 1 (Single) | 15 | 5 m | 0.75 | – | 8 | 9.6 | 0.25 |
| [Elite Poison Grub](Elite_Poison_Grub.md) | Burst | Projectile | 7 (Triangle) | 15 | 5 m | 0.23 | – | 1 | 1 | 1.5 |
| [Elite Poison Grub](Elite_Poison_Grub.md) | Spin | Projectile | 1 (Single) | 15 | 5 m | 0.18 | 0.1 | 9 | 1 | 1.5 |
| [Elite Poison Grub](Elite_Poison_Grub.md) | Fan | Projectile | 1 (Single) | 15 | 5 m | 0.83 | 0.15 | 28 | 5 | 1.5 |
| [Elite Poison Grub](Elite_Poison_Grub.md) | SpawnLesserEnemy | Spawn | 6 | – | max 24 alive | 1.4 | – | 1 | 1.7 | 0.5 |
| [Elite Pumpkin](Elite_Pumpkin.md) | Circle | Projectile | 9 (Circle) | 15 | 3 m | 0.57 | 0.2 | 19 | 3.8 | 1 |
| [Elite Pumpkin](Elite_Pumpkin.md) | ChaoticWall | Projectile | 18 (LargeCircle) | 15 | 3 m | 0.16 | 0.2 | 5 | 0.96 | 1 |
| [Elite Pumpkin](Elite_Pumpkin.md) | EpicCircle | Projectile | 32 (LargeRing), one by one | 15 | 7.5 m | 0.16 | 0.01 | 81 | 0.96 | 2 |
| [Elite Pumpkin](Elite_Pumpkin.md) | SpawnLesserEnemy | Spawn | 5 | – | max 10 alive | 0.16 | – | 1 | 0.96 | 0.5 |
| [Elite Ramming Grub](Elite_Ramming_Grub.md) | EnergyRingRam | Ram | 1 | 30 | 10 m | 1.7 | 0.5 | 17 | 9.9 | 1 |
| [Elite Ramming Grub](Elite_Ramming_Grub.md) | Fan | Projectile | 1 (Single) | 15 | 5 m | 0.83 | 0.15 | 61 | 9.9 | 1 |
| [Elite Ramming Grub](Elite_Ramming_Grub.md) | Melee | AOE | 1 | 40 | 15 m | 0.18 | – | 1 | 1 | 5000 |
| [Enraged Grub](Enraged_Grub.md) | Spam | Projectile | 1 (Single) | 10 | 1.5 m | 0.83 | 0.05 | 83 | 5 | 1 |
| [Fire Ant](Fire_Ant.md) | Arc | Projectile | 7 (LargeArc) | 15 | 17.5 m | 2.2 | – | 1 | 3 | 1 |
| [Fire Ant](Fire_Ant.md) | PiercingWave | Projectile | 7 (LargeArc) | 5 | 0 m | 2.2 | – | 1 | 3 | 1 |
| [Fire Crab](Fire_Crab.md) | Arc | Projectile | 7 (LargeArc) | 15 | 7.5 m | 0.33 | – | 1 | 0.6 | 1 |
| [Fire Crab](Fire_Crab.md) | FireWeapon | Fire weapon | 2 (Double) | 12 | 5 m | 0 | 0.4 | 5 | 2 | 1 |
| [Fire Pumpkin](Fire_Pumpkin.md) | HomingBurst | Projectile | 4 (Box), one by one | 15 | 7.5 m | 0.16 | 0.1 | 9 | 0.96 | 1 |
| [Fire Pumpkin](Fire_Pumpkin.md) | Strike | Strike | 1 × line of 3 | 20 | 5 m | 0.57 / 2.6 | – | 6 | 3.8 | 0.25 |
| [Fire Skull](Fire_Skull.md) | Fan | Projectile | 1 (Single) | 12 | 5 m | 0 | 0.66 | 6 | 3.5 | 1 |
| [Fire Skull](Fire_Skull.md) | Single | Projectile | 1 (Single) | 12 | 5 m | 0.13 | 0.33 | 3 | 0.96 | 1 |
| [Fire Slug](Fire_Slug.md) | ProximityExplode | Proximity explode | 1 | 75 | 30 m | 1.6 | – | 1 | 1.7 | 1 |
| [Floating Skull](Floating_Skull.md) | Single | Projectile | 1 (Single) | 10 | 2 m | 0.43 | – | 1 | 1.2 | 1 |
| [Giant Ant](Giant_Ant.md) | Arc | Projectile | 3 (SmallArc) | 15 | 5 m | 0.21 | 0.5 | 6 | 3 | 1 |
| [Giant Ant](Giant_Ant.md) | HomingShape | Projectile | 7 (Triangle) | 15 | 7.5 m | 1.5 | 0.4 | 3 | 2.4 | 1 |
| [Giant Ant](Giant_Ant.md) | Skull | Projectile | 2 (Double) | 15 | 5 m | 0 | 0.5 | 16 | 7.8 | 1 |
| [Giant Ant](Giant_Ant.md) | Strike | Strike | 9 × line of 8 | 10 | 5 m | 2.2 / 3.2 | – | 1 | 3 | 0.25 |
| [Giant Ant](Giant_Ant.md) | X | Projectile | 5 (X) | 15 | 5 m | 2.2 | 0.1 | 9 | 3 | 1 |
| [Grenade Crab](Grenade_Crab.md) | ThrowGrenade | Projectile | 1 (Single) | 25 | 8.5 m | 0.21 | – | 1 | 2 | 1 |
| [Grub](Grub.md) | Ram | Ram | 1 | 15 | 4 m | 1 | 0.1 | 40 | 5 | 1 |
| [Hammer Crab](Hammer_Crab.md) | Strike | Strike | 1 × line of 9 | 20 | 10 m | 1.3 / 1.6 | – | 1 | 2.6 | 1 |
| [Homing Grub](Homing_Grub.md) | Single | Projectile | 1 (Single) | 15 | 6.5 m | 0.83 | 0.2 | 21 | 5 | 1 |
| [Homing Grub](Homing_Grub.md) | Melee | AOE | 1 | 40 | 10 m | 0.18 | – | 1 | 1 | 5000 |
| [Hornet](Hornet.md) | Flip | Projectile | 1 (Single) | 12 | 5 m | 0.35 | 0.4 | 5 | 2 | 1 |
| [Ice Ant](Ice_Ant.md) | Barrage | Projectile | 9 (Square) | 12 | 7.5 m | 1.5 | 0.33 | 3 | 2.4 | 1 |
| [Ice Ant](Ice_Ant.md) | ChaoticBarrage | Projectile | 3 (SmallArc) | 12 | 7.5 m | 1.5 | 0.33 | 3 | 2.4 | 1 |
| [Ice Crab](Ice_Crab.md) | Melee_L | AOE | 1 | 15 | 4 m | 0.33 | – | 1 | 0.6 | 1 |
| [Ice Crab](Ice_Crab.md) | Melee_R | AOE | 1 | 15 | 4 m | 0.23 | – | 1 | 0.6 | 1 |
| [Ice Pumpkin](Ice_Pumpkin.md) | AOE | AOE | 1 | 50 | 40 m | 2.5 | – | 1 | 2.9 | 1 |
| [Ice Skull](Ice_Skull.md) | Arc | Projectile | 7 (LargeArc) | 12 | 5 m | 2 | – | 1 | 2.6 | 1 |
| [Ice Skull](Ice_Skull.md) | Cluster | Projectile | 3 (SmallCluster) | 12 | 5 m | 0.13 | 0.5 | 2 | 0.96 | 1 |
| [Ice Slug](Ice_Slug.md) | ProximityExplode | Proximity explode | 1 | 75 | 30 m | 1.6 | – | 1 | 1.7 | 1 |
| [Immortal Snail](Immortal_Snail.md) | Ram | Ram | 1 | instant kill | 10 m | 0.35 | – | 1 | 0.83 | 1 |
| [King Skull](King_Skull.md) | Arc | Projectile | 7 (LargeArc) | 15 | 5 m | 0.13 | – | 1 | 0.96 | 1 |
| [King Skull](King_Skull.md) | BulletHell | Projectile | 1 (Single) | 12 | 3 m | 0.08 | 0.05 | 198 | 10 | 0.25 |
| [King Skull](King_Skull.md) | EnergyRingStrike | Strike | 5 (X) | 10 | 10 m | 0.12 / 3.1 | – | 1 | 0.96 | 0.2 |
| [King Skull](King_Skull.md) | Fan | Projectile | 1 (Single) | 15 | 3 m | 0.02 | 0.2 | 40 | 7.9 | 0.5 |
| [King Skull](King_Skull.md) | FireStrike | Strike | 3 × line of 8 | 10 | 6 m | 0.12 / 0.62 | – | 1 | 4.8 | 0.25 |
| [King Skull](King_Skull.md) | HomingShape | Projectile | 18 (LargeCircle) | 15 | 7.5 m | 0.13 | – | 1 | 0.96 | 1 |
| [King Skull](King_Skull.md) | Rock | Projectile | 1 (Single) | 15 | 5 m | 0.18 | 0.1 | 63 | 6.4 | 1 |
| [King Skull](King_Skull.md) | TripleFan | Projectile | 3 (SmallArc) | 15 | 5 m | 0.02 | 0.66 | 12 | 7.9 | 0.66 |
| [Laser Crab](Laser_Crab.md) | FireWeapon | Fire weapon | 7 (LargeArc) | 20 | 2.5 m | 1.1 | – | 1 | 2 | 1 |
| [Laser Skull](Laser_Skull.md) | Single | Projectile | 5 (X) | 25 | 5 m | 2.9 | – | 1 | 3.8 | 1 |
| [Launcher Crab](Launcher_Crab.md) | FireWeapon | Fire weapon | 3 (Triple) | 25 | 10 m | 0.67 | – | 1 | 3.6 | 1 |
| [Lightning Ant](Lightning_Ant.md) | Arc | Projectile | 3 (SmallArc) | 15 | 5 m | 0.04 | 0.25 | 4 | 1 | 1 |
| [Lightning Ant](Lightning_Ant.md) | Cluster | Projectile | 9 (Circle) | 15 | 5 m | 1.5 | 0.55 | 2 | 2.4 | 1 |
| [Lightning Crab](Lightning_Crab.md) | Arc | Projectile | 3 (SmallArc) | 12 | 3 m | 0.23 | – | 1 | 0.6 | 1 |
| [Lightning Crab](Lightning_Crab.md) | Circle | Projectile | 9 (Circle) | 12 | 3 m | 0.33 | – | 1 | 0.6 | 1 |
| [Lightning Crab](Lightning_Crab.md) | Single | Projectile | 1 (Single) | 15 | 3 m | 0.33 | 0.2 | 2 | 0.6 | 1 |
| [Lightning Skull](Lightning_Skull.md) | Arc | Projectile | 3 (SmallArc) | 12 | 5 m | 0 | 0.5 | 8 | 3.5 | 1 |
| [Lightning Skull](Lightning_Skull.md) | Single | Projectile | 5 (Line) | 12 | 5 m | 0.13 | 0.2 | 5 | 0.96 | 1 |
| [Lightning Slug](Lightning_Slug.md) | ProximityExplode | Proximity explode | 1 | 40 | 15 m | 0.7 | – | 1 | 0.83 | 1 |
| [Limpet](Limpet.md) | Fan | Projectile | 7 (LargeArc) | 12 | 2 m | 1.3 | 1.6 | 3 | 4 | 1 |
| [Mini Pumpkin](Mini_Pumpkin.md) | Single | Projectile | 1 (Single) | 100 | 7.5 m | 0.16 | – | 1 | 0.96 | 1 |
| [Mini Scorpion](Mini_Scorpion.md) | Melee | AOE | 1 | 30 | 5 m | 0.53 | – | 1 | 1.5 | 1 |
| [Minigun Crab](Minigun_Crab.md) | FireWeapon | Fire weapon | 1 (Single) | 10 | 0.15 m | 0.67 | 0.05 | 60 | 3.6 | 1 |
| [Poison Ant](Poison_Ant.md) | Arc | Projectile | 3 (SmallArc) | 10 | 2.5 m | 1.5 | – | 1 | 2.4 | 1 |
| [Poison Crab](Poison_Crab.md) | FireWeapon | Fire weapon | 1 (Single) | 10 | 0.1 m | 0 | 0.1 | 20 | 2 | 1 |
| [Poison Skull](Poison_Skull.md) | Arc | Projectile | 3 (SmallArc) | 12 | 10 m | 0.13 | – | 1 | 0.96 | 1 |
| [Poison Skull](Poison_Skull.md) | PiercingWave | Projectile | 7 (LargeArc) | 5 | 0 m | 0.13 | – | 1 | 0.96 | 1 |
| [Poison Slug](Poison_Slug.md) | ProximityExplode | Proximity explode | 1 | 75 | 30 m | 1.6 | – | 1 | 1.7 | 1 |
| [Pufferfish](Pufferfish.md) | ProximityExplode | Proximity explode | 1 | 50 | 20 m | 1.5 | – | 1 | 2 | 1 |
| [Pumpkin](Pumpkin.md) | Box | Projectile | 4 (Box) | 100 | 7.5 m | 0.16 | – | 1 | 0.96 | 1 |
| [Scorpion](Scorpion.md) | Fan | Projectile | 1 (Single) | 12 | 1 m | 0.31 | 0.1 | 27 | 3 | 0.25 |
| [Scorpion](Scorpion.md) | Burst | Projectile | 3 (SmallArc) | 12 | 2 m | 0.35 | 0.1 | 37 | 4 | 1 |
| [Scorpion](Scorpion.md) | Melee | AOE | 1 | 40 | 10 m | 0.53 | – | 1 | 1.5 | 5000 |
| [Shotgun Crab](Shotgun_Crab.md) | FireWeapon | Fire weapon | 9 (Circle) | 12 | 0.5 m | 0.67 | 0.8 | 4 | 3.6 | 1 |
| [Skull](Skull.md) | Triple | Projectile | 3 (Triple) | 10 | 2.5 m | 2 | – | 1 | 2.6 | 1 |
| [Slug](Slug.md) | ProximityExplode | Proximity explode | 1 | 30 | 15 m | 0.7 | – | 1 | 0.83 | 1 |
| [Sniper Crab](Sniper_Crab.md) | FireWeapon | Fire weapon | 1 (Single) | 25 | 0.5 m | 0.66 | 1 | 4 | 4.4 | 1 |
| [Sniper Crab](Sniper_Crab.md) | Melee | AOE | 1 | 40 | 10 m | 0.23 | – | 1 | 0.6 | 5000 |
| [Starfish](Starfish.md) | Launch | Launch | 1 | 15 | 7.5 m | 1.4 | – | 1 | 3 | 1 |

## See also
- [Enemies](Enemies.md)
- [Enemy Scaling](Enemy_Scaling.md)
- [Status Effects](Status_Effects.md)
- [Projectiles](Projectiles.md)
- [Explosions](Explosions.md)
- [Elite Enemies](Elite_Enemies.md)
- [Bosses](Bosses.md)

<details><summary>Sources</summary>

- Choosing an attack `0x140c88510` (weighted roll `0x140d15990`, distance `0x140c7dcd0`); start `0x140c84910` (play rate 2 when Frenzied; length = animation length ÷ play rate from `Montage_Play`); firing on the animation's "Action" event and repeat timer `0x140c863a0`; end `0x140c88c50`; wait `0x140c7e2f0` (per-enemy extra at AIC+0x350, set in `0x140c7e540`); AI start with the 2 s / 1 s delay `0x140c7ca40`, after the spawn animation × 0.75 (`0x140c80e8f`); AI stop when frozen `0x140c7d1d0`; target = nearest living player `0x140c7d5c0`.
- Firing spots: `EQS_FindCloseAttackLoc`, `EQS_FindRangedAttackLoc`, `EQS_FindFarAttackLoc`, read from the running game; ring choice `0x140c7e710`, search `0x140c7ef90` (mode 2 = random from the best 25%).
- Animation times: read from the running game.
- Ram speed `0x140c811a0`, stopped by melee `0x140c85d90`. Slug fuse check `0x140c866e9`, explosion on death `0x140c82191` -> `0x140c7ffc0`. Element stacks: projectiles `0x140d4a0f2`, claws and blasts `0x140c80140`.
- Attack data: `data/enemy_actions.json` (`Range`, `Weight`, `LoopingActionInterval` = repeat, `bFireInSequence`, `FormationSpacing`). Start of an action: `0x140c84910`.
- Formation table: `0x140d18090`. Enemy damage multiplier applied to outgoing hits and stacks: `0x140c804b0`.
- Damage factor: `DamageReductionWhenNoActionIsActive` (enemy+0x7CC) and `CurrentDamageReduction` (enemy+0x7D0). Applied to damage and stacks in the enemy receive-damage function `0x140c850a0` at `0x140c85488`. Start values `0x140c80550` (`0x140c806d8` idle value, `0x140c80703` looping, `0x140c80721` Thick Skin); set to 1 when an action starts `0x140c88874`; recovery `0x140c892d3` (only if the idle value is 1).

</details>
