# Enemy Scaling

Enemies get more health, damage and speed as the run goes on.

At the start of each island the game works out four multipliers for every enemy on it: **health**, **damage**, **movement speed** and **action speed**. They depend on the island number, [loops](Looping.md), the number of players and some [difficulty modifiers](Difficulty_Modifiers.md).

Words used below: `i` = current island number (1, 2, 3 …), `L` = completed loops = floor((i − 1) / 28) (0 on islands 1–28, 1 on 29–56 …), `f` = floor(i / 7) (0 on islands 1–6, 1 on 7–13, 2 on 14–20 …).

## Health

Enemy max health = BaseMaxHealth × **health multiplier** × extra factors. The multiplier:

```
H = 1.3 + 1.1 × f ^ (e)            e = 1.33 + 0.1 × L   (× 1.25 when L ≥ 2)
H × 0.66 on islands 1–7, × 0.75 on 8–14, × 0.9 on 15–21, × 1 after
H × (1 + 0.5 × f)                  (skipped on island 7 only)
H × (1 + 0.5 × L)
H × (1 + 0.5 × (players − 1))      players = living players
H × 1.45
```

On [elite](Elite_Enemies.md) and [boss](Bosses.md) islands the player part is `1 + (0.75 + 0.33 × L) × (players − 1)` instead.

![Enemy health multiplier by island (solo)](img/enemies_health_multiplier.svg)

| Island | 1–6 | 7 | 8–13 | 14 | 15–20 | 21 | 22–27 | 28 | 29–34 | 56 |
|---|---|---|---|---|---|---|---|---|---|---|
| Health × (solo) | 1.24 | 2.30 | 3.92 | 8.84 | 10.61 | 19.71 | 21.90 | 35.90 | 60.59 | 248 |

Checked in two real runs (islands 1–30 without modifiers, islands 1–8 with Nightmare and Ultra Chaos): all 729 enemies we logged had exactly the health this formula gives.

The multiplier only changes when `f` changes, so it jumps on islands 7, 14, 21, 28 (the last island of each biome: an [elite](Elite_Enemies.md), or the [boss](Bosses.md) on 28) and mostly stays flat in between. Example: a [Crab](Crab_Enemy.md) (15 health) has 19 health on island 1 and 538 on island 28.

Extra health factors applied to each enemy:

| Factor | Effect |
|---|---|
| [Double Trouble](Double_Trouble.md) (any player) | + its debuff (50% per level) added to a ×1 base, together with Healthy |
| [Healthy](Enemy_Buffs.md) buff | +1 (so ×2 with no Double Trouble) |
| Elite on a normal island | ×0.75 |
| Boss on a normal island | ×0.5 |
| Spawned by another enemy's death | starts at 50% of its max health |
| Minimum | 1 health |

### Armor plates

Some enemies have armor plates (number on each enemy page). Each plate holds **15% of the enemy's max health**. Damage hits the plate first; when a plate breaks, the rest of that hit is lost, then the next plate fills up. So every plate is worth 15% extra health and always eats one whole hit. (Unblockable damage and [Full Metal Jacket](Full_Metal_Jacket.md) skip plates.)

### Reduced damage taken

