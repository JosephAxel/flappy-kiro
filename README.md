# Flappy Kiro

A retro endless scroller game built with Python and Pygame. Guide a ghost character through pipes in this browser-ready game!

## Features

- Simple one-button controls (mouse click, spacebar, or up arrow)
- Gravity-based physics
- Score tracking with persistent high scores
- Sound effects
- Retro aesthetic
- Smooth 60 FPS gameplay

## Requirements

- Python 3.8+
- Pygame 2.0+
- pytest (for running tests)
- hypothesis (for property-based tests)

## Installation

1. Install dependencies:
```bash
pip install pygame pytest hypothesis
```

## How to Play

1. Run the game:
```bash
py main.py
```

2. Controls:
   - Click mouse, press SPACE, or press UP ARROW to make the ghost jump
   - Press 0 (zero) to toggle AI Bot on/off
   - Avoid hitting the pipes or boundaries
   - Try to get the highest score!

3. AI Bot Mode:
   - Press 0 to enable AI Bot - it will play automatically
   - Press 0 again to disable and take back control
   - Watch the AI navigate through pipes intelligently
   - Yellow "[AI BOT ACTIVE]" indicator shows when bot is enabled

3. Game States:
   - **Start Screen**: Click or press any jump key to begin
   - **Playing**: Navigate through pipes
   - **Game Over**: Click or press any jump key to restart

## AI Bot Features

The game includes an intelligent AI bot that can play automatically:

- **Toggle**: Press 0 to enable/disable AI bot
- **Smart Navigation**: Bot calculates optimal jump timing based on pipe positions
- **Emergency Handling**: Automatically jumps when too close to bottom boundary
- **Visual Indicator**: Yellow "[AI BOT ACTIVE]" text shows when bot is controlling
- **Exclusive Control**: Only one can control at a time (user OR bot)

The AI uses a simple but effective strategy:
1. Identifies the next pipe ahead
2. Calculates the gap center position
3. Jumps when ghost is below the safe zone
4. Maintains middle height when no pipes are present

## Running Tests

Run all tests:
```bash
py -m pytest -v
```

Run specific test file:
```bash
py -m pytest test_ghost.py -v
```

## Project Structure

- `main.py` - Entry point
- `game_engine.py` - Core game loop and coordination
- `game_state_manager.py` - Game state management
- `ghost.py` - Player character
- `pipe.py` - Obstacle class
- `pipe_manager.py` - Pipe generation and management
- `collision_detector.py` - Collision detection
- `score_system.py` - Score tracking and persistence
- `renderer.py` - Rendering system
- `audio_manager.py` - Sound effects
- `input_handler.py` - Input processing
- `ai_bot.py` - AI bot for auto-play
- `test_*.py` - Test files

## Assets

- `assets/ghosty.png` - Ghost sprite
- `assets/jump.wav` - Jump sound effect
- `assets/game_over.wav` - Game over sound effect

## High Score

High scores are saved to `.flappy_kiro_highscore.json` in your home directory and persist across game sessions.

## Development

This game was built following a spec-driven development approach with comprehensive testing:
- 133+ unit tests (including AI bot tests)
- Property-based tests using Hypothesis
- Full test coverage of core game mechanics and AI bot

See `.kiro/specs/flappy-kiro/` for detailed requirements, design, and implementation plan.

## License

See LICENCE.md
