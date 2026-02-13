"""Renderer class for Flappy Kiro game."""

import pygame
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ghost import Ghost
    from pipe import Pipe


class Renderer:
    """Handles all drawing operations to the Pygame display surface."""
    
    def __init__(self, screen: pygame.Surface):
        """Initialize renderer with display surface.
        
        Args:
            screen: Pygame display surface to draw on
        """
        self.screen = screen
        self.width = screen.get_width()
        self.height = screen.get_height()
        
        # Colors
        self.BACKGROUND_COLOR = (135, 206, 235)  # Light blue
        self.PIPE_COLOR = (76, 175, 80)  # Green
        self.TEXT_COLOR = (255, 255, 255)  # White
        
        # Initialize font
        pygame.font.init()
        self.font = pygame.font.Font(None, 48)
        self.small_font = pygame.font.Font(None, 36)
    
    def clear(self) -> None:
        """Clear the screen with background color."""
        self.screen.fill(self.BACKGROUND_COLOR)
    
    def draw_background(self) -> None:
        """Draw the background (light blue)."""
        self.screen.fill(self.BACKGROUND_COLOR)
    
    def draw_ghost(self, ghost: 'Ghost') -> None:
        """Draw the ghost sprite at its current position with rotation.
        
        Args:
            ghost: Ghost character to draw
        """
        if ghost and ghost.sprite:
            # Apply rotation based on velocity for visual feedback
            if ghost.rotation != 0:
                rotated_sprite = pygame.transform.rotate(ghost.sprite, -ghost.rotation)
                # Adjust position to center rotated sprite
                rect = rotated_sprite.get_rect(center=(int(ghost.x + ghost.width / 2), 
                                                        int(ghost.y + ghost.height / 2)))
                self.screen.blit(rotated_sprite, rect)
            else:
                self.screen.blit(ghost.sprite, (int(ghost.x), int(ghost.y)))
    
    def draw_pipes(self, pipes: list['Pipe']) -> None:
        """Draw all pipe obstacles as green rectangles.
        
        Args:
            pipes: List of pipe obstacles to draw
        """
        for pipe in pipes:
            top_rect, bottom_rect = pipe.get_bounds()
            pygame.draw.rect(self.screen, self.PIPE_COLOR, top_rect)
            pygame.draw.rect(self.screen, self.PIPE_COLOR, bottom_rect)
    
    def draw_score(self, score: int, high_score: int, bot_enabled: bool = False) -> None:
        """Draw score display at bottom of screen.
        
        Args:
            score: Current score
            high_score: High score
            bot_enabled: Whether AI bot is currently enabled
        """
        score_text = f"Score: {score} | High: {high_score}"
        text_surface = self.small_font.render(score_text, True, self.TEXT_COLOR)
        text_rect = text_surface.get_rect(center=(self.width // 2, self.height - 30))
        self.screen.blit(text_surface, text_rect)
        
        # Draw AI bot indicator if enabled
        if bot_enabled:
            bot_text = "[AI BOT ACTIVE]"
            bot_surface = self.small_font.render(bot_text, True, (255, 255, 0))  # Yellow
            bot_rect = bot_surface.get_rect(center=(self.width // 2, 30))
            self.screen.blit(bot_surface, bot_rect)
    
    def draw_start_screen(self) -> None:
        """Draw start screen with instructions."""
        # Title
        title_text = "Flappy Kiro"
        title_surface = self.font.render(title_text, True, self.TEXT_COLOR)
        title_rect = title_surface.get_rect(center=(self.width // 2, self.height // 3))
        self.screen.blit(title_surface, title_rect)
        
        # Instructions
        instruction_text = "Click or Press SPACE to Start"
        instruction_surface = self.small_font.render(instruction_text, True, self.TEXT_COLOR)
        instruction_rect = instruction_surface.get_rect(center=(self.width // 2, self.height // 2))
        self.screen.blit(instruction_surface, instruction_rect)
        
        # AI Bot instruction
        bot_text = "Press 0 to Toggle AI Bot"
        bot_surface = self.small_font.render(bot_text, True, (255, 255, 0))
        bot_rect = bot_surface.get_rect(center=(self.width // 2, self.height // 2 + 50))
        self.screen.blit(bot_surface, bot_rect)
    
    def draw_game_over_screen(self, score: int, high_score: int) -> None:
        """Draw game over screen with final scores.
        
        Args:
            score: Final score
            high_score: High score
        """
        # Game Over text
        game_over_text = "Game Over"
        game_over_surface = self.font.render(game_over_text, True, self.TEXT_COLOR)
        game_over_rect = game_over_surface.get_rect(center=(self.width // 2, self.height // 3))
        self.screen.blit(game_over_surface, game_over_rect)
        
        # Score
        score_text = f"Score: {score}"
        score_surface = self.small_font.render(score_text, True, self.TEXT_COLOR)
        score_rect = score_surface.get_rect(center=(self.width // 2, self.height // 2))
        self.screen.blit(score_surface, score_rect)
        
        # High Score
        high_score_text = f"High Score: {high_score}"
        high_score_surface = self.small_font.render(high_score_text, True, self.TEXT_COLOR)
        high_score_rect = high_score_surface.get_rect(center=(self.width // 2, self.height // 2 + 50))
        self.screen.blit(high_score_surface, high_score_rect)
        
        # Restart instruction
        restart_text = "Click or Press SPACE to Restart"
        restart_surface = self.small_font.render(restart_text, True, self.TEXT_COLOR)
        restart_rect = restart_surface.get_rect(center=(self.width // 2, self.height * 2 // 3))
        self.screen.blit(restart_surface, restart_rect)
