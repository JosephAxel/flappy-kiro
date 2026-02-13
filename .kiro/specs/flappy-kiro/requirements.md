# Requirements Document

## Introduction

Flappy Kiro is a retro desktop endless scroller game where players guide a ghost character through obstacles. Inspired by classic endless runner mechanics, the game features simple one-button controls, gravity-based physics, and score tracking. The game uses existing sprite and sound assets to create an engaging, arcade-style experience built with Python and Pygame.

## Glossary

- **Game_Engine**: The core system managing game state, rendering, and update loops
- **Ghost_Character**: The player-controlled sprite that responds to input and gravity
- **Pipe_Obstacle**: Green pipes extending from top and bottom of the screen that the player must navigate through
- **Game_State**: The current state of the game (menu, playing, game over)
- **Score_System**: The system tracking current score and high score with JSON file persistence
- **Physics_Engine**: The system handling gravity, collision detection, and movement
- **Input_Handler**: The system processing mouse clicks and keyboard input via Pygame events
- **Audio_Manager**: The system managing sound effect playback using Pygame mixer
- **Pygame_Renderer**: The Pygame-based rendering system

## Requirements

### Requirement 1: Ghost Character Control

**User Story:** As a player, I want to control a ghost character with simple input, so that I can navigate through obstacles.

#### Acceptance Criteria

1. WHEN the player clicks the mouse or presses a key, THE Ghost_Character SHALL jump upward with a fixed velocity
2. WHILE no input is received, THE Ghost_Character SHALL continuously fall downward due to gravity
3. THE Ghost_Character SHALL use the sprite located at assets/ghosty.png
4. WHEN the Ghost_Character jumps, THE Audio_Manager SHALL play the sound effect from assets/jump.wav
5. THE Physics_Engine SHALL update the Ghost_Character position at a consistent frame rate

### Requirement 2: Obstacle Generation and Movement

**User Story:** As a player, I want obstacles to appear continuously, so that the game provides an ongoing challenge.

#### Acceptance Criteria

1. THE Game_Engine SHALL generate Pipe_Obstacle pairs at regular intervals
2. WHEN a Pipe_Obstacle is generated, THE Game_Engine SHALL create both a top pipe and bottom pipe with a gap between them
3. THE Pipe_Obstacle SHALL scroll from right to left at a constant speed
4. WHEN a Pipe_Obstacle moves completely off the left edge of the screen, THE Game_Engine SHALL remove it from the game
5. THE Pipe_Obstacle SHALL be rendered as green pipes extending from the top and bottom of the screen
6. THE Game_Engine SHALL ensure the gap between top and bottom pipes is consistent and navigable

### Requirement 3: Collision Detection

**User Story:** As a player, I want the game to detect when I hit obstacles, so that the game provides fair challenge and feedback.

#### Acceptance Criteria

1. WHEN the Ghost_Character intersects with any Pipe_Obstacle, THE Physics_Engine SHALL detect a collision
2. WHEN the Ghost_Character moves above the top boundary of the screen, THE Physics_Engine SHALL detect a collision
3. WHEN the Ghost_Character moves below the bottom boundary of the screen, THE Physics_Engine SHALL detect a collision
4. WHEN a collision is detected, THE Game_Engine SHALL transition to the game over state
5. THE Physics_Engine SHALL use bounding box collision detection for accuracy

### Requirement 4: Score Tracking

**User Story:** As a player, I want to see my score increase as I progress, so that I can track my performance and compete with my previous attempts.

#### Acceptance Criteria

1. WHEN the Ghost_Character successfully passes through a Pipe_Obstacle gap, THE Score_System SHALL increment the current score by one
2. THE Score_System SHALL display the current score during gameplay
3. THE Score_System SHALL maintain a high score across game sessions
4. WHEN the current score exceeds the high score, THE Score_System SHALL update the high score
5. THE Score_System SHALL persist the high score using JSON file storage
6. WHEN the game ends, THE Score_System SHALL display both current score and high score

### Requirement 5: Game State Management

**User Story:** As a player, I want clear game states and transitions, so that I understand when to play and when the game has ended.

#### Acceptance Criteria

1. WHEN the game first loads, THE Game_Engine SHALL display a start screen with instructions
2. WHEN the player provides input on the start screen, THE Game_Engine SHALL transition to the playing state
3. WHEN a collision occurs, THE Game_Engine SHALL transition to the game over state
4. WHEN in the game over state, THE Audio_Manager SHALL play the sound effect from assets/game_over.wav
5. WHEN in the game over state and the player provides input, THE Game_Engine SHALL reset the game and return to the playing state
6. THE Game_Engine SHALL reset the Ghost_Character position and Pipe_Obstacle positions when starting a new game

### Requirement 6: Visual Rendering

**User Story:** As a player, I want a retro aesthetic with clear visuals, so that the game is enjoyable and easy to understand.

#### Acceptance Criteria

1. THE Pygame_Renderer SHALL render the game using Pygame display surface
2. THE Pygame_Renderer SHALL use a light blue background color
3. THE Pygame_Renderer SHALL render the Ghost_Character sprite at its current position
4. THE Pygame_Renderer SHALL render all active Pipe_Obstacle objects as green rectangles
5. THE Pygame_Renderer SHALL render the score display at the bottom of the screen
6. THE Pygame_Renderer SHALL maintain a consistent frame rate of at least 30 frames per second
7. THE Pygame_Renderer SHALL scale graphics appropriately for the display size

### Requirement 7: Input Handling

**User Story:** As a player, I want multiple input options, so that I can play the game comfortably.

#### Acceptance Criteria

1. WHEN the player clicks anywhere in the game window, THE Input_Handler SHALL trigger a jump action
2. WHEN the player presses the spacebar, THE Input_Handler SHALL trigger a jump action
3. WHEN the player presses the up arrow key, THE Input_Handler SHALL trigger a jump action
4. THE Input_Handler SHALL prevent multiple jumps from a single sustained key press
5. THE Input_Handler SHALL work consistently across different operating systems

### Requirement 8: Audio Management

**User Story:** As a player, I want sound effects for my actions, so that the game feels responsive and engaging.

#### Acceptance Criteria

1. WHEN a jump action occurs, THE Audio_Manager SHALL play assets/jump.wav
2. WHEN the game transitions to game over state, THE Audio_Manager SHALL play assets/game_over.wav
3. THE Audio_Manager SHALL handle cases where audio files fail to load gracefully
4. THE Audio_Manager SHALL not block game execution while loading or playing sounds
5. THE Audio_Manager SHALL use Pygame mixer for audio playback

### Requirement 9: Platform Compatibility

**User Story:** As a player, I want the game to work on my computer, so that I can play without compatibility issues.

#### Acceptance Criteria

1. THE Game_Engine SHALL run on systems with Python 3.8 or higher and Pygame installed
2. THE Game_Engine SHALL work on Windows, macOS, and Linux operating systems
3. THE Game_Engine SHALL handle window close events appropriately
4. THE Game_Engine SHALL provide a Python script as the entry point
5. THE Game_Engine SHALL load all assets from the assets/ directory
