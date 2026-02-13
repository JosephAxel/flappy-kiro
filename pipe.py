"""Pipe obstacle class for Flappy Kiro game."""

import pygame


class Pipe:
    """Represents a pipe obstacle with top and bottom sections."""
    
    def __init__(self, x: float, gap_y: float, gap_height: float, canvas_height: int):
        """Initialize pipe with position and gap parameters.
        
        Args:
            x: X position of the pipe (starts at canvas width)
            gap_y: Y position of the gap center
            gap_height: Height of the navigable gap (typically 150px)
            canvas_height: Height of the game canvas
        """
        self.x = x
        self.gap_y = gap_y
        self.gap_height = gap_height
        self.canvas_height = canvas_height
        self.width = 60  # Standard pipe width
        self.scored = False  # Track if ghost has passed this pipe for scoring
    
    def update(self, delta_time: float) -> None:
        """Move pipe left based on scroll speed.
        
        Args:
            delta_time: Time elapsed since last update in seconds
        """
        scroll_speed = 120.0  # pixels per second (2 pixels/frame at 60 FPS)
        self.x -= scroll_speed * delta_time
    
    def get_bounds(self) -> tuple[pygame.Rect, pygame.Rect]:
        """Get bounding rectangles for top and bottom pipe sections.
        
        Returns:
            Tuple of (top_rect, bottom_rect) for collision detection
        """
        # Top pipe extends from top of screen to gap start
        gap_top = self.gap_y - self.gap_height / 2
        top_rect = pygame.Rect(self.x, 0, self.width, gap_top)
        
        # Bottom pipe extends from gap end to bottom of screen
        gap_bottom = self.gap_y + self.gap_height / 2
        bottom_rect = pygame.Rect(self.x, gap_bottom, self.width, self.canvas_height - gap_bottom)
        
        return (top_rect, bottom_rect)
    
    def is_passed(self, ghost_x: float) -> bool:
        """Check if ghost has passed this pipe.
        
        Args:
            ghost_x: X position of the ghost character
            
        Returns:
            True if ghost has passed the pipe (ghost_x > pipe_x + width)
        """
        return ghost_x > self.x + self.width
    
    def is_off_screen(self) -> bool:
        """Check if pipe has moved completely off the left edge.
        
        Returns:
            True if pipe is off screen
        """
        return self.x + self.width < 0
