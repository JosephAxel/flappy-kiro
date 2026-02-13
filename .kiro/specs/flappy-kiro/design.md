# Design Document: Flappy Kiro

## Overview

Flappy Kiro is implemented as a single-page browser application using HTML5 Canvas for rendering and vanilla JavaScript for game logic. The architecture follows a game loop pattern with clear separation between game state management, physics simulation, rendering, and input handling. The design prioritizes simplicity and maintainability while ensuring smooth 60 FPS gameplay.

The game uses a component-based architecture where each major system (physics, rendering, audio, input) operates independently but communicates through a central game state object. This allows for easy testing and modification of individual systems without affecting others.

## Architecture

### High-Level Architecture

```mermaid
graph TD
    A[HTML Entry Point] --> B[Game Engine]
    B --> C[Game State Manager]
    B --> D[Game Loop]
    D --> E[Input Handler]
    D --> F[Physics Engine]
    D --> G[Collision Detector]
    D --> H[Canvas Renderer]
    D --> I[Audio Manager]
    C --> J[Score System]
    F --> K[Ghost Character]
    F --> L[Pipe Manager]
```

### Component Responsibilities

1. **Game Engine**: Initializes all systems, manages the main game loop, coordinates updates
2. **Game State Manager**: Tracks current game state (START, PLAYING, GAME_OVER), handles state transitions
3. **Input Handler**: Captures and processes mouse clicks and keyboard events
4. **Physics Engine**: Updates positions based on velocity and gravity, manages game physics constants
5. **Collision Detector**: Checks for intersections between ghost and pipes/boundaries
6. **Canvas Renderer**: Draws all game elements to the HTML5 canvas
7. **Audio Manager**: Loads and plays sound effects
8. **Score System**: Tracks current score, manages high score persistence
9. **Ghost Character**: Represents player character with position, velocity, and sprite
10. **Pipe Manager**: Generates, updates, and removes pipe obstacles

## Components and Interfaces

### Game Engine

The Game Engine is the central coordinator that initializes all systems and runs the main game loop.

```javascript
class GameEngine {
  constructor(canvasId)
  init()
  start()
  gameLoop(timestamp)
  update(deltaTime)
  render()
  reset()
}
```

**Key Methods:**
- `init()`: Initializes canvas, loads assets, sets up event listeners
- `gameLoop(timestamp)`: Main loop using requestAnimationFrame for smooth 60 FPS
- `update(deltaTime)`: Updates all game systems based on elapsed time
- `render()`: Delegates rendering to Canvas Renderer
- `reset()`: Resets game state for new game

### Game State Manager

Manages the three game states and transitions between them.

```javascript
class GameStateManager {
  constructor()
  getState()
  setState(newState)
  isPlaying()
  isGameOver()
  isStart()
}

// States enum
const GameState = {
  START: 'START',
  PLAYING: 'PLAYING',
  GAME_OVER: 'GAME_OVER'
}
```

### Ghost Character

Represents the player-controlled character with physics properties.

```javascript
class Ghost {
  constructor(x, y, sprite)
  jump()
  update(deltaTime, gravity)
  reset()
  getBounds()
}
```

**Properties:**
- `x, y`: Current position
- `velocityY`: Vertical velocity
- `sprite`: Image object for ghosty.png
- `width, height`: Sprite dimensions
- `rotation`: Current rotation angle for visual feedback

**Physics Constants:**
- Jump velocity: -8 pixels/frame
- Gravity: 0.5 pixels/frame²
- Terminal velocity: 10 pixels/frame

### Pipe Manager

Manages the generation, movement, and removal of pipe obstacles.

```javascript
class PipeManager {
  constructor(canvasWidth, canvasHeight)
  update(deltaTime, scrollSpeed)
  generatePipe()
  removePipe(pipe)
  getPipes()
  reset()
  shouldGeneratePipe()
}

class Pipe {
  constructor(x, gapY, gapHeight, canvasHeight)
  update(scrollSpeed)
  isOffScreen()
  getBounds()
  isPassed(ghostX)
}
```

**Pipe Generation Logic:**
- New pipes generated every 2 seconds (120 frames at 60 FPS)
- Gap height: 150 pixels
- Gap position: Random between 20% and 80% of canvas height
- Pipe width: 60 pixels
- Scroll speed: 2 pixels/frame

### Physics Engine

Handles all physics calculations including gravity, velocity, and movement.

```javascript
class PhysicsEngine {
  constructor(gravity)
  applyGravity(entity, deltaTime)
  updatePosition(entity, deltaTime)
  clampVelocity(entity, maxVelocity)
}
```

**Constants:**
- Gravity: 0.5 pixels/frame²
- Terminal velocity: 10 pixels/frame
- Jump impulse: -8 pixels/frame

### Collision Detector

Performs bounding box collision detection between ghost and obstacles.

```javascript
class CollisionDetector {
  checkPipeCollision(ghost, pipes)
  checkBoundaryCollision(ghost, canvasHeight)
  rectanglesIntersect(rect1, rect2)
}
```

**Collision Detection:**
- Uses axis-aligned bounding box (AABB) collision
- Checks ghost against all active pipes
- Checks ghost against top (y < 0) and bottom (y > canvasHeight) boundaries

### Canvas Renderer

Handles all drawing operations to the HTML5 canvas.

```javascript
class CanvasRenderer {
  constructor(canvas, context)
  clear()
  drawBackground()
  drawGhost(ghost)
  drawPipes(pipes)
  drawScore(score, highScore)
  drawStartScreen()
  drawGameOverScreen(score, highScore)
}
```

