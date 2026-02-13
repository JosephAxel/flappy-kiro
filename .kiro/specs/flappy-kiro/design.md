# Design Document: Flappy Kiro

## Overview

Flappy Kiro is implemented as a desktop application using Python with Pygame for rendering and game logic. The architecture follows a game loop pattern with clear separation between game state management, physics simulation, rendering, and input handling. The design prioritizes simplicity and maintainability while ensuring smooth 60 FPS gameplay.

The game uses a component-based architecture where each major system (physics, rendering, audio, input) operates independently but communicates through a central game state object. This allows for easy testing and modification of individual systems without affecting others.

## Architecture

### High-Level Architecture

```mermaid
graph TD
    A[Python Main Entry] --> B[Game Engine]
    B --> C[Game State Manager]
    B --> D[Game Loop]
    D --> E[Input Handler]
    D --> F[Physics Engine]
    D --> G[Collision Detector]
    D --> H[Pygame Renderer]
    D --> I[Audio Manager]
    C --> J[Score System]
    F --> K[Ghost Character]
    F --> L[Pipe Manager]
```

### Component Responsibilities

1. **Game Engine**: Initializes all systems, manages the main game loop, coordinates updates
2. **Game State Manager**: Tracks current game state (START, PLAYING, GAME_OVER), handles state transitions
3. **Input Handler**: Captures and processes mouse clicks and keyboard events using Pygame event system
4. **Physics Engine**: Updates positions based on velocity and gravity, manages game physics constants
5. **Collision Detector**: Checks for intersections between ghost and pipes/boundaries
6. **Pygame Renderer**: Draws all game elements to the Pygame display surface
7. **Audio Manager**: Loads and plays sound effects using Pygame mixer
8. **Score System**: Tracks current score, manages high score persistence to JSON file
9. **Ghost Character**: Represents player character with position, velocity, and sprite
10. **Pipe Manager**: Generates, updates, and removes pipe obstacles

## Components and Interfaces

### Game Engine

The Game Engine is the central coordinator that initializes all systems and runs the main game loop.

```python
class GameEngine:
    def __init__(self, width: int, height: int):
        """Initialize game engine with display dimensions."""
        pass
    
    def init(self) -> None:
        """Initialize Pygame, load assets, set up event handlers."""
        pass
    
    def start(self) -> None:
        """Start the main game loop."""
        pass
    
    def game_loop(self) -> None:
        """Main loop using Pygame clock for smooth 60 FPS."""
        pass
    
    def update(self, delta_time: float) -> None:
        """Update all game systems based on elapsed time."""
        pass
    
    def render(self) -> None:
        """Delegate rendering to Pygame Renderer."""
        pass
    
    def reset(self) -> None:
        """Reset game state for new game."""
        pass
```

**Key Methods:**
- `init()`: Initializes Pygame, creates display surface, loads assets
- `game_loop()`: Main loop using pygame.time.Clock for smooth 60 FPS
- `update(delta_time)`: Updates all game systems based on elapsed time in seconds
- `render()`: Delegates rendering to Pygame Renderer
- `reset()`: Resets game state for new game

### Game State Manager

Manages the three game states and transitions between them.

```python
from enum import Enum

class GameState(Enum):
    """Game state enumeration."""
    START = "START"
    PLAYING = "PLAYING"
    GAME_OVER = "GAME_OVER"

class GameStateManager:
    def __init__(self):
        """Initialize state manager with START state."""
        pass
    
    def get_state(self) -> GameState:
        """Get current game state."""
        pass
    
    def set_state(self, new_state: GameState) -> None:
        """Set new game state."""
        pass
    
    def is_playing(self) -> bool:
        """Check if game is in PLAYING state."""
        pass
    
    def is_game_over(self) -> bool:
        """Check if game is in GAME_OVER state."""
        pass
    
    def is_start(self) -> bool:
        """Check if game is in START state."""
        pass
```

### Ghost Character

Represents the player-controlled character with physics properties.

