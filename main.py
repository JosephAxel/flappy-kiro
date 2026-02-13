"""
Flappy Kiro - Main entry point
A retro endless scroller game built with Pygame
"""
import sys
import logging
import pygame
from game_engine import GameEngine


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('flappy_kiro_debug.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def check_pygame_support() -> bool:
    """Check if Pygame is properly initialized.
    
    Returns:
        True if Pygame is supported, False otherwise
    """
    try:
        pygame.init()
        if not pygame.get_init():
            return False
        
        # Check for display support
        pygame.display.set_mode((1, 1))
        pygame.quit()
        return True
    except Exception as e:
        logger.error(f"Pygame initialization failed: {e}")
        return False


def main():
    """Main entry point for Flappy Kiro game."""
    logger.info("Starting Flappy Kiro...")
    
    # Check Pygame support
    if not check_pygame_support():
        print("=" * 60)
        print("ERROR: Pygame is not properly installed or supported")
        print("=" * 60)
        print("\nPlease ensure Pygame is installed:")
        print("  pip install pygame")
        print("\nOr visit: https://www.pygame.org/wiki/GettingStarted")
        print("=" * 60)
        sys.exit(1)
    
    try:
        # Create and initialize game engine
        engine = GameEngine(800, 600)
        engine.init()
        
        logger.info("Game initialized successfully")
        logger.info("Controls: Click mouse or press SPACE/UP ARROW to jump")
        
        # Run game loop
        engine.run()
        
    except KeyboardInterrupt:
        logger.info("Game interrupted by user")
        pygame.quit()
        sys.exit(0)
    
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        print("=" * 60)
        print("FATAL ERROR: An unexpected error occurred")
        print("=" * 60)
        print(f"\nError: {e}")
        print("\nPlease check the log for more details.")
        print("=" * 60)
        pygame.quit()
        sys.exit(1)


if __name__ == "__main__":
    main()
