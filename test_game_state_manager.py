"""
Unit tests for GameStateManager
"""
import pytest
from game_state_manager import GameState, GameStateManager


class TestGameStateManager:
    """Test suite for GameStateManager class."""
    
    def test_initial_state_is_start(self):
        """Test that GameStateManager initializes with START state."""
        manager = GameStateManager()
        assert manager.get_state() == GameState.START
        assert manager.is_start() is True
        assert manager.is_playing() is False
        assert manager.is_game_over() is False
    
    def test_set_state_to_playing(self):
        """Test transitioning to PLAYING state."""
        manager = GameStateManager()
        manager.set_state(GameState.PLAYING)
        assert manager.get_state() == GameState.PLAYING
        assert manager.is_playing() is True
        assert manager.is_start() is False
        assert manager.is_game_over() is False
    
    def test_set_state_to_game_over(self):
        """Test transitioning to GAME_OVER state."""
        manager = GameStateManager()
        manager.set_state(GameState.GAME_OVER)
        assert manager.get_state() == GameState.GAME_OVER
        assert manager.is_game_over() is True
        assert manager.is_start() is False
        assert manager.is_playing() is False
    
    def test_state_transitions(self):
        """Test complete state transition cycle: START -> PLAYING -> GAME_OVER -> PLAYING."""
        manager = GameStateManager()
        
        # START -> PLAYING
        manager.set_state(GameState.PLAYING)
        assert manager.is_playing() is True
        
        # PLAYING -> GAME_OVER
        manager.set_state(GameState.GAME_OVER)
        assert manager.is_game_over() is True
        
        # GAME_OVER -> PLAYING (restart)
        manager.set_state(GameState.PLAYING)
        assert manager.is_playing() is True
    
    def test_get_state_returns_correct_enum(self):
        """Test that get_state returns the correct GameState enum value."""
        manager = GameStateManager()
        
        for state in [GameState.START, GameState.PLAYING, GameState.GAME_OVER]:
            manager.set_state(state)
            assert manager.get_state() == state
            assert isinstance(manager.get_state(), GameState)
