# ACM Interactive Display

An interactive game featuring Quibbles, the MSUM ACM mascot, navigating campus obstacles to reach the bus stop. Designed for the Computer Science department hallway display with touch pad controls.

## About

This game is part of an interactive educational display at Minnesota State University Moorhead. Players guide Quibbles across a campus-themed environment while avoiding moving obstacles including bikes, cars, lawn mowers, and pedestrians.

## Setup

### Requirements
- Python 3.8 or higher
- Pygame library
- Display monitor (fullscreen auto-detection supported)

### Installation

```bash
pip install pygame
python main.py
```

## Controls

**Development Mode:**
- Arrow Keys or WASD: Move Quibbles
- M (hold 2 seconds): Mode switch
- F11: Toggle fullscreen # Development only
- ESC: Quit

**Production Mode:**
- Six copper touch pads for directional input (4 directions + mode switch)

## Gameplay

**Objective:** Navigate Quibbles from the starting zone to the bus stop at the top of the screen.

**Lanes:**
- Safe Zone: Starting area (bottom)
- Bike Lane: Horizontal-moving bikes
- Grass Lane: Lawn mower obstacle
- Street Lanes: Cars moving in alternating directions
- Bus Stop: Goal area (top)

**Difficulty Settings:**
Adjust difficulty in `config.py` by changing the `DIFFICULTY` variable:
- `DIFFICULTY_EASY`: Slower speed, fewer obstacles
- `DIFFICULTY_MEDIUM`: Balanced gameplay
- `DIFFICULTY_HARD`: Faster speed, more obstacles

## Project Structure

```
ACM_Game/
├── main.py                 Main entry point
├── config.py               Game configuration
├── game/
│   ├── game_manager.py     Game state management
│   ├── player.py           Player character logic
│   ├── obstacle.py         Obstacle sprite rendering
│   ├── lane.py             Lane and obstacle management
│   ├── pedestrian.py       Vertical-moving pedestrians
│   └── background.py       Campus-themed background
├── utils/
│   └── input_handler.py    Keyboard and touch input
└── assets/
    └── images/             Sprite assets
```

## Configuration

Edit `config.py` to customize:
- Display settings (fullscreen, resolution)
- Difficulty presets
- Collision tolerance
- Movement speed
- Grid dimensions

## MSUM Branding

Official colors used throughout:
- Maroon: #7A0019
- White: #FFFFFF
- Gray: #5A5A5A
- Black: #000000


## Contributors

MSUM ACM Club

## License

Copyright MSUM ACM Club. All rights reserved.

