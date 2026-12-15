# Controls

Every action in the game, its default key and controller button, and what it does. All actions can be rebound in **Settings → Controls**. Each action has one keyboard/mouse key and one controller button.

## Actions

Controller buttons are given as Xbox / PlayStation names. LB, RB, LT and RT are L1, R1, L2 and R2 on PlayStation.

| Action | Key | Controller | What it does |
|---|---|---|---|
| Move Forward / Backward | W / S | Left stick | Walk. See [Movement](Movement.md) |
| Move Right / Left | D / A | Left stick | Walk sideways |
| Look Up / Look Right | Mouse | Right stick | Turn the camera |
| Jump | Space | A / Cross | On the ground: **flip** (jump). In the air: **dash**. There is no separate dash key |
| Slide | Left Shift | LB | Start a slide while moving. Letting go does not stop it; stop moving or jump to end it |
| Aim | Right mouse button | LT | Zoom in (see [Shooting](Shooting.md#aiming)). In the air it also slows you down for a moment ([Movement](Movement.md#aiming-in-the-air-slow-motion)). With [dual-wield weapons](Shooting.md#dual-wield) it fires a gun instead |
| Fire | Left mouse button | RT | Shoot your [weapon](Weapons.md). See [Shooting](Shooting.md) |
| Reload | R | B / Circle | Reload your weapon |
| Ability | G | RB | Use your [ability](Abilities.md) |
| Melee | F | X / Square | Use your [melee weapon](Melee_Weapons.md). See [Melee](Melee.md) |
| Interact | E | Y / Triangle | Open [chests](Chests.md), pick up [loot](Loot.md), enter [portals](Portals.md), use the [shop](Shop.md), [totems](Totems.md) and more. While spectating: watch the next player |
| Salvage | X | D-pad up | **Hold for 0.25 s** while looking at a pickup to [salvage](Salvaging.md) it. Letting go earlier cancels |
| Auto Loot | L | D-pad left | [Auto Loot](Auto_Loot.md) the chests around you |
| Inventory | Tab | View / Share (left menu button) | Open your [inventory](Inventory.md) |
| Ping | Middle mouse button | Press the right stick | Mark a spot for your team; also shares your loot near the marker. See [Multiplayer](Multiplayer.md#pinging) |
| Menu | Esc | Menu / Options (right menu button) | Open the pause menu: Resume, Quick Restart, Settings, Feedback, Quit To Lobby, Quit To Desktop |
| Chat | Enter | none | Type a chat message (online) |
| Menu Action | E | Y / Triangle | The action button shown in menus |
| Menu Back | none | B / Circle | Go back in menus |
| Previous / Next Submenu | A / D | LB / RB | Switch tabs in menus |
| Any Key | any | any | "Press any key" prompts |

Notes:

- Actions only work while you control your crab (not during menus, cutscenes or portal travel).
- Pressing Slide in the air does nothing, but holding Slide (or having Auto Slide on) starts a slide when you land.
- With two guns, the controller triggers are swapped compared to the mouse buttons: RT fires the gun that the right mouse button fires. See [Dual wield](Shooting.md#dual-wield).

## Settings worth knowing

**Tip: by default the game pauses when you alt-tab.** Turn **Pause When Losing Focus** off if you want it to keep running while another window is in front.

| Setting | Default | What it does |
|---|---|---|
| Pause When Losing Focus | **On** | Pauses the game when its window is no longer the active one |
| Look Sensitivity | 25 | Camera turn speed |
| Aiming Sensitivity Multiplier | 0.75 | Turn speed while aiming, as a multiple of Look Sensitivity |
| Vertical / Horizontal Look Inversion | Off | Invert the camera |
| Aim Assist Strength | 0.33 | How strongly your aim is pulled toward enemies (controller) |
| Auto Slide | **On** | Start a slide automatically when you land while moving |
| Field Of View | 90 | How wide you see |
| FPS Limit | 144 | Highest frame rate |
| VSync | Off | Matches the frame rate to your screen |
| Display Mode | Windowed Fullscreen | |
| Motion Blur | Low | |
| Camera Shake | On | |
| Weapon Effects | Full | How much effect your own shots show |
| Hitmarkers / Damage Numbers | On / On | See [Damage](Damage.md#damage-numbers-and-hitmarkers) |
| Show FPS | Off | |
| Text Chat | Visible | |
| Master / Gameplay / Music Volume | 50% / 75% / 50% | |

## See also

- [Movement](Movement.md)
- [Crab](Crab.md)
- [Multiplayer](Multiplayer.md)
- [Inventory](Inventory.md)

<details><summary>Sources</summary>

- Default keys and buttons: the input settings of the running game, read with no saved settings present.
- Action bindings: `ACrabPC::SetupInputComponent` `0x140cee9c0`; rebind list order `0x140cc0d20`.
- Jump = flip / dash: `0x140cfea80`. Salvage hold 0.25 s: `0x140cfeee0` (release cancels `0x140cf4b20`). Aim with two weapons: `0x140cfe320` / `0x140cf4b90`; the controller swap flag (PlayerController+0x616) is set in `0x140ceb950` from "is the last pressed key a gamepad key". Interact while spectating: `0x140cecb50`.
- Settings defaults: `UCrabSettingsSG` in data/native_defaults.json (VSync and Camera Shake: read from the running game); copied to the controller in `0x140cf0110`.

</details>
