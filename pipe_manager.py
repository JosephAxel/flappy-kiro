"""Pipe manager class for Flappy Kiro game."""

import random
from typing import List
from pipe import Pipe


class PipeManager:
    """Manages the generation, movement, and removal of pipe obstacles."""
    
    def __init__(self, canvas_width: int, canvas_height: int):
        """Initialize pipe manager with canvas dimensions.
        
        Args:
            canvas_width: Width of the game canvas
            canvas_height: Height of the game canvas
        """
        self.canvas_width = canvas_width
        self.canvas_height = canvas_height
        self.pipes: List[Pipe] = []
        self.time_since_last_pipe = 0.0
        self.pipe_interval = 2.0  # Generate new pipe every 2 seconds
        self.gap_height = 150  # Height of navigable gap
    
    def update(self, delta_time: float) -> None:
        """Update all pipes and generate new ones as needed.
        
        Args:
            delta_time: Time elapsed since last update in seconds
        """
        # Update time tracker for pipe generation
        self.time_since_last_pipe += delta_time
        
        # Move all existing pipes
        for pipe in self.pipes:
            pipe.update(delta_time)
        
        # Remove off-screen pipes
        self.pipes = [pipe for pipe in self.pipes if not pipe.is_off_screen()]
        
        # Generate new pipe if needed
        if self.should_generate_pipe():
            self.generate_pipe()
            self.time_since_last_pipe = 0.0
    
    def generate_pipe(self) -> None:
        """Generate a new pipe at the right edge with random gap position."""
        # Random gap position between 20% and 80% of canvas height
        min_gap_y = self.canvas_height * 0.2
        max_gap_y = self.canvas_height * 0.8
        gap_y = random.uniform(min_gap_y, max_gap_y)
        
        # Create new pipe at right edge of canvas
        new_pipe = Pipe(
            x=self.canvas_width,
            gap_y=gap_y,
            gap_height=self.gap_height,
            canvas_height=self.canvas_height
        )
        self.pipes.append(new_pipe)
    
    def should_generate_pipe(self) -> bool:
        """Check if it's time to generate a new pipe.
        
        Returns:
            True if enough time has passed since last pipe generation
        """
        return self.time_since_last_pipe >= self.pipe_interval
    
    def get_pipes(self) -> List[Pipe]:
        """Get list of active pipes.
        
        Returns:
            List of active Pipe objects
        """
        return self.pipes
    
    def reset(self) -> None:
        """Clear all pipes and reset generation timer."""
        self.pipes.clear()
        self.time_since_last_pipe = 0.0
