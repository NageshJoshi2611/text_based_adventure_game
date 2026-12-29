# Project 09: Text-Based Adventure Game

**InternCircle | Python Programming**

## Game title: Moonstone Manor

Explore a mysterious manor, collect objects, solve puzzles, and discover one of three endings.

## Requirements

- Python 3.10 or newer
- Standard library only (no third-party packages)

## Features

- 10 rooms with descriptions and exits.
- Inventory for collecting objects.
- Commands: `go`, `take`, `use`, `look`, `inventory`, `help`, and `quit`.
- Locked vault that requires a brass key.
- Lantern, map, silver coin, and iron gear items.
- Three endings: treasure ending, secret guardian ending, and adventure abandoned ending.
- Helpful messages for invalid commands and unavailable exits.

## Files

```text
text_based_adventure_game/
├── main.py
├── README.md
├── room_map.txt
└── test_adventure_game.py
```

## How to run

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python main.py
```

You can also use `py main.py` on Windows if the `python` command is not recognised.

## Commands

| Command | Example | Purpose |
|---|---|---|
| go | `go north` | Move through an exit |
| take | `take brass key` | Collect an item |
| use | `use brass key` | Use an item |
| look | `look` | Show the current room |
| inventory | `inventory` | Show collected items |
| help | `help` | Show instructions |
| quit | `quit` | End the game |

## Puzzle walkthrough: treasure ending

1. Start in the Entrance Hall.
2. Type `go north` to enter the Old Library.
3. Type `take brass key`.
4. Return with `go south`, then enter the Kitchen with `go east`.
5. Type `take lantern`.
6. Type `go down` to enter the Dark Cellar.
7. Type `use lantern`, then `use brass key`.
8. Type `go north` to reach the Vault Entrance.
9. Type `go north` again to enter the Moonstone Chamber and win.

## Secret ending

Collect the silver coin in the Garden and the iron gear in the Workshop. Take the tunnel route to the Observatory. Use the iron gear and silver coin there to reveal the secret route and trigger the secret guardian ending.

## How the program works

- `ROOMS` is a nested dictionary. Each room stores its name, description, exits, and items.
- `state` is a dictionary containing the current room, inventory, puzzle flags, and ending.
- Functions keep tasks separate: moving, taking items, using items, displaying information, and parsing commands.
- `process_command()` splits the player's input into a command verb and its remaining words.
- The main loop continues until the game reaches an ending or the player quits.

## Testing

Run the tests with:

```bash
python -m unittest -v
```

The tests check room count, item collection, locked-door behaviour, command parsing, and ending conditions.

## Submission checklist

- [ ] Run the game and explore the rooms.
- [ ] Test each exit and puzzle.
- [ ] Test all three endings.
- [ ] Run the automated tests.
- [ ] Include the room map and a short playthrough transcript.
- [ ] Upload the project folder to GitHub or Google Drive and share a viewable link as requested by the InternCircle dashboard.