```python
import pygame

class Ghost:
    def __init__(self, x: float, y: float, sprite: pygame.Surface):
        """Initialize ghost with position and sprite."""
        pass
    
    def jump(self) -> None:
        """Apply jump velocity to ghost."""
        pass
    
    def update(self, delta_time: float, gravity: float) -> None:
        """Update ghost position and velocity based on physics."""
        pass
    
    def reset(self) -> None:
        """Reset ghost to initial state."""
        pass
    
    def get_bounds(self) -> pygame.Rect:
        """Get bounding rectangle for collision detection."""
        pass
```

**Properties:**
- `x, y`: Current position (floats for smooth movement)
- `velocity_y`: Vertical velocity
- `sprite`: pygame.Surface object for ghosty.png
- `width, height`: Sprite dimensions
- `rotation`: Current rotation angle in degrees for visual feedback

**Physics Constants:**
- Jump velocity: -8 pixels/frame
- Gravity: 0.5 pixels/frame²
- Terminal velocity: 10 pixels/frame

### Pipe Manager

Manages the generation, movement, and removal of pipe obstacles.

```python
from typing import List
import pygame

class Pipe:
    def __init__(self, x: float, gap_y: float, gap_height: float, canvas_height: int):
        """Initialize pipe with position and gap parameters."""
        pass
    
    def update(self, scroll_speed: float) -> None:
        """Move pipe left by scroll speed."""
        pass
    
    def is_off_screen(self) -> bool:
        """Check if pipe has moved off the left edge."""
        pass
    
    def get_bounds(self) -> tuple[pygame.Rect, pygame.Rect]:
        """Get bounding rectangles for top and bottom pipe sections."""
        pass
    
    def is_passed(self, ghost_x: float) -> bool:
        """Check if ghost has passed this pipe."""
        pass

class PipeManager:
    def __init__(self, canvas_width: int, canvas_height: int):
        """Initialize pipe manager with canvas dimensions."""
        pass
    
    def update(self, delta_time: float, scroll_speed: float) -> None:
        """Update all pipes and generate new ones as needed."""
        pass
    
    def generate_pipe(self) -> None:
        """Generate a new pipe at the right edge."""
        pass
    
    def remove_pipe(self, pipe: Pipe) -> None:
        """Remove a pipe from the active list."""
        pass
    
    def get_pipes(self) -> List[Pipe]:
        """Get list of active pipes."""
        pass
    
    def reset(self) -> None:
        """Clear all pipes."""
        pass
    
    def should_generate_pipe(self) -> bool:
        """Check if it's time to generate a new pipe."""
        pass
```

**Pipe Generation Logic:**
- New pipes generated every 2 seconds (120 frames at 60 FPS)
- Gap height: 150 pixels
- Gap position: Random between 20% and 80% of canvas height
- Pipe width: 60 pixels
- Scroll speed: 2 pixels/frame

### Physics Engine

Handles all physics calculations including gravity, velocity, and movement.

```python
class PhysicsEngine:
    def __init__(self, gravity: float):
        """Initialize physics engine with gravity constant."""
        pass
    
    def apply_gravity(self, entity: Ghost, delta_time: float) -> None:
        """Apply gravity to entity's velocity."""
        pass
    
    def update_position(self, entity: Ghost, delta_time: float) -> None:
        """Update entity position based on velocity."""
        pass
    
    def clamp_velocity(self, entity: Ghost, max_velocity: float) -> None:
        """Clamp entity velocity to maximum value."""
        pass
```

**Constants:**
- Gravity: 0.5 pixels/frame²
- Terminal velocity: 10 pixels/frame
- Jump impulse: -8 pixels/frame

### Collision Detector

Performs bounding box collision detection between ghost and obstacles.

```python
from typing import List
import pygame

class CollisionDetector:
    def check_pipe_collision(self, ghost: Ghost, pipes: List[Pipe]) -> bool:
        """Check if ghost collides with any pipe."""
        pass
    
    def check_boundary_collision(self, ghost: Ghost, canvas_height: int) -> bool:
        """Check if ghost collides with top or bottom boundary."""
        pass
    
    def rectangles_intersect(self, rect1: pygame.Rect, rect2: pygame.Rect) -> bool:
        """Check if two rectangles intersect."""
        pass
```

