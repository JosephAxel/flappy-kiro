# Implementation Plan: Flappy Kiro

## Overview

This implementation plan breaks down the Flappy Kiro game into discrete coding tasks. The approach follows an incremental development strategy: starting with core infrastructure, then implementing game mechanics, adding collision detection and scoring, and finally polishing with audio and visual elements. Each task builds on previous work to ensure the game remains functional at every step.

## Tasks

- [x] 1. Set up project structure and main entry point
  - Create main.py with Pygame initialization
  - Set up display window with dimensions (800x600)
  - Initialize Pygame modules (display, mixer, font)
  - Create basic game loop structure with clock for FPS control
  - Set up requirements.txt with pygame dependency
  - _Requirements: 9.4, 6.1_

- [x] 2. Implement core game engine and game loop
  - [ ] 2.1 Create GameEngine class with initialization and game loop
    - Implement __init__(), run() methods
    - Use pygame.time.Clock for 60 FPS control
    - Calculate delta_time for frame-independent physics
    - Handle pygame.QUIT event for window closing
    - _Requirements: 6.6_
  
  - [x] 2.2 Create GameStateManager class
    - Implement GameState enum (START, PLAYING, GAME_OVER)
    - Implement state getters and setters
    - _Requirements: 5.1, 5.2, 5.3_
  
  - [x] 2.3 Integrate GameStateManager into GameEngine
    - Initialize state manager in game engine
    - Wire up state transitions
    - _Requirements: 5.1_

- [x] 3. Implement Ghost character with physics
  - [x] 3.1 Create Ghost class with position and velocity
    - Implement __init__() with initial position
    - Add jump() method to set upward velocity
    - Add update(delta_time) method to apply gravity and update position
    - Add get_bounds() method returning pygame.Rect for collision detection
    - Load ghosty.png sprite using pygame.image.load()
    - _Requirements: 1.1, 1.2, 1.3_
  
  - [ ]* 3.2 Write property test for ghost physics using Hypothesis
    - **Property 1: Ghost Physics Behavior**
    - **Validates: Requirements 1.1, 1.2**
    - Test that gravity increases velocity and position updates correctly
    - Test that jump sets velocity to jump constant
  
  - [x] 3.3 Integrate Ghost into GameEngine
    - Create ghost instance in game engine
    - Update ghost in game loop
    - _Requirements: 1.1, 1.2_

- [x] 4. Implement input handling
  - [x] 4.1 Create InputHandler class
    - Implement handle_events() to process pygame events
    - Handle pygame.MOUSEBUTTONDOWN for mouse clicks
    - Handle pygame.KEYDOWN for spacebar and up arrow
    - Add key repeat prevention logic using key state tracking
    - Call jump callback on valid input
    - _Requirements: 7.1, 7.2, 7.3, 7.4_
  
  - [ ]* 4.2 Write property test for input debouncing using Hypothesis
    - **Property 9: Input Debouncing**
    - **Validates: Requirements 7.4**
    - Test that repeated keydown events without keyup only trigger one jump
  
  - [ ]* 4.3 Write unit tests for input handling using pytest
    - Test mouse click triggers jump
    - Test spacebar triggers jump
    - Test up arrow triggers jump
    - _Requirements: 7.1, 7.2, 7.3_
  
  - [x] 4.4 Wire InputHandler to GameEngine
    - Initialize input handler with jump callback
    - Handle input differently based on game state
    - _Requirements: 5.2, 5.5_

