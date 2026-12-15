# Multiplayer

Crab Champions can be played online in co-op. One player hosts and the others join. This page covers lobby size, how the game scales with more players, pinging, loot sharing, death, revival and spectating.

## Players and lobbies

| Lobby type | Max players |
|---|---|
| Friends lobby (invite) | **6** |
| Quickplay (public matchmaking) | **4** |

- The host's game is the server. Quickplay only finds games of the same game version and the chosen [difficulty](Difficulty.md).
- Each player gets a colour: red, orange, yellow, green, blue or purple. Your name tag, ping marker and markers use it.
- There is no split screen. Co-op is online only.
- When a player leaves, the others see "*name* has left the game" in chat.

## Scaling with more players

The game uses a **player multiplier**:

```
player multiplier = 1 + 0.4 × (number of players − 1)
```

| Players | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Player multiplier | 1.0 | 1.4 | 1.8 | 2.2 | 2.6 | 3.0 |
| Crystals each player gets from a crystal pickup | 100% | 70% | 60% | 55% | 52% | 50% |

- **Enemies**: the number of enemies an island spawns (its enemy budget) is multiplied by the player multiplier. See [Enemy Spawning](Enemy_Spawning.md) and [Enemy Scaling](Enemy_Scaling.md).
- **Enemy nests** get health × 1.5 × number of players (on top of island scaling). See [Destructibles](Destructibles.md).
- **[Crystals](Crystals.md)**: when anyone touches a crystal pickup, **every player** receives a share: the amount ÷ players (rounded down), then × the player multiplier, at least 1. So the team gets more crystals in total, but each player gets less.

## Loot: personal and shared

- Loot from [chests](Chests.md) can belong to one player. Others cannot take it.
- **Pinging** your own loot shares it: when you ping, every pickup you own within **10 m** of the ping becomes free for anyone to take.
- With the [Hoarder Backpack](Hoarder_Backpack.md) relic you cannot share loot by pinging.
- See [Loot](Loot.md) and [Inventory](Inventory.md).

## Pinging

- Press **Ping** to mark the spot you are looking at (up to 500 m away).
- Everyone sees the marker in your colour and hears a sound.
- Pinging again within **50 m** of your current marker removes it. Each player has one marker.
- Markers are cleared when the next island starts.

## Portals

At the end of an island each player walks into a [portal](Portals.md) to vote.

- If **everyone** has entered, the team travels at once.
- If **more than 60%** of players have entered (or 1 of 2 players), a countdown starts and the team travels when it ends.

## When a player is eliminated

See [Crab](Crab.md#death-and-game-over) for the safety rules that can save you first.

1. Your crab ragdolls. You see who or what eliminated you.
2. If any teammate is still alive, a **revival circle** appears where you died. If you died out of bounds, it appears at a safe spot instead.
3. You **spectate** a living teammate. Press **Interact** to switch to the next player.
4. If **all** players are eliminated, the run ends ([Runs](Runs.md)).

## Revival

Teammates revive you by standing in your revival circle.

| Rule | Value |
|---|---|
| Circle radius | **35 m** (3500 units) |
| Time needed | **12.5 s** with at least one living player inside |
| More players inside | no faster |
| Circle empty | progress slowly goes back: losing all of it takes 100 s |
| Revived player | comes back with **25%** of max [health](Health.md) and **3 s** of invulnerability |
| Still dead when the next island starts | you respawn there automatically with **25%** of max health |

How it works: the circle has a countdown of 1000. Every 0.1 s it goes down by 8 while any living player is inside, or up by 1 when nobody is inside (up to 1000 again). At 0 you are revived, the chat shows "*name* has been revived!" and the circle disappears after 2 s. The revival bar shows the percent done.

## See also

- [Crab](Crab.md)
- [Controls](Controls.md)
- [Lobby](Lobby.md)
- [Portals](Portals.md)
- [Enemy Scaling](Enemy_Scaling.md)
- [Loot](Loot.md)

<details><summary>Sources</summary>

- Lobby size: session create `0x140caa3d0` (4 public slots, 6 when the quickplay difficulty string is "None").
- Player multiplier: `ACrabGS` `0x140cd1390` (1 + 0.4 x (players - 1)); enemy budget `0x140cd9360`; crystal split `0x140d1efe0` (max(1, round(amount / players x multiplier))); nest health `0x140ca0240`.
- Ping: input `0x140cfa070` (trace 50000 units), `ServerPing` `0x140cfd140`, apply `0x140cf8fc0` (5000-unit repeat check, shares own pickups within 1000 units via `0x140d20070`, not with Hoarder Backpack); cleared by `0x140cd2020`.
- Portal vote: `0x140ccab10`.
- Elimination: `0x140cc4c50` (revival area, spectate, game over check `0x140cc53e0`); spectate next `0x140cecb50`.
- Revival area: harvest-area tick `0x140cd4830` (every 0.1 s: -8 with a living player inside, +1 when empty, start 1000); respawn at island start `0x140ccd300`; revive `0x140ccd920` (25% max health, 3 s invulnerability `0x140cff230`).

</details>