**Collision Detection:**
- Uses axis-aligned bounding box (AABB) collision via pygame.Rect.colliderect()
- Checks ghost against all active pipes
- Checks ghost against top (y < 0) and bottom (y > canvas_height) boundaries

### Pygame Renderer

Handles all drawing operations to the Pygame display surface.

```python
from typing import List
import pygame

class PygameRenderer:
    def __init__(self, screen: pygame.Surface):
        """Initialize renderer with Pygame display surface."""
        pass
    
    def clear(self) -> None:
        """Clear the screen with background color."""
        pass
    
    def draw_background(self) -> None:
        """Draw the background."""
        pass
    
    def draw_ghost(self, ghost: Ghost) -> None:
        """Draw the ghost character with rotation."""
        pass
    
    def draw_pipes(self, pipes: List[Pipe]) -> None:
        """Draw all active pipes."""
        pass
    
    def draw_score(self, score: int, high_score: int) -> None:
        """Draw current score and high score."""
        pass
    
    def draw_start_screen(self) -> None:
        """Draw the start screen with instructions."""
        pass
    
    def draw_game_over_screen(self, score: int, high_score: int) -> None:
        """Draw the game over screen with scores."""
        pass
```

**Rendering Details:**
- Background: Light blue (RGB: 135, 206, 235)
- Pipes: Green (RGB: 76, 175, 80) rectangles
- Score: White text at bottom center
- Ghost: Rendered with slight rotation based on velocity using pygame.transform.rotate()
- All text uses monospace font (pygame.font.SysFont) for retro aesthetic

### Audio Manager

Manages loading and playback of sound effects using Pygame mixer.

```python
import pygame

class AudioManager:
    def __init__(self):
        """Initialize audio manager and Pygame mixer."""
        pass
    
    def load_sound(self, name: str, path: str) -> None:
        """Load a sound effect from file."""
        pass
    
    def play_sound(self, name: str) -> None:
        """Play a loaded sound effect."""
        pass
    
    def init(self) -> None:
        """Initialize Pygame mixer."""
        pass
```

**Sound Effects:**
- Jump: assets/jump.wav (played on every jump)
- Game Over: assets/game_over.wav (played on collision)

**Implementation Details:**
- Uses pygame.mixer for audio playback
- Handles audio loading failures gracefully
- Sounds stored in dictionary mapping name to pygame.mixer.Sound object

### Input Handler

Processes user input from mouse and keyboard using Pygame events.

```python
from typing import Callable
import pygame

class InputHandler:
    def __init__(self, on_jump: Callable[[], None]):
        """Initialize input handler with jump callback."""
        pass
    
    def handle_events(self, events: List[pygame.event.Event]) -> bool:
        """Process Pygame events. Returns False if quit event received."""
        pass
    
    def handle_click(self, event: pygame.event.Event) -> None:
        """Handle mouse click event."""
        pass
    
    def handle_key_down(self, event: pygame.event.Event) -> None:
        """Handle key down event."""
        pass
```

**Input Mapping:**
- Mouse click (anywhere in window) → Jump
- Spacebar (pygame.K_SPACE) → Jump
- Up arrow (pygame.K_UP) → Jump
- Prevents key repeat for sustained presses using key state tracking

### Score System

Tracks current score and persists high score to JSON file.

```python
import json
from pathlib import Path

class ScoreSystem:
    def __init__(self, save_file: str = "high_score.json"):
        """Initialize score system with save file path."""
        pass
    
    def increment_score(self) -> None:
        """Increment current score by 1."""
        pass
    
    def get_score(self) -> int:
        """Get current score."""
        pass
    
    def get_high_score(self) -> int:
        """Get high score."""
        pass
    
    def reset(self) -> None:
        """Reset current score to 0."""
        pass
    
    def save_high_score(self) -> None:
        """Save high score to JSON file."""
        pass
    
    def load_high_score(self) -> None:
        """Load high score from JSON file."""
        pass
```