- [x] 5. Implement pipe obstacles
  - [x] 5.1 Create Pipe class
    - Implement __init__() with position and gap parameters
    - Add update(delta_time) method to move pipe left
    - Add get_bounds() method returning tuple of pygame.Rect for top and bottom
    - Add is_passed(ghost_x) method to check if ghost has passed
    - _Requirements: 2.2, 2.3_
  
  - [x] 5.2 Create PipeManager class
    - Implement pipe generation logic with timing
    - Implement update(delta_time) to move all pipes
    - Implement removal of off-screen pipes
    - Generate pipes with random gap positions using random module
    - _Requirements: 2.1, 2.4, 2.6_
  
  - [ ]* 5.3 Write property test for pipe lifecycle using Hypothesis
    - **Property 2: Pipe Lifecycle Management**
    - **Validates: Requirements 2.1, 2.3, 2.4**
    - Test pipe movement, generation timing, and removal
  
  - [ ]* 5.4 Write property test for pipe gap consistency using Hypothesis
    - **Property 3: Pipe Gap Consistency**
    - **Validates: Requirements 2.2, 2.6**
    - Test that all generated pipes have correct gap height
  
  - [x] 5.5 Integrate PipeManager into GameEngine
    - Create pipe manager instance
    - Update pipes in game loop
    - _Requirements: 2.1_

- [x] 6. Checkpoint - Ensure basic game mechanics work
  - Ensure all tests pass, ask the user if questions arise.

- [x] 7. Implement collision detection
  - [x] 7.1 Create CollisionDetector class
    - Implement rectangles_intersect() for AABB collision using pygame.Rect.colliderect()
    - Implement check_pipe_collision() to test ghost against all pipes
    - Implement check_boundary_collision() for top/bottom bounds
    - _Requirements: 3.1, 3.2, 3.3, 3.5_
  
  - [ ]* 7.2 Write property test for pipe collision detection using Hypothesis
    - **Property 4: Pipe Collision Detection**
    - **Validates: Requirements 3.1**
    - Test collision detection with random ghost and pipe positions
  
  - [ ]* 7.3 Write property test for boundary collision detection using Hypothesis
    - **Property 5: Boundary Collision Detection**
    - **Validates: Requirements 3.2, 3.3**
    - Test boundary collision with random Y positions
  
  - [ ]* 7.4 Write unit tests for collision edge cases using pytest
    - Test exact boundary conditions (y = 0, y = canvas_height)
    - Test ghost exactly touching pipe edges
    - _Requirements: 3.1, 3.2, 3.3_
  
  - [x] 7.5 Integrate collision detection into GameEngine
    - Check collisions every frame during PLAYING state
    - Transition to GAME_OVER state on collision
    - _Requirements: 3.4_

- [x] 8. Implement score tracking
  - [x] 8.1 Create ScoreSystem class
    - Implement score increment logic
    - Implement high score tracking
    - Implement file-based persistence (save_high_score, load_high_score) using JSON
    - Store high score in .flappy_kiro_highscore.json in user home directory
    - Handle file I/O errors gracefully
    - _Requirements: 4.1, 4.3, 4.4, 4.5_
  
  - [ ]* 8.2 Write property test for score increment using Hypothesis
    - **Property 6: Score Increment on Pipe Pass**
    - **Validates: Requirements 4.1**
    - Test score increments when ghost passes pipes
  
  - [ ]* 8.3 Write property test for high score update using Hypothesis
    - **Property 7: High Score Update**
    - **Validates: Requirements 4.4**
    - Test high score updates to maximum of current and existing
  
  - [ ]* 8.4 Write unit tests for score persistence using pytest
    - Test high score saves to file
    - Test high score loads from file
    - Test graceful handling of file I/O failures
    - _Requirements: 4.3, 4.5_
  
  - [x] 8.5 Integrate ScoreSystem into GameEngine
    - Create score system instance
    - Check for pipe passes and increment score
    - Update high score on game over
    - _Requirements: 4.1, 4.4_

