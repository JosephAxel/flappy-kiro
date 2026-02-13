"""Tests for the Pipe class."""

import pytest
import pygame
from hypothesis import given, strategies as st, settings
from pipe import Pipe


# Initialize pygame for Rect operations
pygame.init()


class TestPipeInitialization:
    """Test pipe initialization."""
    
    def test_init_sets_position_and_gap_parameters(self):
        """Test that __init__ correctly sets position and gap parameters."""
        pipe = Pipe(x=400, gap_y=300, gap_height=150, canvas_height=600)
        
        assert pipe.x == 400
        assert pipe.gap_y == 300
        assert pipe.gap_height == 150
        assert pipe.canvas_height == 600
        assert pipe.width == 60
        assert pipe.scored is False
    
    def test_init_with_different_parameters(self):
        """Test initialization with various parameter values."""
        pipe = Pipe(x=800, gap_y=200, gap_height=200, canvas_height=800)
        
        assert pipe.x == 800
        assert pipe.gap_y == 200
        assert pipe.gap_height == 200
        assert pipe.canvas_height == 800


class TestPipeUpdate:
    """Test pipe update method."""
    
    def test_update_moves_pipe_left(self):
        """Test that update moves pipe left by scroll_speed * delta_time."""
        pipe = Pipe(x=400, gap_y=300, gap_height=150, canvas_height=600)
        initial_x = pipe.x
        
        # At 60 FPS, delta_time = 1/60 ≈ 0.0167 seconds
        # scroll_speed = 120 pixels/second
        # Expected movement: 120 * 0.0167 ≈ 2 pixels
        pipe.update(1/60)
        
        assert pipe.x < initial_x
        assert abs(pipe.x - (initial_x - 2)) < 0.1  # Allow small floating point error
    
    def test_update_with_larger_delta_time(self):
        """Test update with larger time delta."""
        pipe = Pipe(x=400, gap_y=300, gap_height=150, canvas_height=600)
        
        # 1 second should move pipe 120 pixels
        pipe.update(1.0)
        
        assert abs(pipe.x - 280) < 0.1
    
    def test_update_multiple_times(self):
        """Test that multiple updates accumulate correctly."""
        pipe = Pipe(x=400, gap_y=300, gap_height=150, canvas_height=600)
        
        # Update 10 times with 1/60 second each
        for _ in range(10):
            pipe.update(1/60)
        
        # Should move approximately 20 pixels (2 pixels per frame * 10 frames)
        assert abs(pipe.x - 380) < 0.5


class TestPipeGetBounds:
    """Test pipe get_bounds method."""
    
    def test_get_bounds_returns_two_rects(self):
        """Test that get_bounds returns tuple of two pygame.Rect objects."""
        pipe = Pipe(x=400, gap_y=300, gap_height=150, canvas_height=600)
        
        bounds = pipe.get_bounds()
        
        assert isinstance(bounds, tuple)
        assert len(bounds) == 2
        assert isinstance(bounds[0], pygame.Rect)
        assert isinstance(bounds[1], pygame.Rect)
    
    def test_get_bounds_top_rect_dimensions(self):
        """Test that top rect has correct dimensions."""
        pipe = Pipe(x=400, gap_y=300, gap_height=150, canvas_height=600)
        
        top_rect, _ = pipe.get_bounds()
        
        assert top_rect.x == 400
        assert top_rect.y == 0
        assert top_rect.width == 60
        # Gap starts at gap_y - gap_height/2 = 300 - 75 = 225
        assert top_rect.height == 225
    
    def test_get_bounds_bottom_rect_dimensions(self):
        """Test that bottom rect has correct dimensions."""
        pipe = Pipe(x=400, gap_y=300, gap_height=150, canvas_height=600)
        
        _, bottom_rect = pipe.get_bounds()
        
        assert bottom_rect.x == 400
        # Gap ends at gap_y + gap_height/2 = 300 + 75 = 375
        assert bottom_rect.y == 375
        assert bottom_rect.width == 60
        # Height from gap end to bottom: 600 - 375 = 225
        assert bottom_rect.height == 225
    
    def test_get_bounds_gap_consistency(self):
        """Test that the gap between top and bottom rects equals gap_height."""
        pipe = Pipe(x=400, gap_y=300, gap_height=150, canvas_height=600)
        
        top_rect, bottom_rect = pipe.get_bounds()
        
        # Gap is the space between top rect bottom and bottom rect top
        gap = bottom_rect.y - (top_rect.y + top_rect.height)
        
        assert gap == 150
    
    def test_get_bounds_with_different_gap_position(self):
        """Test bounds with gap at different vertical position."""
        pipe = Pipe(x=500, gap_y=400, gap_height=150, canvas_height=600)
        
        top_rect, bottom_rect = pipe.get_bounds()
        
        # Gap from 325 to 475
        assert top_rect.height == 325
        assert bottom_rect.y == 475
        assert bottom_rect.height == 125