**Rendering Details:**
- Background: Light blue (#87CEEB)
- Pipes: Green (#4CAF50) rectangles
- Score: White text at bottom center
- Ghost: Rendered with slight rotation based on velocity
- All text uses monospace font for retro aesthetic

### Audio Manager

Manages loading and playback of sound effects.

```javascript
class AudioManager {
  constructor()
  loadSound(name, path)
  playSound(name)
  init()
}
```

**Sound Effects:**
- Jump: assets/jump.wav (played on every jump)
- Game Over: assets/game_over.wav (played on collision)

**Browser Compatibility:**
- Handles autoplay policy by initializing audio on first user interaction
- Gracefully handles audio loading failures
- Uses HTML5 Audio API

### Input Handler

Processes user input from mouse and keyboard.

```javascript
class InputHandler {
  constructor(canvas, onJump)
  init()
  handleClick(event)
  handleKeyDown(event)
  destroy()
}
```

**Input Mapping:**
- Mouse click (anywhere on canvas) → Jump
- Spacebar → Jump
- Up arrow → Jump
- Prevents key repeat for sustained presses

### Score System

Tracks current score and persists high score.

```javascript
class ScoreSystem {
  constructor()
  incrementScore()
  getScore()
  getHighScore()
  reset()
  saveHighScore()
  loadHighScore()
}
```

**Scoring Logic:**
- Score increments by 1 when ghost passes through pipe gap
- Each pipe tracks whether it has been scored
- High score persisted to localStorage with key "flappyKiroHighScore"

## Data Models

### Game State

```javascript
{
  state: GameState,           // Current game state
  ghost: Ghost,               // Player character
  pipes: Pipe[],             // Active pipe obstacles
  score: number,             // Current score
  highScore: number,         // Best score
  frameCount: number,        // Frames since game start
  lastTimestamp: number      // Last frame timestamp for delta calculation
}
```

### Ghost

```javascript
{
  x: number,                 // X position (fixed at 100px from left)
  y: number,                 // Y position (center of canvas initially)
  velocityY: number,         // Vertical velocity
  width: number,             // Sprite width
  height: number,            // Sprite height
  sprite: Image,             // Loaded sprite image
  rotation: number           // Rotation angle in radians
}
```

### Pipe

```javascript
{
  x: number,                 // X position (starts at canvas width)
  gapY: number,              // Y position of gap center
  gapHeight: number,         // Height of navigable gap (150px)
  width: number,             // Pipe width (60px)
  canvasHeight: number,      // Reference to canvas height
  scored: boolean            // Whether this pipe has been scored
}
```

### Bounds (for collision detection)

```javascript
{
  x: number,                 // Left edge
  y: number,                 // Top edge
  width: number,             // Width
  height: number             // Height
}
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
- If ghosty.png fails to load, render a colored rectangle as fallback
- Log error to console for debugging
- Game remains playable with fallback graphics

**Audio Loading Failures:**
- If sound files fail to load, continue game without audio
- Log error to console
- Do not block game initialization or execution
- Gracefully handle browser autoplay policies by initializing audio on first user interaction

### Browser Compatibility Issues

**Canvas Support:**
- Check for canvas support on initialization
- Display error message if canvas is not supported
- Provide link to modern browser download

**LocalStorage Failures:**
- Wrap localStorage access in try-catch blocks
- If localStorage is unavailable (private browsing), keep high score in memory only
- Game continues normally without persistence

### Runtime Errors

**Frame Rate Issues:**
- Use deltaTime for physics calculations to handle variable frame rates
- Clamp deltaTime to maximum value to prevent physics explosions on lag spikes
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

**Library:** fast-check (JavaScript property-based testing library)

**Configuration:**
- Minimum 100 iterations per property test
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

**Library:** Jest (JavaScript testing framework)

**Unit Test Coverage:**
- State transitions (START → PLAYING → GAME_OVER)
- Audio playback triggers (jump sound, game over sound)
- LocalStorage persistence (save/load high score)
- Input event handling (mouse click, keyboard keys)
- Asset loading error handling
- Collision detection edge cases (exact boundary conditions)
- Rendering function calls (verify correct methods invoked)

**Test Organization:**
- One test file per component/class
- Group related tests using describe blocks
- Use beforeEach for common setup
- Mock external dependencies (canvas, audio, localStorage)

### Integration Testing

**Manual Testing Checklist:**
- Game loads and displays start screen
- Click/keyboard input starts game
- Ghost responds to jump input
- Pipes scroll smoothly across screen
- Collision detection works accurately
- Score increments when passing pipes
- High score persists across page reloads
- Game over screen displays correctly
- Restart from game over works
- Audio plays at appropriate times
- Game works in Chrome, Firefox, Safari, Edge
- Game handles window resize appropriately

### Test Data Generation

**For Property-Based Tests:**
- Ghost positions: Random Y coordinates within canvas bounds
- Pipe positions: Random X coordinates and gap Y positions
- Velocities: Random values within realistic ranges
- Time deltas: Random frame times between 8ms and 33ms (30-120 FPS)
- Scores: Random integers from 0 to 1000

**Edge Cases to Cover:**
- Ghost at exact boundary positions (y = 0, y = canvasHeight)
- Pipes at exact scoring threshold (x + width = ghostX)
- Zero velocity and maximum velocity
- First frame after game start
- Empty pipe array
- Maximum score values
