"""Input handler for Flappy Kiro game."""
from typing import Callable, List
import pygame


class InputHandler:
    """Processes user input from mouse and keyboard using Pygame events."""
    
    def __init__(self, on_jump: Callable[[], None]):
        """Initialize input handler with jump callback.
        
        Args:
            on_jump: Callback function to execute when jump input is detected
        """
        self.on_jump = on_jump
        self.on_toggle_bot = None  # Callback for toggling AI bot
        self.key_pressed = {}  # Track key states for debouncing
    
    def handle_events(self, events: List[pygame.event.Event]) -> bool:
        """Process Pygame events.
        
        Args:
            events: List of pygame events to process
            
        Returns:
            False if quit event received, True otherwise
        """
        for event in events:
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.handle_click(event)
            elif event.type == pygame.KEYDOWN:
                self.handle_key_down(event)
            elif event.type == pygame.KEYUP:
                self.handle_key_up(event)
        
        return True
    
    def handle_click(self, event: pygame.event.Event) -> None:
        """Handle mouse click event.
        
        Args:
            event: Pygame mouse button down event
        """
        self.on_jump()
    
    def handle_key_down(self, event: pygame.event.Event) -> None:
        """Handle key down event with key repeat prevention.
        
        Args:
            event: Pygame key down event
        """
        # Check for AI bot toggle (key '0')
        if event.key == pygame.K_0:
            if not self.key_pressed.get(event.key, False):
                self.key_pressed[event.key] = True
                if self.on_toggle_bot:
                    self.on_toggle_bot()
            return
        
        # Check if this is a valid jump key
        if event.key in (pygame.K_SPACE, pygame.K_UP):
            # Only trigger jump if key wasn't already pressed (prevent key repeat)
            if not self.key_pressed.get(event.key, False):
                self.key_pressed[event.key] = True
                self.on_jump()
    
    def handle_key_up(self, event: pygame.event.Event) -> None:
        """Handle key up event to reset key state.
        
        Args:
            event: Pygame key up event
        """
        if event.key in self.key_pressed:
            self.key_pressed[event.key] = False
