"""Ghost character class for Flappy Kiro game."""
import pygame


class Ghost:
    """Represents the player-controlled ghost character with physics properties."""
    
    # Physics constants
    JUMP_VELOCITY = -8  # pixels/frame (negative is upward)
    GRAVITY = 0.5  # pixels/frame²
    TERMINAL_VELOCITY = 10  # pixels/frame (maximum fall speed)
    
    def __init__(self, x: float, y: float, sprite_path: str = "assets/ghosty.png"):
        """Initialize ghost with position and sprite.
        
        Args:
            x: Initial X position
            y: Initial Y position
            sprite_path: Path to the ghost sprite image
        """
        self.initial_x = x
        self.initial_y = y
        self.x = x
        self.y = y
        self.velocity_y = 0.0
        
        # Load sprite
        try:
            original_sprite = pygame.image.load(sprite_path)
            # Scale down sprite to reasonable size (40x40 pixels)
            self.width = 40
            self.height = 40
            self.sprite = pygame.transform.scale(original_sprite, (self.width, self.height))
        except (pygame.error, FileNotFoundError) as e:
            print(f"Warning: Failed to load ghost sprite: {e}")
            # Create fallback rectangle
            self.width = 40
            self.height = 40
            self.sprite = pygame.Surface((self.width, self.height))
            self.sprite.fill((255, 255, 255))  # White fallback
        
        self.rotation = 0.0
    
    def jump(self) -> None:
        """Apply jump velocity to ghost."""
        self.velocity_y = self.JUMP_VELOCITY
    
    def update(self, delta_time: float) -> None:
        """Update ghost position and velocity based on physics.
        
        Args:
            delta_time: Time elapsed since last frame in seconds
        """
        # Apply gravity to velocity
        self.velocity_y += self.GRAVITY
        
        # Clamp velocity to terminal velocity
        if self.velocity_y > self.TERMINAL_VELOCITY:
            self.velocity_y = self.TERMINAL_VELOCITY
        
        # Update position based on velocity
        self.y += self.velocity_y
        
        # Update rotation based on velocity for visual feedback
        self.rotation = max(-30, min(30, self.velocity_y * 3))
    
    def reset(self) -> None:
        """Reset ghost to initial state."""
        self.x = self.initial_x
        self.y = self.initial_y
        self.velocity_y = 0.0
        self.rotation = 0.0
    
    def get_bounds(self) -> pygame.Rect:
        """Get bounding rectangle for collision detection.
        
        Returns:
            pygame.Rect representing the ghost's collision bounds
        """
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)
