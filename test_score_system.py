import pytest
import json
from pathlib import Path
from score_system import ScoreSystem


class TestScoreSystem:
    """Unit tests for ScoreSystem class."""
    
    def test_initial_score_is_zero(self, tmp_path):
        """Test that initial score is 0."""
        save_file = tmp_path / "test_score.json"
        score_system = ScoreSystem(str(save_file))
        assert score_system.get_score() == 0
    
    def test_increment_score(self, tmp_path):
        """Test that increment_score increases score by 1."""
        save_file = tmp_path / "test_score.json"
        score_system = ScoreSystem(str(save_file))
        score_system.increment_score()
        assert score_system.get_score() == 1
        score_system.increment_score()
        assert score_system.get_score() == 2
    
    def test_reset_score(self, tmp_path):
        """Test that reset sets score back to 0."""
        save_file = tmp_path / "test_score.json"
        score_system = ScoreSystem(str(save_file))
        score_system.increment_score()
        score_system.increment_score()
        score_system.reset()
        assert score_system.get_score() == 0
    
    def test_high_score_updates_when_exceeded(self, tmp_path):
        """Test that high score updates when current score exceeds it."""
        save_file = tmp_path / "test_score.json"
        score_system = ScoreSystem(str(save_file))
        score_system.increment_score()
        score_system.increment_score()
        score_system.increment_score()
        assert score_system.get_high_score() == 3
    
    def test_high_score_maintained_after_reset(self, tmp_path):
        """Test that high score is maintained after reset."""
        save_file = tmp_path / "test_score.json"
        score_system = ScoreSystem(str(save_file))
        score_system.increment_score()
        score_system.increment_score()
        score_system.increment_score()
        high_score = score_system.get_high_score()
        score_system.reset()
        assert score_system.get_high_score() == high_score
        assert score_system.get_score() == 0
    
    def test_save_high_score_to_file(self, tmp_path):
        """Test that high score is saved to JSON file."""
        save_file = tmp_path / "test_score.json"
        score_system = ScoreSystem(str(save_file))
        score_system.increment_score()
        score_system.increment_score()
        score_system.increment_score()
        score_system.save_high_score()
        
        # Verify file exists and contains correct data
        assert save_file.exists()
        with open(save_file, 'r') as f:
            data = json.load(f)
            assert data["high_score"] == 3
    
    def test_load_high_score_from_file(self, tmp_path):
        """Test that high score is loaded from JSON file."""
        save_file = tmp_path / "test_score.json"
        
        # Create a file with a high score
        with open(save_file, 'w') as f:
            json.dump({"high_score": 42}, f)
        
        # Load it
        score_system = ScoreSystem(str(save_file))
        assert score_system.get_high_score() == 42
    
    def test_load_high_score_file_not_exists(self, tmp_path):
        """Test that high score defaults to 0 when file doesn't exist."""
        save_file = tmp_path / "nonexistent.json"
        score_system = ScoreSystem(str(save_file))
        assert score_system.get_high_score() == 0
    
    def test_load_high_score_invalid_json(self, tmp_path):
        """Test graceful handling of invalid JSON file."""
        save_file = tmp_path / "test_score.json"
        
        # Create invalid JSON file
        with open(save_file, 'w') as f:
            f.write("invalid json content")
        
        # Should handle gracefully and default to 0
        score_system = ScoreSystem(str(save_file))
        assert score_system.get_high_score() == 0
    
    def test_load_high_score_missing_key(self, tmp_path):
        """Test graceful handling of JSON file missing high_score key."""
        save_file = tmp_path / "test_score.json"
        
        # Create JSON file without high_score key
        with open(save_file, 'w') as f:
            json.dump({"other_key": 123}, f)
        
        # Should handle gracefully and default to 0
        score_system = ScoreSystem(str(save_file))
        assert score_system.get_high_score() == 0
    
    def test_save_high_score_read_only_directory(self, tmp_path, monkeypatch):
        """Test graceful handling of file I/O errors during save."""
        save_file = tmp_path / "test_score.json"
        score_system = ScoreSystem(str(save_file))
        score_system.increment_score()
        
        # Mock open to raise PermissionError
        def mock_open(*args, **kwargs):
            raise PermissionError("Permission denied")
        
        monkeypatch.setattr("builtins.open", mock_open)
        
        # Should not raise exception
        score_system.save_high_score()
        # Game continues with in-memory score
        assert score_system.get_high_score() == 1
    
    def test_high_score_persists_across_instances(self, tmp_path):
        """Test that high score persists across multiple ScoreSystem instances."""
        save_file = tmp_path / "test_score.json"
        
        # First instance
        score_system1 = ScoreSystem(str(save_file))
        score_system1.increment_score()
        score_system1.increment_score()
        score_system1.increment_score()
        score_system1.save_high_score()
        
        # Second instance should load the saved high score
        score_system2 = ScoreSystem(str(save_file))
        assert score_system2.get_high_score() == 3
    
    def test_high_score_not_decreased(self, tmp_path):
        """Test that high score is never decreased."""
        save_file = tmp_path / "test_score.json"
        score_system = ScoreSystem(str(save_file))
        
        # Set high score to 10
        for _ in range(10):
            score_system.increment_score()
        assert score_system.get_high_score() == 10
        
        # Reset and score only 5
        score_system.reset()
        for _ in range(5):
            score_system.increment_score()
        
        # High score should still be 10
        assert score_system.get_high_score() == 10
        assert score_system.get_score() == 5
