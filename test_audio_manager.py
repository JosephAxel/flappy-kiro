"""Unit tests for AudioManager class."""

import pytest
import pygame
from audio_manager import AudioManager


def test_audio_manager_initialization():
    """Test that AudioManager initializes correctly."""
    pygame.init()
    audio_manager = AudioManager()
    assert audio_manager.sounds == {}
    pygame.quit()


def test_audio_manager_load_sound_success():
    """Test loading a valid sound file."""
    pygame.init()
    audio_manager = AudioManager()
    
    # Load actual sound file
    audio_manager.load_sound("jump", "assets/jump.wav")
    
    # Sound should be loaded
    assert "jump" in audio_manager.sounds
    assert audio_manager.sounds["jump"] is not None
    
    pygame.quit()


def test_audio_manager_load_sound_file_not_found():
    """Test graceful handling of missing sound file."""
    pygame.init()
    audio_manager = AudioManager()
    
    # Try to load non-existent file
    audio_manager.load_sound("missing", "assets/nonexistent.wav")
    
    # Should handle gracefully
    assert "missing" in audio_manager.sounds
    assert audio_manager.sounds["missing"] is None
    
    pygame.quit()


def test_audio_manager_play_sound():
    """Test playing a loaded sound."""
    pygame.init()
    audio_manager = AudioManager()
    
    # Load and play sound
    audio_manager.load_sound("jump", "assets/jump.wav")
    
    # Should not raise exception
    audio_manager.play_sound("jump")
    
    pygame.quit()


def test_audio_manager_play_sound_not_loaded():
    """Test playing a sound that wasn't loaded."""
    pygame.init()
    audio_manager = AudioManager()
    
    # Try to play sound that doesn't exist
    # Should not raise exception
    audio_manager.play_sound("nonexistent")
    
    pygame.quit()


def test_audio_manager_play_sound_failed_to_load():
    """Test playing a sound that failed to load."""
    pygame.init()
    audio_manager = AudioManager()
    
    # Load a sound that doesn't exist
    audio_manager.load_sound("missing", "assets/nonexistent.wav")
    
    # Try to play it - should not raise exception
    audio_manager.play_sound("missing")
    
    pygame.quit()


def test_audio_manager_init():
    """Test that init loads all game sounds."""
    pygame.init()
    audio_manager = AudioManager()
    
    # Initialize audio system
    audio_manager.init()
    
    # Should have loaded jump and game_over sounds
    assert "jump" in audio_manager.sounds
    assert "game_over" in audio_manager.sounds
    
    pygame.quit()


def test_audio_manager_multiple_sounds():
    """Test loading and playing multiple sounds."""
    pygame.init()
    audio_manager = AudioManager()
    
    # Load multiple sounds
    audio_manager.load_sound("jump", "assets/jump.wav")
    audio_manager.load_sound("game_over", "assets/game_over.wav")
    
    # Both should be loaded
    assert "jump" in audio_manager.sounds
    assert "game_over" in audio_manager.sounds
    
    # Should be able to play both
    audio_manager.play_sound("jump")
    audio_manager.play_sound("game_over")
    
    pygame.quit()
