# Implementation Plan: Flappy Kiro

## Overview

This implementation plan breaks down the Flappy Kiro game into discrete coding tasks. The approach follows an incremental development strategy: starting with core infrastructure, then implementing game mechanics, adding collision detection and scoring, and finally polishing with audio and visual elements. Each task builds on previous work to ensure the game remains functional at every step.

## Tasks

- [ ] 1. Set up project structure and HTML entry point
  - Create index.html with canvas element and basic styling
  - Link to main JavaScript file
  - Set up canvas with appropriate dimensions (800x600)
  - Add basic CSS for centering and styling
  - _Requirements: 9.4, 6.1_

- [ ] 2. Implement core game engine and game loop
  - [ ] 2.1 Create GameEngine class with initialization and game loop
    - Implement constructor, init(), start(), gameLoop() methods
    - Use requestAnimationFrame for 60 FPS loop
    - Calculate deltaTime for frame-independent physics
    - _Requirements: 6.6_
  
  - [ ] 2.2 Create GameStateManager class
    - Implement state enum (START, PLAYING, GAME_OVER)
    - Implement state getters and setters
    - _Requirements: 5.1, 5.2, 5.3_
  
  - [ ] 2.3 Integrate GameStateManager into GameEngine
    - Initialize state manager in game engine
    - Wire up state transitions
    - _Requirements: 5.1_

- [ ] 3. Implement Ghost character with physics
  - [ ] 3.1 Create Ghost class with position and velocity
    - Implement constructor with initial position
    - Add jump() method to set upward velocity
    - Add update() method to apply gravity and update position
    - Add getBounds() method for collision detection
    - Load ghosty.png sprite
    - _Requirements: 1.1, 1.2, 1.3_
  
  - [ ]* 3.2 Write property test for ghost physics
    - **Property 1: Ghost Physics Behavior**
    - **Validates: Requirements 1.1, 1.2**
    - Test that gravity increases velocity and position updates correctly
    - Test that jump sets velocity to jump constant
  
  - [ ] 3.3 Integrate Ghost into GameEngine
    - Create ghost instance in game engine
    - Update ghost in game loop
    - _Requirements: 1.1, 1.2_

- [ ] 4. Implement input handling
  - [ ] 4.1 Create InputHandler class
    - Implement mouse click listener on canvas
    - Implement keyboard listeners (spacebar, up arrow)
    - Add key repeat prevention logic
    - Call jump callback on valid input
    - _Requirements: 7.1, 7.2, 7.3, 7.4_
  
  - [ ]* 4.2 Write property test for input debouncing
    - **Property 9: Input Debouncing**
    - **Validates: Requirements 7.4**
    - Test that repeated keydown events without keyup only trigger one jump
  
  - [ ]* 4.3 Write unit tests for input handling
    - Test mouse click triggers jump
    - Test spacebar triggers jump
    - Test up arrow triggers jump
    - _Requirements: 7.1, 7.2, 7.3_
  
  - [ ] 4.4 Wire InputHandler to GameEngine
    - Initialize input handler with jump callback
    - Handle input differently based on game state
    - _Requirements: 5.2, 5.5_

- [ ] 5. Implement pipe obstacles
  - [ ] 5.1 Create Pipe class
    - Implement constructor with position and gap parameters
    - Add update() method to move pipe left
    - Add getBounds() method returning top and bottom rectangles
    - Add isPassed() method to check if ghost has passed
    - _Requirements: 2.2, 2.3_
  
  - [ ] 5.2 Create PipeManager class
    - Implement pipe generation logic with timing
    - Implement update() to move all pipes
    - Implement removal of off-screen pipes
    - Generate pipes with random gap positions
    - _Requirements: 2.1, 2.4, 2.6_
  
  - [ ]* 5.3 Write property test for pipe lifecycle
    - **Property 2: Pipe Lifecycle Management**
    - **Validates: Requirements 2.1, 2.3, 2.4**
    - Test pipe movement, generation timing, and removal
  
  - [ ]* 5.4 Write property test for pipe gap consistency
    - **Property 3: Pipe Gap Consistency**
    - **Validates: Requirements 2.2, 2.6**
    - Test that all generated pipes have correct gap height
  
  - [ ] 5.5 Integrate PipeManager into GameEngine
    - Create pipe manager instance
    - Update pipes in game loop
    - _Requirements: 2.1_

- [ ] 6. Checkpoint - Ensure basic game mechanics work
  - Ensure all tests pass, ask the user if questions arise.

- [ ] 7. Implement collision detection
  - [ ] 7.1 Create CollisionDetector class
    - Implement rectanglesIntersect() for AABB collision
    - Implement checkPipeCollision() to test ghost against all pipes
    - Implement checkBoundaryCollision() for top/bottom bounds
    - _Requirements: 3.1, 3.2, 3.3, 3.5_
  
  - [ ]* 7.2 Write property test for pipe collision detection
    - **Property 4: Pipe Collision Detection**
    - **Validates: Requirements 3.1**
    - Test collision detection with random ghost and pipe positions
  
  - [ ]* 7.3 Write property test for boundary collision detection
    - **Property 5: Boundary Collision Detection**
    - **Validates: Requirements 3.2, 3.3**
    - Test boundary collision with random Y positions
  
  - [ ]* 7.4 Write unit tests for collision edge cases
    - Test exact boundary conditions (y = 0, y = canvasHeight)
    - Test ghost exactly touching pipe edges
    - _Requirements: 3.1, 3.2, 3.3_
  
  - [ ] 7.5 Integrate collision detection into GameEngine
    - Check collisions every frame during PLAYING state
    - Transition to GAME_OVER state on collision
    - _Requirements: 3.4_

