# Turrets

Turrets are small allied guns that shoot enemies on their own and break after about 8 seconds.

Your [ability](Abilities.md) places them if you own a turret [ability mod](Ability_Mods.md).

## The turrets

| Turret | Ability mod | Shots per second | Spread | Projectile | Base damage per hit |
|---|---|---|---|---|---|
| Sentry Turret | [Sentry Turret](Sentry_Turret.md) | 4 | 100 | fast bullet (150 m/s, 0.5 s life) | 10 |
| Sniper Turret | [Sniper Turret](Sniper_Turret.md) | 0.66 | 25 | fast bullet (150 m/s, 0.5 s life) | 100 |
| Mortar Turret | [Mortar Turret](Mortar_Turret.md) | 0.5 | 250 | arcing shell (40 m/s, gravity 2) | 150 in a 15 m blast |
| Wave Turret | [Wave Turret](Wave_Turret.md) | 0.66 | 50 | slow piercing wave (30 m/s, pierces 99, hits enemies within 5 m of it) | 25 |
| Beam Turret | [Beam Turret](Beam_Turret.md) | 0.5 | 10 | slow orb (10 m/s) carrying a beam: 6 damage every 0.033 s, 75 m long, grows over 2 s, lasts 5 s | 6 per tick |

Damage per hit = the projectile's damage × the turret's damage multiplier; that multiplier is `turret mod level × (1 + Enhanced Turrets)`, with [Enhanced Turrets](Enhanced_Turrets.md) giving +50% per level.

[Twin Ring](Twin_Ring.md) doubles every turret you place. At most 75 turrets can exist at once.

## Common rules (all turrets)

| Property | Value |
|---|---|
| Base health | 50 |
| Health scaling | × (1 + 0.25 × current island) |
| Health loss | 12.5% of its (island-scaled) max health on every target search, i.e. every 1 s |
| Lifetime | about 8 s (16 s with [Ring Of Healthy Turrets](Ring_Of_Healthy_Turrets.md)) |
| Target search | every 1 s (first search after a random 0.1–1 s), range 100 m (10,000 units) |
| Turn speed | 12 |

[Ring Of Healthy Turrets](Ring_Of_Healthy_Turrets.md) doubles a turret's max health, but the health loss per second stays the same (it is worked out before the doubling), so the turret lasts about twice as long.

The ring's text says +200% health, but the code gives +100% (×2).

Turrets do not target **Shielded** enemies (see [Enemy Buffs](Enemy_Buffs.md)) until a [melee](Melee.md) hit breaks the shield.

## See also
- [Ability Mods](Ability_Mods.md)
- [Abilities](Abilities.md)
- [Projectiles](Projectiles.md)
- [Enemy Buffs](Enemy_Buffs.md)

<details><summary>Sources</summary>

- Turret data: `data/turrets.json`. Start-up `0x140d1ddb0` (health, drain, Ring Of Healthy Turrets); search and drain `0x140d1d8e0`; time between shots = 1 ÷ FireRate `0x140d1e3af`; DPS number shown in the menu `0x140d1dbd0`.
- Damage multiplier `0x140d4a07b`; Twin Ring `0x140d48b27`; cap 75 `0x140cd9e30`.

</details>
