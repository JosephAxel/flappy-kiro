"""
AI Bot for Flappy Kiro - Intelligent auto-play system
Simple but effective strategy: Keep ghost aligned with pipe gap center
"""
from typing import List, Optional
import logging
from ghost import Ghost
from pipe import Pipe

# Setup logging for AI bot
logger = logging.getLogger(__name__)


class AIBot:
    """AI bot that can play Flappy Kiro automatically."""
    
    def __init__(self):
        """Initialize AI bot."""
        self.enabled = False
        self.jump_cooldown = 0  # Prevent rapid jumping
        self.cooldown_time = 0.1  # Reduced cooldown for more responsive jumping
        self.frame_count = 0  # Track frames for logging
    
    def toggle(self) -> None:
        """Toggle bot on/off."""
        self.enabled = not self.enabled
        print(f"AI Bot: {'ENABLED' if self.enabled else 'DISABLED'}")
    
    def is_enabled(self) -> bool:
        """Check if bot is currently enabled.
        
        Returns:
            True if bot is enabled, False otherwise
        """
        return self.enabled
    
    def update(self, delta_time: float) -> None:
        """Update bot state (cooldown timer).
        
        Args:
            delta_time: Time elapsed since last frame in seconds
        """
        if self.jump_cooldown > 0:
            self.jump_cooldown -= delta_time
    
    def should_jump(self, ghost: Ghost, pipes: List[Pipe], canvas_height: int) -> bool:
        """Determine if ghost should jump based on game state.
        
        Better strategy: Only jump when BELOW target to avoid over-jumping
        
        Args:
            ghost: The ghost character
            pipes: List of active pipes
            canvas_height: Height of the game canvas
            
        Returns:
            True if ghost should jump, False otherwise
        """
        if not self.enabled:
            return False
        
        self.frame_count += 1
        
        # Check cooldown to prevent rapid jumping
        if self.jump_cooldown > 0:
            return False
        
        # Calculate ghost center Y position
        ghost_center_y = ghost.y + ghost.height / 2
        
        # Find the next pipe ahead of ghost
        next_pipe = self._find_next_pipe(ghost, pipes)
        
        if next_pipe is None:
            # No pipes ahead, maintain middle height
            target_y = canvas_height / 2
            pipe_info = "NO PIPE"
        else:
            # Target is the gap center of next pipe
            target_y = next_pipe.gap_y
            distance = next_pipe.x - ghost.x
            pipe_info = f"Pipe X:{next_pipe.x:.0f} Gap:{next_pipe.gap_y:.0f} Dist:{distance:.0f}"
        
        # Log every 10 frames
        if self.frame_count % 10 == 0:
            logger.info(f"Frame {self.frame_count} | Ghost Y:{ghost.y:.1f} Center:{ghost_center_y:.1f} Vel:{ghost.velocity_y:.1f} | Target:{target_y:.1f} | {pipe_info}")
        
        # FIXED: Only jump if ghost is BELOW target (not above!)
        # Add margin to account for falling
        threshold = target_y + 10  # Jump when 10 pixels below target
        
        if ghost_center_y > threshold:
            self.jump_cooldown = self.cooldown_time
            logger.info(f">>> JUMP! Ghost center {ghost_center_y:.1f} > threshold {threshold:.1f} (target {target_y:.1f})")
            return True
        
        return False
    
    def _find_next_pipe(self, ghost: Ghost, pipes: List[Pipe]) -> Optional[Pipe]:
        """Find the next pipe ahead of the ghost.
        
        Args:
            ghost: The ghost character
            pipes: List of active pipes
            
        Returns:
            The next pipe ahead of ghost, or None if no pipes ahead
        """
        next_pipe = None
        min_distance = float('inf')
        
        for pipe in pipes:
            # Only consider pipes ahead of ghost
            if pipe.x + pipe.width > ghost.x:
                distance = pipe.x - ghost.x
                if distance < min_distance:
                    min_distance = distance
                    next_pipe = pipe
        
        return next_pipe
