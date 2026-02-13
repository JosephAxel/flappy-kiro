"""AudioManager class for Flappy Kiro game."""

import pygame
from typing import Dict


class AudioManager:
    """Manages loading and playback of sound effects."""
    
    def __init__(self):
        """Initialize audio manager and sound dictionary."""
        # Initialize pygame mixer
        pygame.mixer.init()
        
        # Dictionary to store loaded sounds
        self.sounds: Dict[str, pygame.mixer.Sound] = {}
    
    def load_sound(self, name: str, path: str) -> None:
        """Load a sound file.
        
        Args:
            name: Identifier for the sound
            path: Path to the sound file
        """
        try:
            sound = pygame.mixer.Sound(path)
            self.sounds[name] = sound
        except (pygame.error, FileNotFoundError) as e:
            # Gracefully handle audio loading failures
            print(f"Warning: Could not load sound '{name}' from {path}: {e}")
            self.sounds[name] = None
    
    def play_sound(self, name: str) -> None:
        """Play a loaded sound.
        
        Args:
            name: Identifier of the sound to play
        """
        if name in self.sounds and self.sounds[name] is not None:
            try:
                self.sounds[name].play()
            except pygame.error as e:
                # Gracefully handle playback errors
                print(f"Warning: Could not play sound '{name}': {e}")
    
    def init(self) -> None:
        """Initialize audio system and load sound effects."""
        # Load jump sound
        self.load_sound("jump", "assets/jump.wav")
        
        # Load game over sound
        self.load_sound("game_over", "assets/game_over.wav")
