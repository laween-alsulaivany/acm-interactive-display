"""
Pedestrian Class
"""

import config
import random


class Pedestrian:
    def __init__(self, grid_x, speed, cell_size, initial_offset=0.0):
        from game.obstacle import Obstacle
        self.obstacle = Obstacle(0, 0, speed, cell_size, 1, config.OBSTACLE_TYPES["PEDESTRIAN"])
        
        self.grid_x = grid_x
        self.speed = speed
        self.cell_size = cell_size
        self.direction = -1  # Moving downward 
        
        self.type = config.OBSTACLE_TYPES["PEDESTRIAN"]
        
        self.x = float(grid_x * cell_size)
        self.y = -float(cell_size) - initial_offset
        
        self.sprite = self.obstacle._create_sprite()
        self.rect = self.sprite.get_rect()
        self._update_rect()
    
    def _update_rect(self):
        self.rect.centerx = int(self.x + self.cell_size // 2)
        self.rect.centery = int(self.y + self.cell_size // 2)
    
    def update(self, dt):
        # Move vertically down
        self.y += self.speed * dt * 60  # Normalize to 60 FPS
        
        max_y = config.GRID_HEIGHT * self.cell_size
        if self.y > max_y:
            self.grid_x = random.randint(1, config.GRID_WIDTH - 2)
            self.x = float(self.grid_x * self.cell_size)
            
            random_offset = random.uniform(0, self.cell_size * 2)
            self.y = -self.cell_size - random_offset
        
        self._update_rect()
    
    def draw(self, surface):
        surface.blit(self.sprite, self.rect)
    
    def collides_with(self, player):
        dx = self.rect.centerx - player.rect.centerx
        dy = self.rect.centery - player.rect.centery
        distance = (dx * dx + dy * dy) ** 0.5
        
        # Collision radius
        collision_radius = (self.cell_size * config.COLLISION_TOLERANCE) / 2
        
        return distance < collision_radius
