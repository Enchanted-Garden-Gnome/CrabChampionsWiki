# Randomizer

The Randomizer is a free machine in the [Lobby](Lobby.md) that swaps your weapon, ability and melee weapon for random unlocked ones.

Its prompt is "RANDOMIZE STARTING LOADOUT". The new loadout is what you start your next run with.

## What it does

When you interact with it:

1. It takes the list of [weapons](Weapons.md) you have unlocked, removes the one you are holding, and picks one of the others at random (every weapon equally likely).
2. It does the same for your [ability](Abilities.md).
3. It does the same for your [melee weapon](Melee_Weapons.md).
4. The three new items are equipped right away.

So each use always changes all three, as long as you have at least two unlocked of each. It costs nothing and can be used as often as you like. Only unlocked items can be chosen (see [Unlocks](Unlocks.md)).

## Not to be confused with

- The **Random Totem** ("RANDOMIZE YOUR ENTIRE INVENTORY") during a run, which rerolls your mods and perks (see [Totems](Totems.md)).
- The Random [chest](Chests.md), which gives items from any loot pool.

## See also

- [Lobby](Lobby.md)
- [Unlocks](Unlocks.md)
- [Weapons](Weapons.md)
- [Totems](Totems.md)

<details><summary>Sources</summary>

- Randomizer actor `BP_Randomizer`; interact `0x140c90bc0` (random weapon / ability / melee weapon from the unlocked lists, excluding the current one).

</details>