class TestPipeIsPassed:
    """Test pipe is_passed method."""
    
    def test_is_passed_when_ghost_ahead(self):
        """Test that is_passed returns True when ghost is past the pipe."""
        pipe = Pipe(x=400, gap_y=300, gap_height=150, canvas_height=600)
        
        # Ghost at x=470 is past pipe (400 + 60 = 460)
        assert pipe.is_passed(470) is True
    
    def test_is_passed_when_ghost_behind(self):
        """Test that is_passed returns False when ghost is behind the pipe."""
        pipe = Pipe(x=400, gap_y=300, gap_height=150, canvas_height=600)
        
        # Ghost at x=100 is behind pipe
        assert pipe.is_passed(100) is False
    
    def test_is_passed_when_ghost_at_pipe_edge(self):
        """Test is_passed at exact boundary."""
        pipe = Pipe(x=400, gap_y=300, gap_height=150, canvas_height=600)
        
        # Ghost exactly at pipe right edge (400 + 60 = 460)
        assert pipe.is_passed(460) is False
        
        # Ghost just past pipe right edge
        assert pipe.is_passed(460.1) is True
    
    def test_is_passed_when_ghost_inside_pipe(self):
        """Test that is_passed returns False when ghost is inside pipe."""
        pipe = Pipe(x=400, gap_y=300, gap_height=150, canvas_height=600)
        
        # Ghost at x=430 is inside pipe (between 400 and 460)
        assert pipe.is_passed(430) is False


class TestPipeIsOffScreen:
    """Test pipe is_off_screen method."""
    
    def test_is_off_screen_when_completely_off(self):
        """Test that is_off_screen returns True when pipe is off screen."""
        pipe = Pipe(x=-100, gap_y=300, gap_height=150, canvas_height=600)
        
        assert pipe.is_off_screen() is True
    
    def test_is_off_screen_when_on_screen(self):
        """Test that is_off_screen returns False when pipe is visible."""
        pipe = Pipe(x=400, gap_y=300, gap_height=150, canvas_height=600)
        
        assert pipe.is_off_screen() is False
    
    def test_is_off_screen_at_boundary(self):
        """Test is_off_screen at exact boundary."""
        pipe = Pipe(x=-60, gap_y=300, gap_height=150, canvas_height=600)
        
        # Right edge at x=0, still touching screen
        assert pipe.is_off_screen() is False
        
        # Move slightly more left
        pipe.x = -60.1
        assert pipe.is_off_screen() is True


# Property-Based Tests

