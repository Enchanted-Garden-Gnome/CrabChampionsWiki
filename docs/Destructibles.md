# Destructibles

Destructibles are breakable objects on islands that can explode, leave zones, drop crystals or release enemies.

They are rocks, barrels, pots, [crystals](Crystals.md), mushrooms, nests and the objects some enemies and items drop (landmines, homing barrels).

## How they work

- **Health** = base health × (1 + 0.25 × current island) when "scales with island" is yes. Health and Max Health Rocks always have 1 health.
- **Nests** ([Demolition](Islands.md) islands) use a bigger formula: base × 1.5 × players × (1 + (0.25 × island) ^ (1.5 + 0.1 × loops)).
- **Armor plates** work like on enemies (each holds 15% of max health and eats one whole hit).
- **Explosion damage** is multiplied by (1 + 0.25 × island) when marked "(scales)". Most explosions deal Hazard damage, which can hurt players and enemies, but enemies only if a **player** set it off. Easy, Medium and Hard enemies then take **×5** damage (×0.2 during the Explosive Enemies or Barrel Rain [challenge](Challenge_Modifiers.md)); elites and bosses take the normal amount. See [Damage](Damage.md).
- **Size** is random between the object's MinScale and MaxScale.
- **Immunities**: almost every destructible ignores "Lesser" [damage](Damage.md) (most item side-effects). Only the Nest, Spore Mushroom and Ultra Mushroom take it. Some also ignore Melee, Radial (explosions), Ability, Ice or Hazard damage. "Only players can break it" means damage from enemies does nothing.
- **Leaks**: every hit on a barrel, rock, crystal, Cactus or Resin Hornet that does not destroy it adds a **leak**. Each leak drains **2 health every 0.2 s** (10 per second) until the object breaks, so a few hits are enough if you wait. Leaks never stop and add up. Health and Max Health Rocks are immune. Pots, landmines, mushrooms, nests and crystal shards do not leak.
- **Physics objects** (barrels, pots, landmines) can be knocked around; chaotic barrels move erratically.
- **Homing barrels** roll toward the best target within 100 m and explode when they touch it, or when their health is gone. The "Homing Barrel" of [Barrel Explosion](Barrel_Explosion.md) is yours and chases **enemies**; barrels made by enemies chase **you**.
- **Proximity mines** arm when a character comes within their radius and explode after a short delay.
- **Shards**: some objects burst into small projectiles when broken (needles, elemental shards, healing shards, crystal shards); the number is random between the min and max shown.
- **Enemies inside**: pots, crystals and nests may release enemies when they break (chance and count shown). Pots and Medium Crystals (25%) only do it while more than 5 enemies are alive on the island.
- **Nests** release an enemy many times, not only at the end: when the armor plate breaks, at the first hit on their health, each time their health falls below 75%, 50% and 25%, and when they are destroyed. One big hit that skips steps releases only one.
- **Mushrooms** explode only when their health is gone. The 2–6 small bombs of an Ultra Mushroom each grow a Spore Mushroom where they land.
- **Random pickup**: a small chance (shown in %) to drop a random item pickup; Challenge Crystals and Crystal Asteroids always drop one.

Each [biome](Biomes.md) lists which destructibles appear: **combat** objects (rocks that explode or leave zones), **reward** objects (crystals, health rocks) and **physics** objects (barrels, pots). They are placed at destructible spawn points; the spawn weight decides how common each is (e.g. Mega Crystal 0.003, Mega Challenge Crystal 0.0005, Health and Max Health Rock 0.02).

## Hazard and healing zones left behind