- [ ] 8. Implement score tracking
  - [ ] 8.1 Create ScoreSystem class
    - Implement score increment logic
    - Implement high score tracking
    - Implement localStorage persistence (saveHighScore, loadHighScore)
    - Handle localStorage errors gracefully
    - _Requirements: 4.1, 4.3, 4.4, 4.5_
  
  - [ ]* 8.2 Write property test for score increment
    - **Property 6: Score Increment on Pipe Pass**
    - **Validates: Requirements 4.1**
    - Test score increments when ghost passes pipes
  
  - [ ]* 8.3 Write property test for high score update
    - **Property 7: High Score Update**
    - **Validates: Requirements 4.4**
    - Test high score updates to maximum of current and existing
  
  - [ ]* 8.4 Write unit tests for score persistence
    - Test high score saves to localStorage
    - Test high score loads from localStorage
    - Test graceful handling of localStorage failures
    - _Requirements: 4.3, 4.5_
  
  - [ ] 8.5 Integrate ScoreSystem into GameEngine
    - Create score system instance
    - Check for pipe passes and increment score
    - Update high score on game over
    - _Requirements: 4.1, 4.4_

- [ ] 9. Implement rendering system
  - [ ] 9.1 Create CanvasRenderer class
    - Implement clear() to clear canvas
    - Implement drawBackground() with light blue color
    - Implement drawGhost() to render ghost sprite
    - Implement drawPipes() to render all pipes as green rectangles
    - Implement drawScore() to display score at bottom
    - Implement drawStartScreen() with instructions
    - Implement drawGameOverScreen() with final scores
    - _Requirements: 6.2, 6.3, 6.4, 6.5_
  
  - [ ] 9.2 Integrate CanvasRenderer into GameEngine
    - Create renderer instance with canvas context
    - Call appropriate draw methods based on game state
    - Render every frame in game loop
    - _Requirements: 6.1_

- [ ] 10. Implement audio system
  - [ ] 10.1 Create AudioManager class
    - Implement loadSound() to load audio files
    - Implement playSound() to play loaded sounds
    - Load jump.wav and game_over.wav
    - Handle audio loading failures gracefully
    - Handle browser autoplay policies
    - _Requirements: 1.4, 5.4, 8.3_
  
  - [ ]* 10.2 Write unit tests for audio playback
    - Test jump sound plays on jump
    - Test game over sound plays on collision
    - Test graceful handling of audio load failures
    - _Requirements: 1.4, 5.4, 8.3_
  
  - [ ] 10.3 Integrate AudioManager into GameEngine
    - Create audio manager instance
    - Play jump sound when ghost jumps
    - Play game over sound on collision
    - _Requirements: 1.4, 5.4_

- [ ] 11. Implement game reset functionality
  - [ ] 11.1 Add reset() method to GameEngine
    - Reset ghost to initial position
    - Clear all pipes
    - Reset score to 0
    - Maintain high score
    - Reset frame counter
    - _Requirements: 5.6_
  
  - [ ]* 11.2 Write property test for game reset
    - **Property 8: Game Reset Restores Initial State**
    - **Validates: Requirements 5.6**
    - Test that reset restores all initial values except high score
  
  - [ ] 11.3 Wire reset to game over input
    - Call reset when input received in GAME_OVER state
    - Transition back to PLAYING state
    - _Requirements: 5.5_

- [ ] 12. Checkpoint - Ensure all core features work
  - Ensure all tests pass, ask the user if questions arise.

- [ ] 13. Add error handling and fallbacks
  - [ ] 13.1 Add asset loading error handling
    - Add fallback rectangle for missing ghost sprite
    - Log errors to console
    - Continue game with fallbacks
    - _Requirements: 8.3_
  
  - [ ] 13.2 Add canvas support detection
    - Check for canvas support on load
    - Display error message if not supported
    - _Requirements: 9.1_
  
  - [ ] 13.3 Add localStorage error handling
    - Wrap localStorage calls in try-catch
    - Fall back to in-memory high score if unavailable
    - _Requirements: 4.3, 4.5_

- [ ] 14. Polish and final integration
  - [ ] 14.1 Add visual polish
    - Add ghost rotation based on velocity
    - Ensure smooth animations
    - Verify retro aesthetic
    - _Requirements: 6.3_
  
  - [ ] 14.2 Test cross-browser compatibility
    - Manually test in Chrome, Firefox, Safari, Edge
    - Fix any browser-specific issues
    - _Requirements: 7.5, 9.2_
  
  - [ ] 14.3 Final integration testing
    - Play through complete game sessions
    - Verify all features work together
    - Test edge cases manually
    - _Requirements: All_

- [ ] 15. Final checkpoint - Complete testing
  - Ensure all tests pass, ask the user if questions arise.

## Notes

- Tasks marked with `*` are optional and can be skipped for faster MVP
- Each task references specific requirements for traceability
- Checkpoints ensure incremental validation at key milestones
- Property tests validate universal correctness properties across randomized inputs
- Unit tests validate specific examples, edge cases, and integration points
- The game should remain playable after each major task completion
