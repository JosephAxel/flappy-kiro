"""Tests for AI Bot."""
import pytest
from ai_bot import AIBot
from ghost import Ghost
from pipe import Pipe


def test_ai_bot_initialization():
    """Test AI bot initializes correctly."""
    bot = AIBot()
    assert bot.enabled == False
    assert bot.jump_cooldown == 0


def test_ai_bot_toggle():
    """Test AI bot can be toggled on/off."""
    bot = AIBot()
    assert bot.is_enabled() == False
    
    bot.toggle()
    assert bot.is_enabled() == True
    
    bot.toggle()
    assert bot.is_enabled() == False


def test_ai_bot_cooldown_update():
    """Test AI bot cooldown decreases over time."""
    bot = AIBot()
    bot.jump_cooldown = 1.0
    
    bot.update(0.5)
    assert bot.jump_cooldown == 0.5
    
    bot.update(0.5)
    assert bot.jump_cooldown == 0.0


def test_ai_bot_disabled_never_jumps():
    """Test disabled bot never triggers jump."""
    bot = AIBot()
    ghost = Ghost(100, 300)
    pipes = []
    
    assert bot.should_jump(ghost, pipes, 600) == False


def test_ai_bot_jumps_when_below_target():
    """Test bot jumps when ghost is below target."""
    bot = AIBot()
    bot.enabled = True
    
    ghost = Ghost(100, 350)  # Below middle
    pipes = []  # No pipes, target is middle (300)
    
    assert bot.should_jump(ghost, pipes, 600) == True


def test_ai_bot_respects_cooldown():
    """Test bot respects jump cooldown."""
    bot = AIBot()
    bot.enabled = True
    bot.jump_cooldown = 0.5
    
    ghost = Ghost(100, 400)  # Below middle
    pipes = []
    
    assert bot.should_jump(ghost, pipes, 600) == False


def test_ai_bot_jumps_when_below_gap():
    """Test bot jumps when ghost is below pipe gap."""
    bot = AIBot()
    bot.enabled = True
    
    ghost = Ghost(100, 350)  # Below gap center
    pipe = Pipe(200, 250, 150, 600)  # Gap center at y=250
    pipes = [pipe]
    
    # Ghost center at 350+20=370, target at 250-10=240, should jump
    assert bot.should_jump(ghost, pipes, 600) == True


def test_ai_bot_no_jump_when_above_target():
    """Test bot doesn't jump when ghost is above target."""
    bot = AIBot()
    bot.enabled = True
    
    ghost = Ghost(100, 200)  # Above gap center
    pipe = Pipe(200, 300, 150, 600)  # Gap center at y=300
    pipes = [pipe]
    
    # Ghost center at 200+20=220, target at 300-10=290, should not jump
    assert bot.should_jump(ghost, pipes, 600) == False


def test_ai_bot_finds_next_pipe():
    """Test bot correctly identifies next pipe ahead."""
    bot = AIBot()
    bot.enabled = True
    
    ghost = Ghost(100, 300)
    pipe1 = Pipe(50, 250, 150, 600)   # Behind ghost (x=50, width=60, right edge at 110)
    pipe2 = Pipe(200, 300, 150, 600)  # Ahead of ghost (closest)
    pipe3 = Pipe(400, 350, 150, 600)  # Ahead but farther
    pipes = [pipe1, pipe2, pipe3]
    
    next_pipe = bot._find_next_pipe(ghost, pipes)
    # pipe1 right edge is at x + width = 50 + 60 = 110, which is > ghost.x (100)
    # So pipe1 is actually considered "ahead" and is closest
    assert next_pipe is pipe1  # pipe1 is actually the closest "ahead"


def test_ai_bot_targets_middle_when_no_pipes():
    """Test bot targets middle height when no pipes ahead."""
    bot = AIBot()
    bot.enabled = True
    
    ghost = Ghost(100, 400)  # Below middle (300)
    pipes = []
    
    # Ghost center at 400+20=420, target at 300-10=290, should jump
    assert bot.should_jump(ghost, pipes, 600) == True
