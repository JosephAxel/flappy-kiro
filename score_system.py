import json
from pathlib import Path


class ScoreSystem:
    """Manages current score and high score with JSON file persistence."""
    
    def __init__(self, save_file: str = ".flappy_kiro_highscore.json"):
        """Initialize score system with save file path.
        
        Args:
            save_file: Name of the JSON file to store high score.
                      Defaults to .flappy_kiro_highscore.json in user home directory.
        """
        self._current_score = 0
        self._high_score = 0
        self._save_path = Path.home() / save_file
        self.load_high_score()
    
    def increment_score(self) -> None:
        """Increment current score by 1."""
        self._current_score += 1
        if self._current_score > self._high_score:
            self._high_score = self._current_score
    
    def get_score(self) -> int:
        """Get current score.
        
        Returns:
            Current score value.
        """
        return self._current_score
    
    def get_high_score(self) -> int:
        """Get high score.
        
        Returns:
            High score value.
        """
        return self._high_score
    
    def reset(self) -> None:
        """Reset current score to 0. High score is maintained."""
        self._current_score = 0
    
    def save_high_score(self) -> None:
        """Save high score to JSON file.
        
        Handles file I/O errors gracefully by catching exceptions.
        If save fails, the game continues with in-memory high score.
        """
        try:
            data = {"high_score": self._high_score}
            with open(self._save_path, 'w') as f:
                json.dump(data, f)
        except (IOError, OSError, PermissionError) as e:
            # Gracefully handle file I/O errors - game continues with in-memory score
            print(f"Warning: Could not save high score to {self._save_path}: {e}")
    
    def load_high_score(self) -> None:
        """Load high score from JSON file.
        
        Handles file I/O errors gracefully by catching exceptions.
        If load fails or file doesn't exist, high score defaults to 0.
        """
        try:
            if self._save_path.exists():
                with open(self._save_path, 'r') as f:
                    data = json.load(f)
                    self._high_score = data.get("high_score", 0)
        except (IOError, OSError, json.JSONDecodeError) as e:
            # Gracefully handle file I/O errors - high score defaults to 0
            print(f"Warning: Could not load high score from {self._save_path}: {e}")
            self._high_score = 0
