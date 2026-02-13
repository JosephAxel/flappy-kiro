"""Unit tests for PipeManager class."""
import pytest
from pipe_manager import PipeManager
from pipe import Pipe


@pytest.fixture
def pipe_manager():
    """Create a pipe manager instance for testing."""
    return PipeManager(canvas_width=800, canvas_height=600)


def test_pipe_manager_initialization(pipe_manager):
    """Test pipe manager initializes with correct properties."""
    assert pipe_manager.canvas_width == 800
    assert pipe_manager.canvas_height == 600
    assert pipe_manager.pipes == []
    assert pipe_manager.time_since_last_pipe == 0.0
    assert pipe_manager.pipe_interval == 2.0
    assert pipe_manager.gap_height == 150


def test_generate_pipe_creates_pipe(pipe_manager):
    """Test generate_pipe creates a new pipe at right edge."""
    pipe_manager.generate_pipe()
    
    assert len(pipe_manager.pipes) == 1
    pipe = pipe_manager.pipes[0]
    assert pipe.x == 800  # At right edge
    assert pipe.gap_height == 150
    assert pipe.canvas_height == 600
    # Gap should be between 20% and 80% of canvas height
    assert 120 <= pipe.gap_y <= 480


def test_generate_pipe_random_gap_positions(pipe_manager):
    """Test generate_pipe creates pipes with varying gap positions."""
    gap_positions = []
    for _ in range(10):
        pipe_manager.generate_pipe()
        gap_positions.append(pipe_manager.pipes[-1].gap_y)
    
    # Check all gaps are within valid range
    for gap_y in gap_positions:
        assert 120 <= gap_y <= 480
    
    # Check there's variation (not all the same)
    assert len(set(gap_positions)) > 1


def test_should_generate_pipe_timing(pipe_manager):
    """Test should_generate_pipe returns True after interval."""
    assert not pipe_manager.should_generate_pipe()
    
    pipe_manager.time_since_last_pipe = 1.5
    assert not pipe_manager.should_generate_pipe()
    
    pipe_manager.time_since_last_pipe = 2.0
    assert pipe_manager.should_generate_pipe()
    
    pipe_manager.time_since_last_pipe = 3.0
    assert pipe_manager.should_generate_pipe()


def test_update_moves_pipes(pipe_manager):
    """Test update moves all pipes left."""
    pipe_manager.generate_pipe()
    initial_x = pipe_manager.pipes[0].x
    
    pipe_manager.update(0.1)  # 0.1 seconds
    
    # Pipe should move left (scroll_speed = 120 pixels/second)
    assert pipe_manager.pipes[0].x < initial_x
    assert pipe_manager.pipes[0].x == initial_x - 12.0  # 120 * 0.1


def test_update_removes_offscreen_pipes(pipe_manager):
    """Test update removes pipes that have moved off screen."""
    # Create a pipe that's already off screen
    pipe_manager.pipes.append(Pipe(x=-100, gap_y=300, gap_height=150, canvas_height=600))
    
    assert len(pipe_manager.pipes) == 1
    
    pipe_manager.update(0.1)
    
    # Off-screen pipe should be removed
    assert len(pipe_manager.pipes) == 0


def test_update_generates_new_pipes(pipe_manager):
    """Test update generates new pipes at regular intervals."""
    assert len(pipe_manager.pipes) == 0
    
    # Update for 2 seconds (should generate one pipe)
    pipe_manager.update(2.0)
    
    assert len(pipe_manager.pipes) == 1
    
    # Update for another 2 seconds (should generate another pipe)
    pipe_manager.update(2.0)
    
    assert len(pipe_manager.pipes) == 2


def test_update_resets_timer_after_generation(pipe_manager):
    """Test update resets timer after generating a pipe."""
    pipe_manager.time_since_last_pipe = 2.5
    
    pipe_manager.update(0.1)
    
    # Timer should be reset after generation
    assert pipe_manager.time_since_last_pipe == 0.0


def test_get_pipes_returns_active_pipes(pipe_manager):
    """Test get_pipes returns list of active pipes."""
    assert pipe_manager.get_pipes() == []
    
    pipe_manager.generate_pipe()
    pipe_manager.generate_pipe()
    
    pipes = pipe_manager.get_pipes()
    assert len(pipes) == 2
    assert all(isinstance(pipe, Pipe) for pipe in pipes)


def test_reset_clears_all_pipes(pipe_manager):
    """Test reset clears all pipes and resets timer."""
    pipe_manager.generate_pipe()
    pipe_manager.generate_pipe()
    pipe_manager.time_since_last_pipe = 1.5
    
    assert len(pipe_manager.pipes) == 2
    
    pipe_manager.reset()
    
    assert len(pipe_manager.pipes) == 0
    assert pipe_manager.time_since_last_pipe == 0.0


def test_multiple_updates_with_pipe_lifecycle(pipe_manager):
    """Test complete pipe lifecycle: generation, movement, and removal."""
    # Generate first pipe
    pipe_manager.update(2.0)
    assert len(pipe_manager.pipes) == 1
    first_pipe_x = pipe_manager.pipes[0].x
    
    # Move pipes and generate second pipe
    pipe_manager.update(2.0)
    assert len(pipe_manager.pipes) == 2
    assert pipe_manager.pipes[0].x < first_pipe_x
    
    # Continue updating until first pipe goes off screen
    # At 120 pixels/second, it takes about 7.5 seconds to move 900 pixels off screen
    for _ in range(60):  # 60 * 0.1 = 6 seconds
        pipe_manager.update(0.1)
    
    # First pipe should be removed, but others remain
    assert len(pipe_manager.pipes) >= 1
    # Verify no pipes are off screen
    for pipe in pipe_manager.pipes:
        assert not pipe.is_off_screen()


def test_update_increments_time_tracker(pipe_manager):
    """Test update increments time_since_last_pipe correctly."""
    assert pipe_manager.time_since_last_pipe == 0.0
    
    pipe_manager.update(0.5)
    assert pipe_manager.time_since_last_pipe == 0.5
    
    pipe_manager.update(0.3)
    assert pipe_manager.time_since_last_pipe == 0.8
    
    pipe_manager.update(0.7)
    assert pipe_manager.time_since_last_pipe == 1.5
