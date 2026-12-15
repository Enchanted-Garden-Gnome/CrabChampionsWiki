# Critical Hits

A critical hit ("crit") is one of your hits that deals at least **double damage**. Only players crit; enemies never do. The game rolls a crit for every hit you cause, as part of the [damage steps](Damage.md#4-damage-bonuses-of-the-attacker).

## What can crit

| Hit | Can crit? |
|---|---|
| Radial (guns, your explosions), Ability, Melee, Knockback | Yes, normal chance |
| Lesser (auras, strikes, storms, beams...) | Yes, but throttled (see [below](#lesser-hit-throttle)) |
| DOT ticks (the damage-over-time pool, e.g. [Time Shot](Time_Shot.md)) | Yes, at **15%** of your crit chance |
| Ice, Fire, Lightning, Arcane damage ([status effects](Status_Effects.md)) | Never |
| Hazard damage | Never (your bonuses are not applied to Hazard hits) |
| Enemy attacks | Never |

## Crit chance

Crit chance is a percentage:

```
crit chance = 1                                   (base 1%)
            + Sharpshooter                        (6% per level, max 100%)
            + Full Focus                          (15% per level, only while aiming, max 100%)
            + Hot Shot                            (12% per level)
            - Anti Crit                           (10% per level)
            + Ring Of Wisdom                      (+2% stored after each Arena island)
            - Overspill Goblet                    (25)
crit chance x 0.15 for DOT-type hits
```

- The roll is a random number from 0 to 100; the hit crits if the number is **below** your chance. 100% or more always crits. There is **no cap**.
- [Overspill Goblet](Overspill_Goblet.md) lowers the chance by 25 but rolls **3 times**; any success is a crit. With chance *c*% that gives 1 - (1 - (c - 25)/100)^3. Below 25% you never crit.
- Links: [Sharpshooter](Sharpshooter.md), [Full Focus](Full_Focus.md), [Hot Shot](Hot_Shot.md), [Anti Crit](Anti_Crit.md), [Ring Of Wisdom](Ring_Of_Wisdom.md).

### Lesser-hit throttle

Crits from **Lesser** damage (auras, strikes, beams and similar fast hits) are limited per player:

| Time since your last Lesser crit | Result of a successful crit roll |
|---|---|
| under 0.1 s | cancelled |
| 0.1 to 1 s | cancelled half of the time |
| 1 s or more | crit |

This stops very fast damage sources from triggering crit effects every frame.

## Crit damage

When a hit crits, your whole damage multiplier for that hit is multiplied by:

```
crit multiplier = (2 + Power Punch) x (1 + Critical Thinking + Ring Of Precision)
```

| Item | Adds |
|---|---|
| Base | x2 |
| [Power Punch](Power_Punch.md) | +0.4 to the first bracket per level |
| [Critical Thinking](Critical_Thinking.md) | +0.25 to the second bracket per level |
| [Ring Of Precision](Ring_Of_Precision.md) | +1.5 to the second bracket |
| [Mega Crit](Mega_Crit.md) | 10% chance per level (max 100%, raised by [Ring Of Luck](Ring_Of_Luck.md)) to multiply the crit **again by 3** |

The x2 was confirmed in a real run: 40 hits of 111 damage gave 40 x 111 plus one extra 111, so one hit did exactly double.

Example: Power Punch level 2 and Ring Of Precision: (2 + 0.8) x (1 + 1.5) = **x7**, and a Mega Crit makes it x21.

Critical Thinking also has a penalty: every hit that does **not** crit is multiplied by 0.9 per level (0.9, 0.81, 0.73...). This includes Ice, Fire, Lightning and Arcane damage, which can never crit.

![Damage of a crit vs a normal hit](img/combat_crit_damage.svg)

The crit multiplier multiplies everything else in the hit (global damage multiplier, [Danger Close](Danger_Close.md) and so on), so crits scale with all your other damage.

## Crit effects

A crit gets the *critical hit* tag (crit hitmarker sound, crit damage number). Then these perks may trigger. Each rolls its own chance, raised by [Ring Of Luck](Ring_Of_Luck.md). They do not trigger from Ice, Fire, Lightning or Arcane damage.

| Perk | Chance | Effect on a crit | Numbers |
|---|---|---|---|
| [Critical Arrow](Critical_Arrow.md) | 12%, hyperbolic | Drops an arrow strike near the hit point (random offset up to 4 m in X and Y). | 40 x perk level Lesser damage, radius 5 m (500 units), lands after 0.33 s, no knockback. |
| [Critical Blast](Critical_Blast.md) | 15%, hyperbolic | Explosion at the hit point. | 40 x perk level Lesser damage, radius 20 m (2000 units) before [Magnify](Magnify.md), no knockback. |
| [Critical Lightning](Critical_Lightning.md) | 15%, hyperbolic | Lightning strike on **one random enemy** within 100 m (10 000 units), random offset up to 2.5 m. | 0 damage, 250 [Lightning](Status_Effects.md#lightning) stacks x perk level, radius 10 m (1000 units), lands after 0.33 s. |

"Hyperbolic" means each level adds less than the one before (see [Glossary](Glossary.md)). The strikes and the blast are Lesser damage themselves, so they can crit again (subject to the throttle above).

## See also

- [Damage](Damage.md)
- [Status Effects](Status_Effects.md)
- [Explosions](Explosions.md)
- [Perks](Perks.md), [Relics](Relics.md)

<details><summary>Sources</summary>

- Crit roll and multiplier: `ACrabPS::RollCrit` `0x140d04010`. Chance = 1 + Sharpshooter (perk 18) + Full Focus (weapon mod 17, only if `0x140cf63a0` aiming) + Hot Shot (19) - Anti Crit debuff (20) + Ring of Wisdom AccumulatedBuff (relic 36) - Overspill Goblet debuff (relic 75); x0.15 for DamageType DOT (6); 3 rolls with Overspill Goblet. Lesser (4) throttle on PS+0x574 (0.1 s / 1 s, 50% roll). Multiplier = (2 + Power Punch (21)) x (1 + Critical Thinking (22) + Ring of Precision (37)); Mega Crit (86) luck roll `0x140d14b30` -> x3.
- Called from the outgoing modifier `0x140d02fc0`; skipped for types 7-10. Critical Thinking penalty at `0x140d03c85` (any hit without the crit tag).
- Crit effects in `0x140d02fc0`: Critical Arrow (23) strike `0x140d1b6b0`, offset +-400, multiplier = level; Critical Blast (87) radial 2000, 40 x level, type Lesser; Critical Lightning (108) target within 10000 (`0x140d1c010`), offset +-250, strike multiplier = level.
- Real test run: a plain Radial hit did 4551.00 at damage multiplier 1.11.
- UI values: `0x140d04e90` (chance), `0x140d04fd0` (multiplier).
- Strike data: `BP_Strike_CriticalArrow`, `BP_Strike_CriticalLightning` (data/strikes.json).

</details>
