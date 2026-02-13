"""
GameStateManager - Manages game state transitions for Flappy Kiro
"""
from enum import Enum


class GameState(Enum):
    """Game state enumeration."""
    START = "START"
    PLAYING = "PLAYING"
    GAME_OVER = "GAME_OVER"


class GameStateManager:
    """Manages the three game states and transitions between them."""
    
    def __init__(self):
        """Initialize state manager with START state."""
        self._state = GameState.START
    
    def get_state(self) -> GameState:
        """
        Get current game state.
        
        Returns:
            Current GameState
        """
        return self._state
    
    def set_state(self, new_state: GameState) -> None:
        """
        Set new game state.
        
        Args:
            new_state: The new GameState to transition to
        """
        self._state = new_state
    
    def is_playing(self) -> bool:
        """
        Check if game is in PLAYING state.
        
        Returns:
            True if in PLAYING state, False otherwise
        """
        return self._state == GameState.PLAYING
    
    def is_game_over(self) -> bool:
        """
        Check if game is in GAME_OVER state.
        
        Returns:
            True if in GAME_OVER state, False otherwise
        """
        return self._state == GameState.GAME_OVER
    
    def is_start(self) -> bool:
        """
        Check if game is in START state.
        
        Returns:
            True if in START state, False otherwise
        """
        return self._state == GameState.START
