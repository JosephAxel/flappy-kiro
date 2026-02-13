"""Unit tests for Ghost class."""
import pytest
import pygame
from ghost import Ghost


@pytest.fixture(scope="module")
def pygame_init():
    """Initialize pygame for testing."""
    pygame.init()
    yield
    pygame.quit()


@pytest.fixture
def ghost(pygame_init):
    """Create a ghost instance for testing."""
    return Ghost(100, 300, "assets/ghosty.png")


def test_ghost_initialization(ghost):
    """Test ghost initializes with correct position and properties."""
    assert ghost.x == 100
    assert ghost.y == 300
    assert ghost.velocity_y == 0.0
    assert ghost.rotation == 0.0
    assert ghost.sprite is not None
    assert ghost.width > 0
    assert ghost.height > 0


def test_ghost_jump(ghost):
    """Test ghost jump sets velocity to jump constant."""
    ghost.jump()
    assert ghost.velocity_y == Ghost.JUMP_VELOCITY


def test_ghost_update_applies_gravity(ghost):
    """Test ghost update applies gravity to velocity."""
    initial_velocity = ghost.velocity_y
    ghost.update(1.0)
    assert ghost.velocity_y == initial_velocity + Ghost.GRAVITY


def test_ghost_update_updates_position(ghost):
    """Test ghost update changes position based on velocity."""
    ghost.velocity_y = 5.0
    initial_y = ghost.y
    ghost.update(1.0)
    # Velocity is updated first (5.0 + 0.5 = 5.5), then position is updated
    assert ghost.y == initial_y + 5.5
    assert ghost.velocity_y == 5.5


def test_ghost_terminal_velocity(ghost):
    """Test ghost velocity is clamped to terminal velocity."""
    ghost.velocity_y = 15.0  # Above terminal velocity
    ghost.update(1.0)
    assert ghost.velocity_y == Ghost.TERMINAL_VELOCITY


def test_ghost_reset(ghost):
    """Test ghost reset restores initial state."""
    ghost.y = 500
    ghost.velocity_y = 10.0
    ghost.rotation = 20.0
    
    ghost.reset()
    
    assert ghost.x == 100
    assert ghost.y == 300
    assert ghost.velocity_y == 0.0
    assert ghost.rotation == 0.0


def test_ghost_get_bounds(ghost):
    """Test ghost get_bounds returns correct pygame.Rect."""
    bounds = ghost.get_bounds()
    assert isinstance(bounds, pygame.Rect)
    assert bounds.x == int(ghost.x)
    assert bounds.y == int(ghost.y)
    assert bounds.width == ghost.width
    assert bounds.height == ghost.height


def test_ghost_rotation_updates(ghost):
    """Test ghost rotation updates based on velocity."""
    ghost.velocity_y = 5.0
    ghost.update(1.0)
    assert ghost.rotation > 0  # Positive velocity = downward rotation
    
    ghost.velocity_y = -5.0
    ghost.update(1.0)
    assert ghost.rotation < 0  # Negative velocity = upward rotation


def test_ghost_sprite_fallback():
    """Test ghost creates fallback sprite if image fails to load."""
    pygame.init()
    ghost = Ghost(100, 300, "nonexistent.png")
    assert ghost.sprite is not None
    assert ghost.width == 40
    assert ghost.height == 40
    pygame.quit()
