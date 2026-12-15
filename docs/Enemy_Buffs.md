# Enemy Buffs

An enemy buff is a random "powerful buff" an enemy can spawn with, such as a shield or double health.

A buffed enemy shows the buff name above its health bar. An enemy has at most one buff, and keeps it until it dies (only Shielded can be broken).

## When enemies get a buff

Buffs are only rolled when the enemy is created:

| Source | Chance | Who |
|---|---|---|
| Buffed Enemies ([difficulty modifier](Difficulty_Modifiers.md)) | 25% | normal (non-lesser) enemies of category Easy, Medium or Hard |
| Buffed Enemies + Impossible Mode III | 25% | also [elites](Elite_Enemies.md) and [bosses](Bosses.md) |
| Buffed Enemies ([challenge modifier](Challenge_Modifiers.md)) | 100% | every enemy, including lesser ones |

The challenge sets the chance to 100% and overrides the modifier. Lesser enemies (summons, [Mini Pumpkins](Mini_Pumpkin.md)) only get buffs from the challenge.

Checked in a real run with the Buffed Enemies modifier: 63 of 264 normal enemies had a buff (24%).

The buff is chosen evenly at random from the nine buffs below, minus the ones the enemy is banned from (its "Cannot get buffs" list).

## The buffs

| Buff | What it does |
|---|---|
| Shielded | The shield blocks every hit completely, except Unblockable damage and hits that pierce armor and shields ([Full Metal Jacket](Full_Metal_Jacket.md)). Those two do their damage but leave the shield up. A player's [melee](Melee.md) hit **breaks the shield for good** and still deals its damage. While shielded, the enemy is also skipped by [turrets](Turrets.md) and some automatic targeting. |
| Armored | Gets an extra [armor plate](Enemy_Scaling.md#armor-plates) worth 15% of its max health. |
| Healthy | Max health ×2 (adds +1 to the health factor, together with [Double Trouble](Double_Trouble.md)). |
| Regenerating | After it has not been hurt for 1 s (Easy), 2 s (Medium) or 4 s (Hard, Elite, Boss), it heals 20% / 10% / 5% / 1% (Elite and Boss) of its max health every 0.5 s until hurt again. |
| Resurrecting | When it dies, it comes back as copies of itself: 1 copy (Hard and stronger), 2 copies (Medium) or 3 copies (Easy). Copies have half health, are counted for clearing the island and cannot resurrect again. Only happens if at least one other enemy is still alive, and not if the 25% on-death spawn already happened. |
| Angered | Damage ×1.5. |
| Frenzied | Action speed ×2 (half the wait between attacks) and attack animations play twice as fast, so you have half the time to react. Attacks that fire again and again fire about half as many times, because the attack is shorter. See [Enemy Attacks](Enemy_Attacks.md#how-enemies-attack). |
| Speedy | Movement speed ×2.25 (not during a charge). |
| Jumpy | Jump chance +12.5% and dash chance +4%. Every 0.5–2 s an enemy that stands on the ground rolls both chances. |

Related challenge modifiers use the same effects on every enemy: Speedy Enemies (movement ×2.25), Jumpy Enemies (jump +20, dash +10), Thick Skin (damage factor 0.5). The Icy, Fiery and Poisonous Enemies challenges add [Ice](Status_Effects.md#ice) 50, [Fire](Status_Effects.md#fire) 15 or [Poison](Status_Effects.md#poison) 15 stacks to every enemy's hits.

## Who cannot get which buff

| Buff | Enemies that can never get it |
|---|---|
| Shielded | [Ancient Rock](Ancient_Rock.md), [Blocker Crab](Blocker_Crab.md), [Crab](Crab_Enemy.md), [Elite Hornet](Elite_Hornet.md), [Enraged Grub](Enraged_Grub.md), [Fire Slug](Fire_Slug.md), [Homing Grub](Homing_Grub.md), [Hornet](Hornet.md), [Ice Crab](Ice_Crab.md), [Ice Pumpkin](Ice_Pumpkin.md), [Ice Slug](Ice_Slug.md), [Immortal Snail](Immortal_Snail.md), [Lightning Slug](Lightning_Slug.md), [Mini Scorpion](Mini_Scorpion.md), [Minigun Crab](Minigun_Crab.md), [Poison Slug](Poison_Slug.md), [Pufferfish](Pufferfish.md), [Scorpion](Scorpion.md), [Slug](Slug.md), [Starfish](Starfish.md) |
| Armored | – |
| Healthy | [Ancient Rock](Ancient_Rock.md), [Barrage Skull](Barrage_Skull.md), [Chaotic Grub](Chaotic_Grub.md), [Enraged Grub](Enraged_Grub.md), [Fire Ant](Fire_Ant.md), [Fire Crab](Fire_Crab.md), [Fire Skull](Fire_Skull.md), [Grenade Crab](Grenade_Crab.md), [Hammer Crab](Hammer_Crab.md), [Homing Grub](Homing_Grub.md), [Ice Ant](Ice_Ant.md), [Ice Skull](Ice_Skull.md), [Laser Crab](Laser_Crab.md), [Launcher Crab](Launcher_Crab.md), [Lightning Ant](Lightning_Ant.md), [Lightning Crab](Lightning_Crab.md), [Lightning Skull](Lightning_Skull.md), [Minigun Crab](Minigun_Crab.md), [Poison Crab](Poison_Crab.md), [Poison Skull](Poison_Skull.md), [Shotgun Crab](Shotgun_Crab.md), [Sniper Crab](Sniper_Crab.md), [Target Dummy](Target_Dummy.md) |
| Regenerating | – |
| Resurrecting | all [elites](Elite_Enemies.md), both [bosses](Bosses.md), [Immortal Snail](Immortal_Snail.md) |
| Angered | – |
| Frenzied | [Ancient Rock](Ancient_Rock.md), [Blocker Crab](Blocker_Crab.md), [Crab](Crab_Enemy.md), [Elite Beam Skull](Elite_Beam_Skull.md), [Fire Crab](Fire_Crab.md), [Fire Slug](Fire_Slug.md), [Grenade Crab](Grenade_Crab.md), [Hammer Crab](Hammer_Crab.md), [Ice Crab](Ice_Crab.md), [Ice Pumpkin](Ice_Pumpkin.md), [Ice Slug](Ice_Slug.md), [Immortal Snail](Immortal_Snail.md), [Laser Crab](Laser_Crab.md), [Launcher Crab](Launcher_Crab.md), [Lightning Crab](Lightning_Crab.md), [Lightning Slug](Lightning_Slug.md), [Mini Scorpion](Mini_Scorpion.md), [Minigun Crab](Minigun_Crab.md), [Poison Crab](Poison_Crab.md), [Poison Slug](Poison_Slug.md), [Pufferfish](Pufferfish.md), [Scorpion](Scorpion.md), [Shotgun Crab](Shotgun_Crab.md), [Slug](Slug.md), [Sniper Crab](Sniper_Crab.md), [Starfish](Starfish.md) |
| Speedy | all slugs, [Pufferfish](Pufferfish.md), [Immortal Snail](Immortal_Snail.md) |
| Jumpy | [Ancient Rock](Ancient_Rock.md), [Elite Beam Skull](Elite_Beam_Skull.md), [Starfish](Starfish.md) |

## See also
- [Enemy Scaling](Enemy_Scaling.md)
- [Difficulty Modifiers](Difficulty_Modifiers.md)
- [Challenge Modifiers](Challenge_Modifiers.md)
- [Enemies](Enemies.md)

<details><summary>Sources</summary>

- Buff roll and effects: `0x140c82f70` (Healthy `0x140c831e6`, Angered `0x140c831f4`, Frenzied `0x140c83212`, Speedy `0x140c8322c`, Jumpy `0x140c8324a`, Armored `0x140c83328`). Buff enum `ECrabEnemyBuff`, stored at enemy+0x7E8.
- Shielded: enemy receive-damage `0x140c850a0`. Unblockable (type 12) `0x140c850d5`; ArmorAndShieldPenetration tag (6) `0x140c85424`; hostile Melee hit sets the buff to None `0x140c85100`. Targeting skips: `0x140d1d8e0` (turrets), `0x140d14360`, `0x140d00a10`.
- Regenerating: `0x140c889d0` (heals every 0.5 s: timer `0x140c78430`), delay `0x140c85540`. Jump and dash rolls `0x140c7f3f0`. Resurrecting: `0x140c81330`.
- Thick Skin `0x140c80721`; Icy / Fiery / Poisonous Enemies `0x140c80550`.

</details>