- [x] 9. Implement rendering system
  - [x] 9.1 Create Renderer class
    - Implement clear() to fill screen with background color
    - Implement draw_background() with light blue color
    - Implement draw_ghost() to blit ghost sprite
    - Implement draw_pipes() to render all pipes as green rectangles using pygame.draw.rect()
    - Implement draw_score() to display score at bottom using pygame.font
    - Implement draw_start_screen() with instructions
    - Implement draw_game_over_screen() with final scores
    - _Requirements: 6.2, 6.3, 6.4, 6.5_
  
  - [x] 9.2 Integrate Renderer into GameEngine
    - Create renderer instance with pygame display surface
    - Call appropriate draw methods based on game state
    - Call pygame.display.flip() every frame to update display
    - _Requirements: 6.1_

- [x] 10. Implement audio system
  - [x] 10.1 Create AudioManager class
    - Implement load_sound() to load audio files using pygame.mixer.Sound()
    - Implement play_sound() to play loaded sounds
    - Load jump.wav and game_over.wav
    - Handle audio loading failures gracefully
    - Initialize pygame.mixer with appropriate settings
    - _Requirements: 1.4, 5.4, 8.3_
  
  - [ ]* 10.2 Write unit tests for audio playback using pytest
    - Test jump sound plays on jump
    - Test game over sound plays on collision
    - Test graceful handling of audio load failures
    - _Requirements: 1.4, 5.4, 8.3_
  
  - [x] 10.3 Integrate AudioManager into GameEngine
    - Create audio manager instance
    - Play jump sound when ghost jumps
    - Play game over sound on collision
    - _Requirements: 1.4, 5.4_

- [x] 11. Implement game reset functionality
  - [x] 11.1 Add reset() method to GameEngine
    - Reset ghost to initial position
    - Clear all pipes
    - Reset score to 0
    - Maintain high score
    - Reset frame counter
    - _Requirements: 5.6_
  
  - [ ]* 11.2 Write property test for game reset using Hypothesis
    - **Property 8: Game Reset Restores Initial State**
    - **Validates: Requirements 5.6**
    - Test that reset restores all initial values except high score
  
  - [x] 11.3 Wire reset to game over input
    - Call reset when input received in GAME_OVER state
    - Transition back to PLAYING state
    - _Requirements: 5.5_

- [x] 12. Checkpoint - Ensure all core features work
  - Ensure all tests pass, ask the user if questions arise.

- [x] 13. Add error handling and fallbacks
  - [x] 13.1 Add asset loading error handling
    - Add fallback rectangle for missing ghost sprite
    - Log errors using Python logging module
    - Continue game with fallbacks
    - _Requirements: 8.3_
  
  - [x] 13.2 Add Pygame initialization error handling
    - Check for Pygame initialization success
    - Display error message if initialization fails
    - _Requirements: 9.1_
  
  - [x] 13.3 Add file I/O error handling
    - Wrap file operations in try-except blocks
    - Fall back to in-memory high score if file unavailable
    - _Requirements: 4.3, 4.5_

- [x] 14. Polish and final integration
  - [x] 14.1 Add visual polish
    - Add ghost rotation based on velocity using pygame.transform.rotate()
    - Ensure smooth animations
    - Verify retro aesthetic
    - _Requirements: 6.3_
  
  - [x] 14.2 Test cross-platform compatibility
    - Manually test on Windows, macOS, Linux
    - Fix any platform-specific issues
    - _Requirements: 7.5, 9.2_
  
  - [x] 14.3 Final integration testing
    - Play through complete game sessions
    - Verify all features work together
    - Test edge cases manually
    - _Requirements: All_

- [x] 15. Final checkpoint - Complete testing
  - Ensure all tests pass, ask the user if questions arise.

## Notes

- Tasks marked with `*` are optional and can be skipped for faster MVP
- Each task references specific requirements for traceability
- Checkpoints ensure incremental validation at key milestones
- Property tests use Hypothesis library and validate universal correctness properties across randomized inputs
- Unit tests use pytest and validate specific examples, edge cases, and integration points
- The game should remain playable after each major task completion
- Testing configuration: pytest for unit tests, Hypothesis for property-based tests (minimum 100 iterations per property test)