**Scoring Logic:**
- Score increments by 1 when ghost passes through pipe gap
- Each pipe tracks whether it has been scored
- High score persisted to JSON file with format: `{"high_score": <value>}`
- Default save file location: `high_score.json` in current directory

## Data Models

### Game State

```python
from dataclasses import dataclass
from typing import List

@dataclass
class GameStateData:
    """Game state data structure."""
    state: GameState           # Current game state
    ghost: Ghost               # Player character
    pipes: List[Pipe]          # Active pipe obstacles
    score: int                 # Current score
    high_score: int            # Best score
    frame_count: int           # Frames since game start
    last_timestamp: float      # Last frame timestamp for delta calculation
```

### Ghost

```python
from dataclasses import dataclass
import pygame

@dataclass
class GhostData:
    """Ghost character data structure."""
    x: float                   # X position (fixed at 100px from left)
    y: float                   # Y position (center of canvas initially)
    velocity_y: float          # Vertical velocity
    width: int                 # Sprite width
    height: int                # Sprite height
    sprite: pygame.Surface     # Loaded sprite surface
    rotation: float            # Rotation angle in degrees
```

### Pipe

```python
from dataclasses import dataclass

@dataclass
class PipeData:
    """Pipe obstacle data structure."""
    x: float                   # X position (starts at canvas width)
    gap_y: float               # Y position of gap center
    gap_height: int            # Height of navigable gap (150px)
    width: int                 # Pipe width (60px)
    canvas_height: int         # Reference to canvas height
    scored: bool               # Whether this pipe has been scored
```

### Bounds (for collision detection)

```python
# Pygame provides pygame.Rect for bounding boxes
# pygame.Rect(x, y, width, height)
```


## Correctness Properties

A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.

### Property 1: Ghost Physics Behavior

*For any* ghost character state and time delta, updating the ghost without input should increase its Y velocity by gravity × deltaTime and increase its Y position by velocity × deltaTime, while jumping should set velocity to the jump constant.

**Validates: Requirements 1.1, 1.2**

### Property 2: Pipe Lifecycle Management

*For any* game state with active pipes, updating the pipe manager should move all pipes left by scrollSpeed × deltaTime, generate new pipes at regular intervals, and remove pipes when their X position is less than -pipeWidth.

**Validates: Requirements 2.1, 2.3, 2.4**

### Property 3: Pipe Gap Consistency

*For any* generated pipe, the gap between the top and bottom sections should always equal the configured gap height (150 pixels).

**Validates: Requirements 2.2, 2.6**

### Property 4: Pipe Collision Detection

*For any* ghost position and pipe position, a collision should be detected if and only if the ghost's bounding box intersects with either the top or bottom section of the pipe.

**Validates: Requirements 3.1**

### Property 5: Boundary Collision Detection

*For any* ghost Y position and canvas height, a collision should be detected if and only if the ghost's Y position is less than 0 or greater than canvasHeight.

**Validates: Requirements 3.2, 3.3**

### Property 6: Score Increment on Pipe Pass

*For any* game state where the ghost's X position exceeds a pipe's X position + width, and the pipe has not been scored yet, the score should increment by 1 and the pipe should be marked as scored.

**Validates: Requirements 4.1**

### Property 7: High Score Update

*For any* current score and existing high score, when the game ends, the high score should be updated to the maximum of the current score and the existing high score.

**Validates: Requirements 4.4**

### Property 8: Game Reset Restores Initial State

*For any* game state after gameplay, calling reset should restore the ghost to its initial position (center of canvas), clear all pipes, reset score to 0, and maintain the high score.

**Validates: Requirements 5.6**

### Property 9: Input Debouncing

*For any* sequence of keydown events for the same key without intervening keyup events, only the first keydown should trigger a jump action.

**Validates: Requirements 7.4**

## Error Handling

### Asset Loading Failures

**Ghost Sprite Loading:**
- If ghosty.png fails to load, render a colored rectangle as fallback using pygame.Surface
- Log error to console for debugging
- Game remains playable with fallback graphics

