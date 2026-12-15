# Crab

The crab is the character you play. Every player uses the same crab; only the loadout, items and [cosmetics](Cosmetics.md) differ. This page lists the crab's base stats and what changes them. (For the enemy called Crab, see [Crab (enemy)](Crab_Enemy.md).)

## Base stats

| Stat | Value | Notes |
|---|---|---|
| Max health | **250** | See [Max health](#max-health) |
| Armor plates | 0 | Gained from items, see [Health](Health.md#armor-plates) |
| Health regeneration | none | Only from items like [Regenerator](Regenerator.md) |
| Walk speed | 10.5 m/s (1050 units/s) | See [Movement](Movement.md) |
| Acceleration | 65 m/s² | |
| Gravity | 58.8 m/s² | Gravity scale 2.4 × world gravity 24.5 m/s² |
| Highest step | 0.25 m | Steepest walkable slope: 60° |
| Ground friction | 6 | |
| Air control | 1 (full) | |
| Jump (flip) | 25 m/s upward, 5.3 m high | Jump on the ground; 0.85 s in the air |
| Dash | 20.5 m/s + 10 m/s up | Jump in the air; 1 charge, 0.5 s recharge |
| Slide | up to 2.3x walk speed | |
| Size (scale) | 1 | [Big Bones](Big_Bones.md) makes you bigger |
| [Status effect](Status_Effects.md) stacks taken | **25%** of normal | Fire, Lightning and Arcane stop at **50**; Poison at 200; Ice has no limit. Enemies take 100% with no real limit |
| Freeze length | 1 s | Can be frozen again only after 5 s |
| Shock | at most once per 1 s | |
| Hit cooldown | 0.15 s | Radial, Ability, Melee and Hazard hits within 0.15 s of the last hit that damaged you are ignored (see [Damage](Damage.md#3-shared-checks-all-characters)) |
| Knockback damage | immune | You can still be pushed, see [Knockback](Knockback.md) |
| One-shot protection | yes | See [Death](#death-and-game-over) |
| Death protection | yes | See [Death](#death-and-game-over) |
| Interaction search radius | 6 m (600 units) | How far the game looks for things to interact with |

The game's base player class has a few different defaults (walk speed 1500, air control 0.8, dash 2000 + 1500 up, flip 20 m/s with a 1 m/s forward push), but the real crab overrides them with the values above.

## Max health

Max health is worked out from two parts:

```
Max health = (Base max health + flat bonuses) x (Health multiplier + multiplier bonuses) x (1 - penalties)
```

- **Base max health** starts at 250 and is raised for good by items such as [Fortitude](Fortitude.md), [Valued Customer](Valued_Customer.md), [Personal Space](Personal_Space.md) or [Liquid Core](Liquid_Core.md). Flat bonuses also come from [Mango](Mango.md) and [Ring Of Tankiness](Ring_Of_Tankiness.md).
- **Health multiplier** starts at 1 (100%). It is raised for good by [Ring Of Vigor](Ring_Of_Vigor.md), and while you hold them by [Banana](Banana.md), [Leap Of Faith](Leap_Of_Faith.md), [Bribe](Bribe.md), [Double Trouble](Double_Trouble.md), [Juggernaut](Juggernaut.md) and [Big Bones](Big_Bones.md).
- **Penalties**: [Glass Cannon](Glass_Cannon.md) and [Workaholic](Workaholic.md) lower the multiplier (the result never drops below 1%).
- Max health is never below 1.

See [Health](Health.md) for armor, healing and damage taken.

## Size

- The crab's size multiplier starts at 1.
- Each time you pick up [Big Bones](Big_Bones.md), your size grows by its debuff (10% per level). Size never goes below 10%.
- A bigger crab has a bigger body (easier to hit) and the camera moves further back to match.
- Size is saved with your run.

## Camera

- The camera sits 5 m behind you, times your size.
- When you look up, it moves in close (down to 0.5 m) so the ground does not block the view.
- Default field of view is 90 (Settings). Aiming zooms in by the weapon's aiming field-of-view value (see [Shooting](Shooting.md#aiming)).
- Aim assist (for controllers) pulls your aim toward targets. Default strength is 0.33 in Settings.

## Loadout and inventory

- You start a run with the [weapon](Weapons.md), [ability](Abilities.md) and [melee weapon](Melee_Weapons.md) you picked in the [Lobby](Lobby.md) (or a random set from the [Randomizer](Randomizer.md)).
- Each weapon comes with a starting [weapon mod](Weapon_Mods.md).
- Everything else you collect (mods, [perks](Perks.md), [relics](Relics.md), [crystals](Crystals.md), [keys](Keys.md)) is stored on your player, not on the crab body. It is kept from island to island. See [Inventory](Inventory.md).

## Death and game over

When a hit would bring you to 0 health, two safety rules are checked first (details on [Health](Health.md#protection-from-dying)):

1. **One-shot protection**: if you had at least **85%** of your max health before the hit, you survive at **15%** of your max health. Does not work with the One Hit [challenge modifier](Challenge_Modifiers.md).
2. **Death protection**: once, you survive a killing blow with **1 health**. It does not work with the No Safety Net [difficulty modifier](Difficulty_Modifiers.md), the One Hit challenge modifier or on [Holdout](Holdout.md) islands. It works once per life, which normally means once per run, because your crab keeps the same body between islands (checked in a real run of 30 islands). [Grave Dodger](Grave_Dodger.md) heals you when it triggers.

If neither applies you are **eliminated**:

- Your crab falls over as a ragdoll and the body is removed after 5 s.
- The game shows what eliminated you: an enemy, "yourself", "ice", "fire", "lightning", "arcane" or "time itself" (running out of time).
- **Solo**: the run is over ([Runs](Runs.md)).
- **Co-op**: you watch a teammate and can be revived. The run only ends when every player is eliminated. See [Multiplayer](Multiplayer.md).

## See also

- [Movement](Movement.md)
- [Controls](Controls.md)
- [Multiplayer](Multiplayer.md)
- [Health](Health.md)
- [Inventory](Inventory.md)
- [Stats](Stats.md)

<details><summary>Sources</summary>

- The crab is the Blueprint `BP_C` (class `ACrabPlayerC`). Its values: data/player.json (`BaseMaxHealth` 250, `BaseWalkSpeed` 1050, `MaxAcceleration` 6500, `BaseGravityScale` 2.4, `GroundFriction` 6, `AirControl` 1, `FlipHeight` 2500, `DashSpeed` 2050, `DashHeight` 1000, `BaseDashCooldown` 0.5, `DebuffStackMultiplier` 0.25, `DebuffStackLimit` 50, `FreezeDuration` 1, `MinTimeBetweenFreezes` 5, `MinTimeBetweenShocks` 1, `MinTimeBetweenDamageEvents` 0.15, `bIsImmuneToKnockbackDamage`, `LifeSpanCleanupTime` 5, HC `bHasOneShotProtection` / `bHasDeathProtection`). Native class defaults: `ACrabC` constructor `0x140c96d90`, `ACrabPlayerC` constructor `0x140cf1190`.
- Live values (gravity, step height, slope): read from the running game. Same body on all 30 islands: seen in a real test run.
- Poison limit (not in data): C+0x6C8 = 200 in `0x140c96d90`; enemy `DebuffStackLimit` in data is 999999999 (the native default 99 is overridden).
- Max health: `0x140d0a2f0` / `0x140d07180` / base `0x140d04650`.
- Size: `0x140d02b80` (min 0.1), apply `0x140cfd510`; Big Bones on pickup `0x140cf82a0`.
- Protections: `0x140c77df0` (see [Health](Health.md) sources). Elimination handling: `0x140cc4c50`.
- Settings defaults (CrabSettingsSG): FOV 90, AimAssistStrength 0.33.

</details>
