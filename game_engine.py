"""
GameEngine - Core game loop and system coordinator for Flappy Kiro
"""
import pygame
import sys
from game_state_manager import GameStateManager, GameState
from ghost import Ghost
from input_handler import InputHandler
from pipe_manager import PipeManager
from collision_detector import CollisionDetector
from score_system import ScoreSystem
from renderer import Renderer
from audio_manager import AudioManager
from ai_bot import AIBot


class GameEngine:
    """Main game engine that coordinates all game systems."""
    
    def __init__(self, width: int, height: int):
        """
        Initialize game engine with display dimensions.
        
        Args:
            width: Display width in pixels
            height: Display height in pixels
        """
        self.width = width
        self.height = height
        self.screen = None
        self.clock = None
        self.running = False
        self.state_manager = None
        self.ghost = None
        self.input_handler = None
        self.pipe_manager = None
        self.collision_detector = None
        self.score_system = None
        self.renderer = None
        self.audio_manager = None
        self.ai_bot = None
        
    def init(self) -> None:
        """Initialize Pygame, load assets, set up event handlers."""
        # Initialize Pygame modules
        pygame.init()
        pygame.mixer.init()
        pygame.font.init()
        
        # Create display surface
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Flappy Kiro")
        
        # Create clock for FPS control
        self.clock = pygame.time.Clock()
        
        # Initialize state manager
        self.state_manager = GameStateManager()
        
        # Initialize ghost at center of screen
        ghost_x = 100  # Fixed X position from left
        ghost_y = self.height / 2  # Center vertically
        self.ghost = Ghost(ghost_x, ghost_y)
        
        # Initialize input handler with jump callback
        self.input_handler = InputHandler(self._handle_jump)
        self.input_handler.on_toggle_bot = self._toggle_bot
        
        # Initialize pipe manager
        self.pipe_manager = PipeManager(self.width, self.height)
        
        # Initialize collision detector
        self.collision_detector = CollisionDetector()
        
        # Initialize score system
        self.score_system = ScoreSystem()
        
        # Initialize renderer
        self.renderer = Renderer(self.screen)
        
        # Initialize audio manager
        self.audio_manager = AudioManager()
        self.audio_manager.init()
        
        # Initialize AI bot
        self.ai_bot = AIBot()
        
    def run(self) -> None:
        """Start the main game loop."""
        self.running = True
        last_time = pygame.time.get_ticks()
        
        while self.running:
            # Calculate delta time in seconds
            current_time = pygame.time.get_ticks()
            delta_time = (current_time - last_time) / 1000.0
            last_time = current_time
            
            # Handle events
            events = pygame.event.get()
            if self.input_handler:
                if not self.input_handler.handle_events(events):
                    self.running = False
            
            # Update game state
            self.update(delta_time)
            
            # Render
            self.render()
            
            # Control frame rate at 60 FPS
            self.clock.tick(60)
        
        # Cleanup
        pygame.quit()
        sys.exit()
    
    def update(self, delta_time: float) -> None:
        """
        Update all game systems based on elapsed time.
        
        Args:
            delta_time: Time elapsed since last frame in seconds
        """
        # Update AI bot cooldown
        if self.ai_bot:
            self.ai_bot.update(delta_time)
        
        # Only update game objects during PLAYING state
        if self.state_manager.is_playing():
            # Update ghost physics (only during PLAYING)
            if self.ghost:
                self.ghost.update(delta_time)
            
            # AI bot decision making
            if self.ai_bot and self.ai_bot.is_enabled() and self.ghost and self.pipe_manager:
                if self.ai_bot.should_jump(self.ghost, self.pipe_manager.get_pipes(), self.height):
                    self.ghost.jump()
                    # Play jump sound
                    if self.audio_manager:
                        self.audio_manager.play_sound("jump")
            
            # Update pipes
            if self.pipe_manager:
                self.pipe_manager.update(delta_time)
            
            # Check for collisions
            if self.collision_detector and self.ghost and self.pipe_manager:
                # Check pipe collisions
                pipes = self.pipe_manager.get_pipes()
                if self.collision_detector.check_pipe_collision(self.ghost, pipes):
                    self.state_manager.set_state(GameState.GAME_OVER)
                    # Play game over sound
                    if self.audio_manager:
                        self.audio_manager.play_sound("game_over")
                    # Update high score on game over
                    if self.score_system:
                        self.score_system.save_high_score()
                    return
                
                # Check boundary collisions
                if self.collision_detector.check_boundary_collision(self.ghost, self.height):
                    self.state_manager.set_state(GameState.GAME_OVER)
                    # Play game over sound
                    if self.audio_manager:
                        self.audio_manager.play_sound("game_over")
                    # Update high score on game over
                    if self.score_system:
                        self.score_system.save_high_score()
                    return
            
            # Check for pipe passes and increment score
            if self.score_system and self.ghost and self.pipe_manager:
                for pipe in self.pipe_manager.get_pipes():
                    if not pipe.scored and pipe.is_passed(self.ghost.x):
                        pipe.scored = True
                        self.score_system.increment_score()
    
    def render(self) -> None:
        """Delegate rendering to Renderer based on game state."""
        if not self.renderer:
            return
        
        # Clear and draw background
        self.renderer.draw_background()
        
        current_state = self.state_manager.get_state()
        
        if current_state == GameState.START:
            # Draw ghost on start screen
            if self.ghost:
                self.renderer.draw_ghost(self.ghost)
            # Draw start screen overlay
            self.renderer.draw_start_screen()
        elif current_state == GameState.PLAYING:
            # Draw game elements
            if self.pipe_manager:
                self.renderer.draw_pipes(self.pipe_manager.get_pipes())
            if self.ghost:
                self.renderer.draw_ghost(self.ghost)
            if self.score_system:
                bot_enabled = self.ai_bot.is_enabled() if self.ai_bot else False
                self.renderer.draw_score(
                    self.score_system.get_score(),
                    self.score_system.get_high_score(),
                    bot_enabled
                )
        elif current_state == GameState.GAME_OVER:
            # Draw game over screen
            if self.score_system:
                self.renderer.draw_game_over_screen(
                    self.score_system.get_score(),
                    self.score_system.get_high_score()
                )
        
        # Update display
        pygame.display.flip()
    
    def _handle_jump(self) -> None:
        """Handle jump input based on current game state."""
        current_state = self.state_manager.get_state()
        
        # Allow state transitions even when bot is enabled
        if current_state == GameState.START:
            # Transition from START to PLAYING
            self.state_manager.set_state(GameState.PLAYING)
            return
        elif current_state == GameState.GAME_OVER:
            # Reset game and transition back to PLAYING
            self.reset()
            self.state_manager.set_state(GameState.PLAYING)
            return
        
        # Don't allow manual jump during PLAYING if AI bot is enabled
        if self.ai_bot and self.ai_bot.is_enabled():
            return
        
        # Make ghost jump during gameplay (manual control only)
        if current_state == GameState.PLAYING:
            if self.ghost:
                self.ghost.jump()
                # Play jump sound
                if self.audio_manager:
                    self.audio_manager.play_sound("jump")
    
    def _toggle_bot(self) -> None:
        """Toggle AI bot on/off."""
        if self.ai_bot:
            self.ai_bot.toggle()
    
    def reset(self) -> None:
        """Reset game state for a new game.
        
        Resets ghost to initial position, clears all pipes, resets score to 0,
        and maintains high score.
        """
        # Reset ghost to initial position
        if self.ghost:
            ghost_x = 100
            ghost_y = self.height / 2
            self.ghost.x = ghost_x
            self.ghost.y = ghost_y
            self.ghost.velocity_y = 0.0
            self.ghost.rotation = 0.0
        
        # Clear all pipes
        if self.pipe_manager:
            self.pipe_manager.reset()
        
        # Reset score to 0 (high score is maintained)
        if self.score_system:
            self.score_system.reset()
