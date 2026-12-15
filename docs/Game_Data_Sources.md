# Game Data Sources

How the information in this wiki was collected, and which version of the game it describes.

## Game version

- **Crab Champions**, Steam version, with game files dated **14 November 2026**.
- Engine: Unreal Engine 4.27.
- The data was read on 14 December 2026.

If the game updates, some numbers may change. The tools in this repository can read the new values again (see below).

## Where the facts come from

| Source | What it gives | How it was read |
|---|---|---|
| Game data assets | Every number stored in data: item values, weapon stats, enemy health, spawn costs, chest and totem settings | A small script inside the running game read every asset's values ([UE4SS](https://github.com/UE4SS-RE/RE-UE4SS) Lua) |
| Class layouts | The names and memory positions of every game variable | Written out by UE4SS |
| Game code | The rules: formulas, chances, timers, caps, hidden numbers | The game's program code, disassembled and read |
| Item text | In-game names and descriptions | From the data assets |
| Real test runs | Proof that the formulas are right: prices, salvage, enemy health and speed, status damage, chests, portals and the run timeline | The game played itself without a window, up to island 30, and logged everything |
| Live settings | Default keys, gravity, movement values, attack animation timings, where enemies stand to attack | Read from the running game |

When an item page says **"read in the game code"**, the rule on that page was checked in the code. **"From game data and text only"** means only the stored values and the in-game text were used.

## Checked against the real game

Three automatic solo runs were logged and compared with this wiki: one with no difficulty modifiers to island 30, one with eight modifiers to island 8, and one to island 28 that picked Horde islands whenever it could.

- **Enemy health:** all 729 logged enemies matched.
- **Salvage values and shop prices:** all 191 salvage values and all 35 prices matched.
- **Status effects:** fire, ice, poison and arcane damage matched to the decimal.
- **Run timeline, chests and portals:** matched on every island.
- **Horde:** the 35 s timer, the reward chest and the health growth per wave matched on all five Horde islands.

Not covered by those runs: multiplayer, Gauntlet, Demolition, Arcade, Holdout, and later loops. Those rules come from the code. Pages say "not tested in game" where a surprising rule still needs a real check.

## The level formula

Most items have a base value, and their level is how many times you have picked them up. The game turns these into the real value with one function (at address `0x140d11770` in the game program):

- linear: `value = base × level` (some items are capped at 100%)
- diminishing: `value = 1 − (1 − base/100)^level`

The per-level tables on item pages use this formula.

## Rebuilding the data

The repository has everything needed to read a newer game version:

1. `tools/run_dump.sh` starts the game without a window, runs the dump script, saves the raw values to `raw/dump/`, then closes the game and removes the script. It needs UE4SS installed.
2. `tools/extract.py` turns the raw dump into the clean files in `data/`.
3. `tools/build.py` rebuilds the item, enemy and list pages from `data/` and the notes in `research/`.

The hand-written system pages (like [Damage](Damage.md)) have to be checked by hand after an update.

## See also

- [Home](README.md)
- [Glossary](Glossary.md)
