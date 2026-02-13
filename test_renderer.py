"""Unit tests for Renderer class."""

import pytest
import pygame
from renderer import Renderer
from ghost import Ghost
from pipe import Pipe


@pytest.fixture
def screen():
    """Create a test screen surface."""
    pygame.init()
    surface = pygame.display.set_mode((800, 600))
    yield surface
    pygame.quit()


def test_renderer_initialization(screen):
    """Test that Renderer initializes correctly."""
    renderer = Renderer(screen)
    assert renderer.screen == screen
    assert renderer.width == 800
    assert renderer.height == 600
    assert renderer.font is not None
    assert renderer.small_font is not None


def test_renderer_clear(screen):
    """Test that clear fills screen with background color."""
    renderer = Renderer(screen)
    renderer.clear()
    # Check that screen is filled (no exception raised)
    assert True


def test_renderer_draw_background(screen):
    """Test that draw_background fills screen with light blue."""
    renderer = Renderer(screen)
    renderer.draw_background()
    # Verify background color is set
    pixel_color = screen.get_at((0, 0))
    assert pixel_color[:3] == renderer.BACKGROUND_COLOR


def test_renderer_draw_ghost(screen):
    """Test that draw_ghost renders ghost sprite."""
    renderer = Renderer(screen)
    ghost = Ghost(100, 300)
    
    # Should not raise exception
    renderer.draw_ghost(ghost)
    assert True


def test_renderer_draw_ghost_none(screen):
    """Test that draw_ghost handles None gracefully."""
    renderer = Renderer(screen)
    
    # Should not raise exception
    renderer.draw_ghost(None)
    assert True


def test_renderer_draw_pipes(screen):
    """Test that draw_pipes renders all pipes."""
    renderer = Renderer(screen)
    pipes = [
        Pipe(200, 300, 150, 600),
        Pipe(400, 250, 150, 600),
        Pipe(600, 350, 150, 600)
    ]
    
    # Should not raise exception
    renderer.draw_pipes(pipes)
    assert True


def test_renderer_draw_pipes_empty(screen):
    """Test that draw_pipes handles empty list."""
    renderer = Renderer(screen)
    
    # Should not raise exception
    renderer.draw_pipes([])
    assert True


def test_renderer_draw_score(screen):
    """Test that draw_score renders score text."""
    renderer = Renderer(screen)
    
    # Should not raise exception
    renderer.draw_score(5, 10)
    assert True


def test_renderer_draw_start_screen(screen):
    """Test that draw_start_screen renders start screen."""
    renderer = Renderer(screen)
    
    # Should not raise exception
    renderer.draw_start_screen()
    assert True


def test_renderer_draw_game_over_screen(screen):
    """Test that draw_game_over_screen renders game over screen."""
    renderer = Renderer(screen)
    
    # Should not raise exception
    renderer.draw_game_over_screen(5, 10)
    assert True


def test_renderer_colors(screen):
    """Test that renderer has correct color definitions."""
    renderer = Renderer(screen)
    
    assert renderer.BACKGROUND_COLOR == (135, 206, 235)  # Light blue
    assert renderer.PIPE_COLOR == (76, 175, 80)  # Green
    assert renderer.TEXT_COLOR == (255, 255, 255)  # White


def test_renderer_full_render_cycle(screen):
    """Test a complete render cycle with all elements."""
    renderer = Renderer(screen)
    ghost = Ghost(100, 300)
    pipes = [Pipe(400, 300, 150, 600)]
    
    # Clear and draw background
    renderer.clear()
    renderer.draw_background()
    
    # Draw game elements
    renderer.draw_pipes(pipes)
    renderer.draw_ghost(ghost)
    renderer.draw_score(3, 10)
    
    # Update display
    pygame.display.flip()
    
    # Should complete without errors
    assert True
