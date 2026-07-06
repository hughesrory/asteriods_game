# Asteroids Game

A Python recreation of the classic arcade game **Asteroids**, built with [Pygame](https://www.pygame.org/). Pilot a ship around the screen, blast asteroids into smaller pieces, and rack up points while avoiding collisions.

## Features

- Classic Asteroids gameplay: rotate, thrust, and shoot
- Asteroids split into smaller pieces when hit, with randomized trajectories
- Continuous asteroid spawning via an asteroid field spawner
- Circle-based collision detection shared across all game objects
- Built-in debug logging: periodic game-state snapshots and event logs written to `.jsonl` files for later inspection

## Requirements

- Python 3.13+
- [pygame](https://www.pygame.org/) 2.6.1

Dependencies are managed with [uv](https://docs.astral.sh/uv/) (see `pyproject.toml` and `uv.lock`), though a standard `pip install` will also work.

## Installation

### Using uv (recommended)

```bash
git clone https://github.com/hughesrory/asteriods_game.git
cd asteriods_game
uv sync
```

### Using pip

```bash
git clone https://github.com/hughesrory/asteriods_game.git
cd asteriods_game
pip install pygame==2.6.1
```

## Running the Game

```bash
uv run main.py
```

or, if using pip/venv:

```bash
python main.py
```

## Controls

| Key     | Action        |
|---------|---------------|
| `W`     | Move forward  |
| `S`     | Move backward |
| `A`     | Rotate left   |
| `D`     | Rotate right  |
| `Space` | Shoot         |

## How to Play

- Destroy asteroids by shooting them. Large asteroids split into smaller ones when hit, so clearing the field takes multiple shots.
- Avoid colliding with an asteroid — a direct hit ends the game.
- Your score increases by one for every asteroid you shoot. The game prints your final score to the console when it ends.

## Project Structure

```
.
├── main.py            # Game loop, entity setup, and collision handling
├── player.py           # Player ship: movement, rotation, and shooting
├── asteroid.py         # Asteroid behavior and splitting logic
├── asteroidfield.py     # Spawns asteroids at random intervals/positions
├── shot.py             # Projectile behavior
├── circleshape.py      # Base class providing circular collision detection
├── constants.py        # Tunable game constants (speeds, sizes, cooldowns, etc.)
├── logger.py           # Debug logging: writes game_state.jsonl and game_events.jsonl
├── pyproject.toml       # Project metadata and dependencies
└── uv.lock             # Locked dependency versions for uv
```

## Debug Logging

While the game runs, `logger.py` automatically writes two log files to the project directory:

- **`game_state.jsonl`** — a snapshot of all active sprites (position, velocity, radius, rotation) taken roughly once per second, for a limited window at the start of the run.
- **`game_events.jsonl`** — discrete gameplay events (e.g. `asteroid_shot`, `asteroid_split`, `player_hit`) as they happen.

These are useful for debugging gameplay behavior or reviewing a run after the fact.

## Configuration

Gameplay values can be tuned in `constants.py`, including:

- Screen dimensions
- Player speed, turn speed, and radius
- Asteroid spawn rate, size tiers, and radius
- Shot speed, radius, and shooting cooldown

## License

No license has been specified for this project.