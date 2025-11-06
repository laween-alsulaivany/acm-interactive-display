"""
Player Character
"""

import pygame
import config


class Player:
    def __init__(self, grid_x, grid_y, cell_size):
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.start_x = grid_x
        self.start_y = grid_y
        self.cell_size = cell_size
        
        # Load if available or create sprite
        self.sprite = self._create_sprite()
        self.rect = self.sprite.get_rect()
        self._update_position()
        
    def _create_sprite(self):
        # Try to load the mascot image
        try:
            sprite = pygame.image.load('assets/images/quibbles.png')
            sprite_size = int(self.cell_size * 0.8)
            sprite = pygame.transform.scale(sprite, (sprite_size, sprite_size))
            return sprite
        except (pygame.error, FileNotFoundError):
            sprite_size = int(self.cell_size * 0.8)
            surface = pygame.Surface((sprite_size, sprite_size), pygame.SRCALPHA)
            
            # Simple penguin shape (black body, white belly)
            center = sprite_size // 2
            # Body (black circle)
            pygame.draw.circle(surface, config.BLACK, (center, center), center - 5)
            # Belly (white oval)
            belly_rect = pygame.Rect(center - 20, center - 10, 40, 50)
            pygame.draw.ellipse(surface, config.WHITE, belly_rect)
            # Eyes
            pygame.draw.circle(surface, config.WHITE, (center - 10, center - 15), 8)
            pygame.draw.circle(surface, config.WHITE, (center + 10, center - 15), 8)
            pygame.draw.circle(surface, config.BLACK, (center - 10, center - 15), 4)
            pygame.draw.circle(surface, config.BLACK, (center + 10, center - 15), 4)
            # Beak (small orange triangle)
            beak_color = (255, 140, 0)
            beak_points = [(center, center - 5), (center - 5, center), (center + 5, center)]
            pygame.draw.polygon(surface, beak_color, beak_points)
            
            return surface
    
    def _update_position(self):
        self.rect.centerx = int(self.grid_x * self.cell_size + self.cell_size // 2)
        inverted_y = (config.GRID_HEIGHT - 1) - self.grid_y
        self.rect.centery = int(inverted_y * self.cell_size + self.cell_size // 2)
    
    def move(self, dx, dy):
        new_x = self.grid_x + dx
        new_y = self.grid_y + dy
        
        # Check boundaries
        if 0 <= new_x < config.GRID_WIDTH and 0 <= new_y < config.GRID_HEIGHT:
            self.grid_x = new_x
            self.grid_y = new_y
            self._update_position()
            return True
        return False
    
    def reset(self):
        self.grid_x = self.start_x
        self.grid_y = self.start_y
        self._update_position()
    
    def at_goal(self):
        return self.grid_y == config.GOAL_ROW
    
    def draw(self, screen):
        screen.blit(self.sprite, self.rect)
    
    def get_grid_pos(self):
        return (self.grid_x, self.grid_y)
