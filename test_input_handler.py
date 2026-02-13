"""Unit tests for InputHandler class."""
import pytest
import pygame
from input_handler import InputHandler


@pytest.fixture(scope="module")
def pygame_init():
    """Initialize pygame for testing."""
    pygame.init()
    yield
    pygame.quit()


@pytest.fixture
def jump_callback():
    """Create a mock jump callback that tracks calls."""
    class JumpTracker:
        def __init__(self):
            self.call_count = 0
        
        def __call__(self):
            self.call_count += 1
    
    return JumpTracker()


@pytest.fixture
def input_handler(jump_callback):
    """Create an InputHandler instance for testing."""
    return InputHandler(jump_callback)


def test_input_handler_initialization(input_handler, jump_callback):
    """Test InputHandler initializes with correct callback."""
    assert input_handler.on_jump == jump_callback
    assert input_handler.key_pressed == {}


def test_handle_quit_event(pygame_init, input_handler):
    """Test that QUIT event returns False."""
    quit_event = pygame.event.Event(pygame.QUIT)
    result = input_handler.handle_events([quit_event])
    assert result is False


def test_handle_mouse_click(pygame_init, input_handler, jump_callback):
    """Test that mouse click triggers jump callback."""
    click_event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, {"button": 1})
    result = input_handler.handle_events([click_event])
    
    assert result is True
    assert jump_callback.call_count == 1


def test_handle_spacebar_press(pygame_init, input_handler, jump_callback):
    """Test that spacebar press triggers jump callback."""
    key_event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_SPACE})
    result = input_handler.handle_events([key_event])
    
    assert result is True
    assert jump_callback.call_count == 1


def test_handle_up_arrow_press(pygame_init, input_handler, jump_callback):
    """Test that up arrow press triggers jump callback."""
    key_event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_UP})
    result = input_handler.handle_events([key_event])
    
    assert result is True
    assert jump_callback.call_count == 1


def test_key_repeat_prevention(pygame_init, input_handler, jump_callback):
    """Test that sustained key press only triggers one jump."""
    # First key down - should trigger jump
    key_down = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_SPACE})
    input_handler.handle_events([key_down])
    assert jump_callback.call_count == 1
    
    # Second key down without key up - should NOT trigger jump
    key_down2 = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_SPACE})
    input_handler.handle_events([key_down2])
    assert jump_callback.call_count == 1  # Still 1, not 2


def test_key_up_resets_state(pygame_init, input_handler, jump_callback):
    """Test that key up allows another jump."""
    # First key down
    key_down = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_SPACE})
    input_handler.handle_events([key_down])
    assert jump_callback.call_count == 1
    
    # Key up
    key_up = pygame.event.Event(pygame.KEYUP, {"key": pygame.K_SPACE})
    input_handler.handle_events([key_up])
    
    # Second key down - should trigger jump again
    key_down2 = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_SPACE})
    input_handler.handle_events([key_down2])
    assert jump_callback.call_count == 2


def test_multiple_keys_tracked_independently(pygame_init, input_handler, jump_callback):
    """Test that spacebar and up arrow are tracked independently."""
    # Press spacebar
    space_down = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_SPACE})
    input_handler.handle_events([space_down])
    assert jump_callback.call_count == 1
    
    # Press up arrow (spacebar still held)
    up_down = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_UP})
    input_handler.handle_events([up_down])
    assert jump_callback.call_count == 2
    
    # Press spacebar again (should not trigger - still held)
    space_down2 = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_SPACE})
    input_handler.handle_events([space_down2])
    assert jump_callback.call_count == 2


def test_non_jump_keys_ignored(pygame_init, input_handler, jump_callback):
    """Test that non-jump keys don't trigger jump callback."""
    # Press 'A' key
    key_event = pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_a})
    result = input_handler.handle_events([key_event])
    
    assert result is True
    assert jump_callback.call_count == 0


def test_multiple_events_in_one_call(pygame_init, input_handler, jump_callback):
    """Test handling multiple events in a single call."""
    events = [
        pygame.event.Event(pygame.MOUSEBUTTONDOWN, {"button": 1}),
        pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_SPACE}),
    ]
    result = input_handler.handle_events(events)
    
    assert result is True
    assert jump_callback.call_count == 2


def test_empty_event_list(pygame_init, input_handler, jump_callback):
    """Test handling empty event list."""
    result = input_handler.handle_events([])
    
    assert result is True
    assert jump_callback.call_count == 0