While [looping](Looping.md), elites and bosses start out taking only **half** of all damage and status-effect stacks, and recover to full over about 20 s. The Thick Skin [challenge](Challenge_Modifiers.md) does the same to every enemy. [Limpets](Limpet.md) take 25% and [Elite Landmine Limpets](Elite_Landmine_Limpet.md) 20% while they are not attacking. See [Enemy Attacks](Enemy_Attacks.md#enemies-that-take-reduced-damage).

## Damage

Every hit an enemy deals (and the status effect stacks it adds) is multiplied by the **damage multiplier**:

```
D = 0.75 × (0.225 × i ^ (1.1 × m) + 0.75)      m = 1.1 when L ≥ 2, else 1
```

On an elite island in the first biome the `+ 0.75` becomes `+ 0.495`. The [Angered](Enemy_Buffs.md) buff multiplies it by 1.5.

![Enemy damage multiplier by island](img/enemies_damage_multiplier.svg)

| Island | 1 | 4 | 7 | 10 | 14 | 21 | 28 | 29 | 42 | 57 |
|---|---|---|---|---|---|---|---|---|---|---|
| Damage × | 0.73 | 1.34 | 2.00 | 2.69 | 3.64 | 5.37 | 7.16 | 7.42 | 10.86 | 23.1 |

Example: a Crab claw (15 base) hits for about 11 on island 1 and 107 on island 28. Stacks are rounded to whole numbers.

- Strikes, hazard zones, barrels and landmines made by an enemy get the same multiplier once, when they are created.
- Damage of Ice, Fire, Lightning and Arcane type (status effect ticks) is not multiplied.
- Barrels and rocks that belong to the island don't use this multiplier. They have their own scaling (see [Destructibles](Destructibles.md)).

## Speed

- **Movement speed** multiplier = 0.5 × (1 + 0.25 × L). Enemies move at half the walk speed on their page until you loop (checked in a real run: ×0.5 on islands 1–28, ×0.625 on 29–30).
- On top of that: ×0.75 in [water](Biomes.md), ×1.66 on ice.
- **Charges** ignore this multiplier: a ram goes up to the full base walk speed × the ram's own factor (×5 for [Grubs](Grub.md)).
- **Action speed** = 0.75. The waiting time between attacks (TimeBetweenActionsMin/Max in the data) is divided by it, so enemies wait 1.33× longer than the data says (at least 0.1 s / 0.25 s). Each enemy also adds its own fixed 0.01–0.25 s. How long the attacks themselves take is on [Enemy Attacks](Enemy_Attacks.md#how-enemies-attack).
- [Speedy](Enemy_Buffs.md) buff and the Speedy Enemies [challenge](Challenge_Modifiers.md): movement ×2.25. [Frenzied](Enemy_Buffs.md): action speed ×2 and attack animations play 2× faster.

## Difficulty modifiers

| Modifier | Effect on scaling |
|---|---|
| Nightmare | Health: base 2.6 instead of 1.3, exponent 1.5 + 0.225 × L, biome factor 0.65 per `f` instead of 0.5. Damage: `+1.75` instead of `+0.75`, exponent base 1.25 + 0.1 × L. Movement base 1.0 (double). |
| Ultra Chaos | Action speed 2.0 instead of 0.75; movement base +0.25. |
| Impossible Mode I | Health exponent ×1.4, and the player health part ×1.4. When looping also: health per-`f` factor ×1.4, movement per loop 0.5, action speed +0.25, damage exponent +0.1 and `+0.25` more. |
| Buffed Enemies | 25% chance of a random [buff](Enemy_Buffs.md) (see that page). |

Nightmare, Ultra Chaos and Impossible Mode text in the game: "Enemy health, damage and movement speed doubled", "Enemy spawn and attack speed doubled", "Enemy health scaling increased by 40%. Difficulty scaling when looping doubled".

## Special modes

| Mode | Health multiplier | Other |
|---|---|---|
| [Horde](Islands.md) | normal × 0.5, then ×1.025 per wave | move ×1.005, damage ×1.001 per wave |
| [Arcade](Arcade.md) | fixed 0.33 | movement 1 + 0.005 × wave |
| [Holdout](Holdout.md) | 0.2 + 0.01 × min(wave, 50) | – |
| [Gauntlet](Gauntlet.md) | recalculated every wave | – |

## Destructibles and turrets

[Destructibles](Destructibles.md) get ×(1 + 0.25 × i) health (nests: see that page). [Turrets](Turrets.md) use the same ×(1 + 0.25 × i).

## See also
- [Enemy Spawning](Enemy_Spawning.md)
- [Enemy Buffs](Enemy_Buffs.md)
- [Difficulty](Difficulty.md)
- [Looping](Looping.md)
- [Health](Health.md)
- [Damage](Damage.md)

<details><summary>Sources</summary>

- Health multiplier `0x140cd0130`. Island stats `0x140cdc7e0` writes `FCrabEnemyStats` at LM+0x500 (Health, MovementSpeed, ActionSpeed, Damage).
- Extra exponent from loop 2 on: `0x140cd1640`. Applied to each enemy: `0x140c82f70` (health factors, buffs, wait time / action speed with minimum 0.1 / 0.25 s); movement `0x140c811a0` (ram branch first, ice floor x1.66), water ×0.75 `0x140c98100`; damage at hit time `0x140c804b0` (skipped for Hazard, `0x140c77e4a`). Hazard sources get the multiplier when spawned: strikes `0x140c884e9`, zones and objects left by enemy projectiles `0x140d46e49`, proximity zones `0x140c8037d`.
- Armor plate health 15%: `0x140c988d0`; plates in damage handling `0x140c77df0`.
- Reduced damage taken: set `0x140c80550`, applied `0x140c85488`, recovery `0x140c892d3`.
- Destructible health `0x140ca0240`; turret health `0x140d1ddb0`.

</details>