@settings(max_examples=100)
@given(
    x=st.floats(min_value=-1000, max_value=2000),
    gap_y=st.floats(min_value=100, max_value=700),
    gap_height=st.floats(min_value=50, max_value=300),
    canvas_height=st.integers(min_value=400, max_value=1000),
    delta_time=st.floats(min_value=0.008, max_value=0.033)
)
def test_property_pipe_moves_left_on_update(x, gap_y, gap_height, canvas_height, delta_time):
    """Property: Updating pipe should always move it left by scroll_speed * delta_time.
    
    **Feature: flappy-kiro, Property 2: Pipe Lifecycle Management**
    **Validates: Requirements 2.3**
    """
    pipe = Pipe(x=x, gap_y=gap_y, gap_height=gap_height, canvas_height=canvas_height)
    initial_x = pipe.x
    
    pipe.update(delta_time)
    
    # Pipe should move left (x decreases)
    assert pipe.x < initial_x
    
    # Movement should equal scroll_speed * delta_time
    expected_movement = 120.0 * delta_time
    assert abs((initial_x - pipe.x) - expected_movement) < 0.001


@settings(max_examples=100)
@given(
    x=st.floats(min_value=0, max_value=1000),
    canvas_height=st.integers(min_value=400, max_value=1000),
    gap_height=st.floats(min_value=50, max_value=300)
)
def test_property_gap_consistency(x, canvas_height, gap_height):
    """Property: Gap between top and bottom pipe sections should always equal gap_height.
    
    **Feature: flappy-kiro, Property 3: Pipe Gap Consistency**
    **Validates: Requirements 2.2, 2.6**
    """
    # Generate valid gap_y that ensures gap fits within canvas
    # gap_y must be at least gap_height/2 from top and gap_height/2 from bottom
    min_gap_y = gap_height / 2
    max_gap_y = canvas_height - gap_height / 2
    
    # Only test if valid configuration is possible
    if min_gap_y >= max_gap_y:
        return
    
    gap_y = min_gap_y + (max_gap_y - min_gap_y) / 2  # Use middle position
    
    pipe = Pipe(x=x, gap_y=gap_y, gap_height=gap_height, canvas_height=canvas_height)
    
    top_rect, bottom_rect = pipe.get_bounds()
    
    # Calculate actual gap
    actual_gap = bottom_rect.y - (top_rect.y + top_rect.height)
    
    # Gap should equal configured gap_height (allow 1 pixel tolerance for pygame.Rect integer rounding)
    assert abs(actual_gap - gap_height) <= 1.0


@settings(max_examples=100)
@given(
    pipe_x=st.floats(min_value=0, max_value=1000),
    ghost_x=st.floats(min_value=0, max_value=1500),
    gap_y=st.floats(min_value=100, max_value=700),
    gap_height=st.floats(min_value=50, max_value=300),
    canvas_height=st.integers(min_value=400, max_value=1000)
)
def test_property_is_passed_correctness(pipe_x, ghost_x, gap_y, gap_height, canvas_height):
    """Property: is_passed should return True iff ghost_x > pipe_x + width.
    
    **Feature: flappy-kiro, Property 6: Score Increment on Pipe Pass**
    **Validates: Requirements 4.1**
    """
    pipe = Pipe(x=pipe_x, gap_y=gap_y, gap_height=gap_height, canvas_height=canvas_height)
    
    result = pipe.is_passed(ghost_x)
    expected = ghost_x > pipe_x + pipe.width
    
    assert result == expected


@settings(max_examples=100)
@given(
    x=st.floats(min_value=-200, max_value=1000),
    gap_y=st.floats(min_value=100, max_value=700),
    gap_height=st.floats(min_value=50, max_value=300),
    canvas_height=st.integers(min_value=400, max_value=1000)
)
def test_property_is_off_screen_correctness(x, gap_y, gap_height, canvas_height):
    """Property: is_off_screen should return True iff x + width < 0.
    
    **Feature: flappy-kiro, Property 2: Pipe Lifecycle Management**
    **Validates: Requirements 2.4**
    """
    pipe = Pipe(x=x, gap_y=gap_y, gap_height=gap_height, canvas_height=canvas_height)
    
    result = pipe.is_off_screen()
    expected = (x + pipe.width) < 0
    
    assert result == expected
