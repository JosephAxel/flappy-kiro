"""Collision detection system for Flappy Kiro game."""

from typing import List
import pygame
from ghost import Ghost
from pipe import Pipe


class CollisionDetector:
    """Performs bounding box collision detection between ghost and obstacles."""
    
    def check_pipe_collision(self, ghost: Ghost, pipes: List[Pipe]) -> bool:
        """Check if ghost collides with any pipe.
        
        Args:
            ghost: The ghost character
            pipes: List of active pipe obstacles
            
        Returns:
            True if collision detected, False otherwise
        """
        ghost_bounds = ghost.get_bounds()
        
        for pipe in pipes:
            top_rect, bottom_rect = pipe.get_bounds()
            if self.rectangles_intersect(ghost_bounds, top_rect) or \
               self.rectangles_intersect(ghost_bounds, bottom_rect):
                return True
        
        return False
    
    def check_boundary_collision(self, ghost: Ghost, canvas_height: int) -> bool:
        """Check if ghost collides with top or bottom boundary.
        
        Args:
            ghost: The ghost character
            canvas_height: Height of the game canvas
            
        Returns:
            True if collision detected, False otherwise
        """
        # Check top boundary (y < 0)
        if ghost.y < 0:
            return True
        
        # Check bottom boundary (y + height > canvas_height)
        if ghost.y + ghost.height > canvas_height:
            return True
        
        return False
    
    def rectangles_intersect(self, rect1: pygame.Rect, rect2: pygame.Rect) -> bool:
        """Check if two rectangles intersect using AABB collision.
        
        Args:
            rect1: First rectangle
            rect2: Second rectangle
            
        Returns:
            True if rectangles intersect, False otherwise
        """
        return rect1.colliderect(rect2)