**Audio Loading Failures:**
- If sound files fail to load, continue game without audio
- Log error to console
- Do not block game initialization or execution
- Gracefully handle pygame.mixer initialization failures

### Pygame Compatibility Issues

**Pygame Initialization:**
- Check for successful pygame.init() on startup
- Display error message if Pygame fails to initialize
- Provide instructions for installing Pygame

**File System Access:**
- Wrap JSON file operations in try-catch blocks
- If file system is unavailable or read-only, keep high score in memory only
- Game continues normally without persistence
- Create save file directory if it doesn't exist

### Runtime Errors

**Frame Rate Issues:**
- Use delta_time for physics calculations to handle variable frame rates
- Clamp delta_time to maximum value to prevent physics explosions on lag spikes
- Use pygame.time.Clock.tick(60) to maintain consistent 60 FPS
- Continue game loop even if individual frames take longer than expected

**Invalid Game States:**
- Validate state transitions before applying them
- Log warnings for unexpected state transitions
- Recover to last known good state if corruption detected

## Testing Strategy

### Dual Testing Approach

The testing strategy employs both unit tests and property-based tests to ensure comprehensive coverage:

- **Unit tests**: Verify specific examples, edge cases, error conditions, and integration points
- **Property tests**: Verify universal properties across randomized inputs to catch edge cases that might be missed by example-based tests

Together, these approaches provide comprehensive coverage where unit tests catch concrete bugs and property tests verify general correctness across the input space.

### Property-Based Testing

**Library:** Hypothesis (Python property-based testing library)

**Configuration:**
- Minimum 100 iterations per property test (configured with `@settings(max_examples=100)`)
- Each test tagged with format: **Feature: flappy-kiro, Property {number}: {property_text}**
- Each correctness property implemented by a single property-based test

**Property Test Coverage:**
1. Ghost physics (velocity, position, gravity, jumping)
2. Pipe lifecycle (generation, movement, removal)
3. Pipe gap consistency
4. Collision detection (pipes and boundaries)
5. Score tracking and high score updates
6. Game reset behavior
7. Input debouncing

### Unit Testing

**Library:** pytest (Python testing framework)

**Unit Test Coverage:**
- State transitions (START → PLAYING → GAME_OVER)
- Audio playback triggers (jump sound, game over sound)
- JSON file persistence (save/load high score)
- Input event handling (mouse click, keyboard keys)
- Asset loading error handling
- Collision detection edge cases (exact boundary conditions)
- Rendering function calls (verify correct methods invoked)

**Test Organization:**
- One test file per component/class (e.g., `test_ghost.py`, `test_pipe_manager.py`)
- Use pytest fixtures for common setup
- Mock external dependencies (Pygame surfaces, audio, file I/O)
- Use `pytest.mark.parametrize` for testing multiple input combinations

### Integration Testing

**Manual Testing Checklist:**
- Game loads and displays start screen
- Click/keyboard input starts game
- Ghost responds to jump input
- Pipes scroll smoothly across screen
- Collision detection works accurately
- Score increments when passing pipes
- High score persists across game restarts
- Game over screen displays correctly
- Restart from game over works
- Audio plays at appropriate times
- Game runs on Windows, macOS, and Linux
- Game handles window close events appropriately

### Test Data Generation

**For Property-Based Tests:**
- Ghost positions: Random Y coordinates within canvas bounds (using `hypothesis.strategies.floats()`)
- Pipe positions: Random X coordinates and gap Y positions (using `hypothesis.strategies.floats()`)
- Velocities: Random values within realistic ranges (using `hypothesis.strategies.floats()`)
- Time deltas: Random frame times between 8ms and 33ms (30-120 FPS) (using `hypothesis.strategies.floats()`)
- Scores: Random integers from 0 to 1000 (using `hypothesis.strategies.integers()`)

**Edge Cases to Cover:**
- Ghost at exact boundary positions (y = 0, y = canvas_height)
- Pipes at exact scoring threshold (x + width = ghost_x)
- Zero velocity and maximum velocity
- First frame after game start
- Empty pipe array
- Maximum score values
