# Challenge Modifiers

Challenge modifiers are extra rules that make one [island](Islands.md) harder. They are shown on [portals](Portals.md) and on [Gauntlet](Gauntlet.md) pillars, and an island with them usually gives **one extra reward chest**.

They are not the same as [difficulty modifiers](Difficulty_Modifiers.md), which you pick in the lobby and which last the whole run.

## How you get them

| Source | Modifiers | Extra chest? |
|---|---|---|
| Arena portal (7.5% chance, at most one portal per set) | 2 random | yes, +1 chest |
| [Death Wish](Blessings.md) blessing | 10 random (never One Hit) | no (Death Wish gives a Legendary chest instead) |
| [Gauntlet](Gauntlet.md) pillars | 1 per wave you start | no (Gauntlet gives its own rewards) |
| [Impossible Mode III](Difficulty_Modifiers.md#impossible-mode-iii) difficulty modifier | 3 random on every Elite and Boss portal (never One Hit, Twinned Enemies, Explosive Enemies) | no |

"Random" means any of the 26 modifiers, all equally likely, without repeats on one island.
The extra chest is one more copy of the island's normal reward chest (see [Chests](Chests.md)).

## List of modifiers

Damage numbers below are base values from the game data; everything made by enemies is multiplied by the [enemy damage multiplier](Enemy_Scaling.md#damage).

| # | Modifier | In-game text | Details |
|---|---|---|---|
| 1 | One Hit | "Enemies can be eliminated in one hit but so can you!" | During the island every hit deals 100,000,000 damage, to enemies and to you. Both of your safety nets are off: the one-shot protection and the death protection that normally leaves you at 1 health (see [Health](Health.md)). |
| 2 | No Healing | "Healing is disabled for this island" | All healing is blocked. Always the first Gauntlet modifier. |
| 3 | Mirrored Projectiles | "Enemies fire projectiles back at you when hit" | A hit enemy fires a projectile back at the attacker (at most one every 0.1 s per enemy). Projectile: 20 damage, 2 m (200 units) blast, fast (6500 speed). |
| 4 | Shrapnel | "Enemies explode into a burst of projectiles when eliminated" | 22 shrapnel projectiles. Each: 8 damage, 5 m (500 units) blast, bounces up to 16 times, lasts 4 s. |
| 5 | Homing Thorns | "Enemies explode into a cluster of homing thorns when eliminated" | Homing thorn projectiles: 15 damage, 1.5 m blast, 3 s life. |
| 6 | Homing Barrels | "Enemies spawn homing explosive barrels when eliminated" | A homing barrel drops from 10 m above the enemy. Explodes for 25 damage in 12.5 m (1250 units). |
| 7 | Elemental Explosions | "Enemies explode into a random elemental damage area when eliminated" | Leaves a patch that adds stacks every 0.25 s: Ice 42.2% (20 stacks, 10 m radius, 5 s), Fire 25% (5 stacks, 10 m, 6 s), Lightning 18.75% (25 stacks, 12.5 m, 6 s, also hits you in the air) or Poison 14.1% (15 stacks, 15 m, 5 s). |
| 8 | Energy Rings | "Enemies spawn energy rings when eliminated" | An expanding ring (speed 2500) that deals 10 damage, lasts 3 s. |
| 9 | Spike Strikes | "Enemies spawn spike strikes when eliminated" | A spike strike: 20 damage in 12.5 m (1250 units) after 0.5 s. |
| 10 | Twinned Enemies | "Enemies spawn in pairs" | Enemies spawn twice. Also doubles the Immortal Snails from other sources. |
| 11 | Thick Skin | "Enemies spawn in with heavy damage reduction that decays over time" | Enemies start taking only 50% damage. This goes up by 0.625 percentage points every 0.25 s, so after about 20 s they take full damage. |
| 12 | Buffed Enemies | "All enemies spawn with a random powerful buff" | Every enemy gets a random [enemy buff](Enemy_Buffs.md) (normally no enemy does, or 25% with the Buffed Enemies difficulty modifier). |
| 13 | Speedy Enemies | "Enemies move much faster than normal" | Enemy movement speed x2.25. |
| 14 | Jumpy Enemies | "Enemies jump around constantly" | Enemy jump chance +20 and dash chance +10 (AI settings). |
| 15 | Icy Enemies | "All enemy attacks freeze you" | Enemy attacks add 50 [Ice](Status_Effects.md#ice) stacks. |
| 16 | Fiery Enemies | "All enemy attacks ignite you" | Enemy attacks add 15 [Fire](Status_Effects.md#fire) stacks. |
| 17 | Poisonous Enemies | "All enemy attacks poison you" | Enemy attacks add 15 [Poison](Status_Effects.md#poison) stacks. |
| 18 | Explosive Enemies | "Explosive enemies are much more likely to spawn and you don't have the usual immunity to their explosion damage when eliminating them" | Explosive enemies (slugs, pufferfish, snails) spawn more and their death blast can hurt you. |
| 19 | Immortal Snails | "Two immortal snail spawn with the other enemies: they are lethal up close" | +2 [Immortal Snails](Immortal_Snail.md) at the start of the island (x2 with Twinned Enemies). |
| 20 | Starfish Party | "A bonus pack of starfish spawn with the other enemies" | 10 extra [Starfish](Starfish.md) spawn together. |
| 21 | Barrel Rain | "Barrels rain down from the sky at random" | One explosive barrel falls every 0.5 s. Barrel: 25 damage in 12.5 m, leaves fire. |
| 22 | Landmine Rain | "Landmines rain down from the sky at random" | One landmine falls every 0.5 s. Landmine: 50 damage in 10 m. |
| 23 | Meteor Shower | "Meteors rain down from the sky at random" | Every 0.5 s a meteor strike lands within 30 m of a random spawn point: 40 damage in 15 m after a 3 s warning. |
| 24 | Freezing Ground | "Patches of icy ground appear on this island" | 10 icy patches with a 15 m (1500 units) radius, last 240 s; standing on them adds 100 Ice stacks every 0.25 s, × (1 + 0.25 × island number). |
| 25 | Burning Ground | "Patches of burning ground appear on this island" | 10 burning patches with a 15 m radius, 240 s; 10 Fire stacks every 0.25 s while on the ground, × (1 + 0.25 × island number). |
| 26 | Heavy Crab | "Movement speed reduced by 25%" | Your walk speed x0.75 and your gravity x1.15 (you fall faster). |

Rain modifiers start with the island and tick every 0.5 s. "Every 0.5 s" applies to each active rain modifier separately.

## Notes

- Modifiers last only for the island they are on; they are cleared when the island's rewards are handed out.
- Death Wish can stack many modifiers, so rain, ground and enemy modifiers often come together.
- The patches left by enemies (Elemental Explosions) have their stacks multiplied by the [enemy damage multiplier](Enemy_Scaling.md#damage).
- Explosive enemies are the ones marked explosive in the data: [Slug](Slug.md), [Fire Slug](Fire_Slug.md), [Ice Slug](Ice_Slug.md), [Lightning Slug](Lightning_Slug.md), [Poison Slug](Poison_Slug.md), [Pufferfish](Pufferfish.md) and [Immortal Snail](Immortal_Snail.md).

## See also
- [Portals](Portals.md)
- [Blessings](Blessings.md)
- [Gauntlet](Gauntlet.md)
- [Difficulty Modifiers](Difficulty_Modifiers.md)
- [Elite Enemies](Elite_Enemies.md)

<details><summary>Sources</summary>

- Modifiers are `ECrabChallengeModifier` 1-26. Random pick without repeats: `0x140cd16b0`; `HasChallengeModifier` `0x140cd0510`.
- Portal modifiers (7.5%, 2 random) and Impossible Mode III (3 random, `0x140ce0f58`): `0x140ce01e0`. Death Wish: `0x140cc77d0`. Gauntlet pillars: `0x140c8e7b0`.
- Extra chest for modifiers: `0x140ce1cb0`. Cleared with the blessing in `0x140cd30a0`.
- One Hit damage 1e8: `0x140c77df0`; one-shot protection off `0x140c780e0`, death protection off `0x140c7812c`. Death effects (Mirrored, Shrapnel, Homing Thorns/Barrels, Elemental Explosions, Energy Rings, Spike Strikes): `0x140c85540`. Thick Skin / looping elites start at 50% `CurrentDamageReduction`: `0x140c80550`, ramp +0.00625 per enemy update (every 0.25 s, `0x140c89140`). Buff chance, Speedy, Jumpy: `0x140c82f70`. Icy/Fiery/Poisonous: `0x140c80550`.
- Rain modifiers (0.5 s tick): `0x140cdc420`. Ground patches (10 each, stacks × (1 + 0.25 × island) at `0x140ce6ea2` / `0x140ce7005`), Crystallized, Glasshouse: `0x140ce5a30`. Elemental Explosions pick `0x140c85a7c`. Immortal Snails, Starfish Party: `0x140cdd700`. Heavy Crab: `0x140cf48b0`.
</details>
