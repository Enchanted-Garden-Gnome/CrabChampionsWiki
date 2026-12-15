# Lobby

The lobby is where every session starts and where you return after a [run](Runs.md). Here you choose your loadout and difficulty, look at your stats, change your skin, spend keys and start the next run.

## What you can do

| Thing in the lobby | Interact text | What it does |
|---|---|---|
| Weapon, ability and melee pickups | "PICK UP" | Choose your starting [weapon](Weapons.md), [ability](Abilities.md) and [melee weapon](Melee_Weapons.md). Free (cost 0), can be picked any number of times. [Locked](Unlocks.md) ones can't be picked up. |
| [Randomizer](Randomizer.md) | "RANDOMIZE STARTING LOADOUT" | Picks a random starting loadout. |
| Difficulty totem | "CHANGE DIFFICULTY" | Opens the difficulty menu: [rank/difficulty](Difficulty.md) and [difficulty modifiers](Difficulty_Modifiers.md). |
| Key totem | "DISPENSE KEYS TO UNLOCK NEW LOOT PERMANENTLY" | Costs 3 [keys](Keys.md) to unlock new loot ([Unlocks](Unlocks.md)). Each player can use it once per run. |
| Cosmetics totem | "EQUIP COSMETICS" | Opens the [cosmetics](Cosmetics.md) menu (crab skins). |
| Multiplayer totem | "JOIN OR HOST A MULTIPLAYER GAME" | Opens the [multiplayer](Multiplayer.md) menu. |
| Stats pedestal | - | Shows each player's lobby stats (below). |
| New Run [portal](Portals.md) | "ENTER PORTAL" | Starts a new run at island 1. Its text says this clears your saved run. |
| Continue Run portal | "ENTER PORTAL" | Only if you have a saved run: resumes it (see [Runs](Runs.md#autosave-and-continue-run)). |
| Arcade and Holdout portals | "ENTER PORTAL" | The [Arcade](Arcade.md) and [Holdout](Holdout.md) minigames (single player only). They are always in the lobby. |

The lobby totems (Cosmetics, Difficulty, Key, Multiplayer) never explode (0% explode chance), unlike island [totems](Totems.md).

## Stats pedestal

The pedestal shows for each player: name, selected difficulty, **attempts**, **wins**, **win streak**, **highest island reached** (all for that difficulty), number of completed challenges, and how many weapons, abilities, melee weapons, weapon mods, ability mods, melee mods, perks and relics are unlocked. See [Stats](Stats.md).

## Crowns

When the lobby loads, crowns drop one per second, one for each **win** in the shown stats. They are physics props you can push around.

## Ranked weapons and medals

Your save keeps a medal for every weapon, ability and melee weapon: the highest [rank](Ranks.md#weapon-medals) you have won with. Where in the lobby the medal is shown is not confirmed.

## Notes

- Returning to the lobby wipes your inventory, [crystals](Crystals.md) and run stats, and clears the lists of recently used island maps.

## See also
- [Runs](Runs.md)
- [Difficulty](Difficulty.md)
- [Unlocks](Unlocks.md)
- [Cosmetics](Cosmetics.md)
- [Stats](Stats.md)
- [Multiplayer](Multiplayer.md)
- [Portals](Portals.md)

<details><summary>Sources</summary>

- Portals and totems in the lobby: read from the running game (Arcade and Holdout portals are part of the lobby map).
- Portals: `0x140ce01e0` (New Run always; Continue Run only if the saved island number is above 0: `0x140ce0383`).
- Return to the lobby: `0x140ccd780` (resets every player state); recent-map lists cleared in `0x140cdafac`.
- Stats pedestal `BP_StatsPedestal`, data `FCrabLobbyStats`. Crowns `BP_PhysicsActor_Crown`: `0x140ccdb80`, count `GM+0x320` = wins in the lobby stats.
- Key totem cost 3: `0x140c951a0`. Lobby pickups: `BP_Pickup_Lobby`. Map: `Island/Lobby`.
</details>