| Zone | Effect |
|---|---|
| Fire (Explosive Barrel, Fire Rock) | 10 m radius, 6 s, 5 [Fire](Status_Effects.md#fire) stacks every 0.25 s while on the ground in it |
| Ice (Ice Rock) | 10 m, 5 s, 20 [Ice](Status_Effects.md#ice) stacks every 0.25 s on the ground |
| Lightning (Lightning Rock) | 12.5 m, 6 s, 25 [Lightning](Status_Effects.md#lightning) stacks every 0.25 s |
| Energy ring (Energy Ring Rock) | expanding ring for 2.5 s, 0.25 damage per touch, strong knockback (1,500) |
| Black hole (Black Hole Rock) | 15 m, 5 s, pulls characters in, no damage |
| Healing (Health Rock) | 10 m, 5 s, heals 4 every 0.25 s |
| Max health (Max Health Rock) | 10 m, 4 s, +1 max health every 0.33 s |

## All destructibles

| Object | Health | Plates | Scales with island | Explosion | On break | Where / notes |
|---|---|---|---|---|---|---|
| Black Hole Rock | 30 | 0 | yes | – | 0.01% random pickup | combat: Volcanic |
| Cactus | 250 | 0 | yes | 25 dmg, 12.5 m (scales) | 6–24 CactusNeedle; 0.01% random pickup | combat: Desert |
| Challenge Crystal | 350 | 0 | yes | – | 100%: 3–6 enemies (Chaotic Grub, Enraged Grub, Fire Crab, Grenade Crab, Lightning Crab, Poison Crab, Scorpion, Shotgun Crab, Sniper Crab); 100% random pickup | reward: all; only players can break it; not on Elite, Boss |
| Chaotic Barrel | 400 | 1 | yes | 33 dmg, 15 m (scales) | – | physics: all; moves chaotically; immune to Melee |
| Crystal Asteroid | 25 | 0 | yes | – | 100% random pickup | only players can break it |
| Crystal Shard Large | 25 | 0 | yes | – | Epic crystals | only players can break it; immune to Radial |
| Crystal Shard Small | 10 | 0 | yes | – | Common crystals | only players can break it; immune to Radial |
| Enemy Homing Barrel | 15 | 1 | yes | 25 dmg, 12.5 m | – | rolls after you; immune to Melee |
| Energy Ring Rock | 25 | 0 | yes | 0 dmg, 15 m, leaves energy ring zone | 0.01% random pickup | combat: Arctic, Tropical, Volcanic |
| Explosive Barrel | 25 | 0 | yes | 25 dmg, 12.5 m (scales), leaves fire zone | – | physics: all; immune to Melee |
| Fire Rock | 25 | 0 | yes | 25 dmg, 12.5 m (scales), Fire 5, leaves fire zone | 2–6 FireShard; 0.01% random pickup | combat: Tropical, Volcanic |
| Health Rock | 1 | 0 | no | 0 dmg, 10 m, leaves healing zone | 3–3 HealthShard; 0.01% random pickup | reward: all; only players can break it; immune to Radial, Ability, Ice, Hazard |
| Homing Barrel | 15 | 0 | yes | 100 dmg, 17.5 m | – | yours: chases enemies; immune to Melee |
| Ice Rock | 25 | 0 | yes | 10 dmg, 5 m (scales), Ice 25, leaves ice zone | 2–6 IceShard; 0.01% random pickup | combat: Arctic |
| Landmine | 5 | 1 | yes | 50 dmg, 10 m (scales) | – | arms within 12.5 m, blows 0.75 s later; immune to Melee |
| Landmine Shot | 500 | 0 | yes | 200 dmg, 12.5 m | – | arms within 15 m, blows 0.5 s later; immune to Melee |
| Lightning Rock | 25 | 0 | yes | 10 dmg, 5 m (scales), Lightning 25, leaves lightning zone | 2–4 LightningShard; 0.01% random pickup | combat: Desert |
| Max Health Rock | 1 | 0 | no | 0 dmg, 10 m, leaves max-health zone | 3–3 MaxHealthShard; 0.01% random pickup | reward: all; only players can break it; immune to Radial, Ability, Ice, Hazard |
| Medium Crystal | 25 | 0 | yes | – | Common crystals; 25%: 5–15 enemies (Blocker Crab, Crab, Slug); 0.01% random pickup | reward: all; only players can break it |
| Mega Challenge Crystal | 250 | 0 | yes | – | 3–6 ChallengeCrystalShard; 0.01% random pickup | reward: all; only players can break it; not on Elite, Boss |
| Mega Crystal | 250 | 0 | yes | – | Common crystals; 8–16 CrystalShard; 0.01% random pickup | reward: all; only players can break it |
| Nest | 250 | 1 | yes | 400 dmg, 75 m | 1 enemy at each step, see above (Ant, Blocker Skull, Crab, Fire Ant, Grenade Crab, Grub, Poison Ant, Poison Slug, Shotgun Crab, Skull, Slug); 0.01% random pickup | Demolition nest |
| Open Barrel | 3000 | 10 | yes | 33 dmg, 15 m (scales) | – | moves chaotically |
| Pot | 25 | 0 | yes | – | 25%: 2–6 enemies (Blocker Crab, Crab, Slug); 0.01% random pickup | physics: Desert |
| Resin Hornet | 150 | 0 | yes | – | 100%: 1–1 enemies (Hornet) | combat: Desert; not on Elite, Boss |
| Spore Mushroom | 75 | 0 | yes | 150 dmg, 10 m, Poison 25 | – | – |
| Ultra Mushroom | 30 | 0 | yes | 200 dmg, 25 m, Poison 50 | 2–6 small bombs, each grows a Spore Mushroom | – |
| Elite Barrel Skull Homing Barrel | 25 | 0 | yes | 25 dmg, 12.5 m | – | rolls after you; immune to Melee |
| Elite Landmine Limpet Landmine | 5 | 1 | yes | 50 dmg, 10 m, leaves fire zone | – | arms within 12.5 m, blows 0.75 s later; immune to Melee |

Notes: "Landmine" is the one dropped by the Landmine Rain [challenge](Challenge_Modifiers.md); "Landmine Shot" comes from [Landmine Shot](Landmine_Shot.md) / [Landmine Explosion](Landmine_Explosion.md); "Homing Barrel" comes from [Barrel Explosion](Barrel_Explosion.md); "Enemy Homing Barrel" from the Homing Barrels [challenge](Challenge_Modifiers.md); Spore and Ultra Mushroom come from [Spore Shot](Spore_Shot.md), [Spore Explosion](Spore_Explosion.md) and [Ultra Mushroom](Ultra_Mushroom.md); Crystal Asteroid from [Crystal Asteroids](Crystal_Asteroids.md); Crystal Shards are on [Parkour](Parkour.md) islands. Which item uses which object is from the game's spawn list (DA_Spawnables); see those pages for how the item changes them.

## See also
- [Crystals](Crystals.md)
- [Explosions](Explosions.md)
- [Biomes](Biomes.md)
- [Enemy Attacks](Enemy_Attacks.md)
- [Challenge Modifiers](Challenge_Modifiers.md)

<details><summary>Sources</summary>

- Data: `data/destructibles.json`; which item uses which object: `DA_Spawnables`.
- Receiving damage `0x140ca3450` (immune types, "only players": blocks an enemy causer only `0x140ca3720`), after the hit `0x140ca3950` (explode at 0 health; nest steps at +0x350, starting at 5, `0x140ca3a27`-`0x140ca3ac0`; leak `0x140ca3c44`). Leak counter and 0.2 s timer `0x140ca2320`, tick `0x140ca0160` (2 × leaks, Radial, no causer). `bCanLeak` per object: `data/destructibles.json`.
- Homing: target search `0x140ca19e0` (hostile to the owner, 10,000 units), explode on touching the target `0x140ca2c17`. Enemies inside: `0x140ca2ca0`; on break `0x140ca151e` (chance of 50% or less needs more than 5 enemies alive).
- Start-up `0x140ca0240` (health ×(1 + 0.25 × island); nests (`bIsNest`) ×1.5 × players × (1 + (0.25 × island)^(1.5 + 0.1 × loops)); random size). Destroyed `0x140ca0bb0` (explosion scaling, crystals, drops). Hazard damage to enemies: `0x140c8533b` (player causer needed, ×5 / ×0.2, category below Elite).

</details>
