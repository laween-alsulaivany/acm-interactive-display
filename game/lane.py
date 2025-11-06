"""
Lane Manager
"""

import random
import config
from game.obstacle import Obstacle


class Lane:
    def __init__(self, lane_number, cell_size, num_obstacles=3):
        self.lane_number = lane_number
        self.cell_size = cell_size
        self.obstacles = []
        
        # Determines direction 
        self.direction = 1 if lane_number % 2 == 0 else -1
        
        base_speed = config.BASE_OBSTACLE_SPEED
        self.speed = base_speed * (config.SPEED_MULTIPLIER ** (lane_number - 1))
        
        self.obstacle_type = self._get_obstacle_type_for_lane()
        
        self._create_obstacles(num_obstacles)
    
    def _get_obstacle_type_for_lane(self):
        if self.lane_number == config.BIKE_LANE:
            return config.OBSTACLE_TYPES["BIKE"]
        elif self.lane_number == config.GRASS_LANE:
            return config.OBSTACLE_TYPES["MOWER"]
        elif self.lane_number in config.STREET_LANES:
            return config.OBSTACLE_TYPES["CAR"]
        else:
            return config.OBSTACLE_TYPES["CAR"]
    
    def _create_obstacles(self, num_obstacles):
        # Space obstacles evenly across the grid
        spacing = config.GRID_WIDTH / num_obstacles
        
        for i in range(num_obstacles):
            # Position with some randomness
            grid_x = int(i * spacing + random.uniform(0, spacing * 0.3))
            
            obstacle = Obstacle(
                lane=self.lane_number,
                grid_x=grid_x,
                speed=self.speed,
                cell_size=self.cell_size,
                direction=self.direction,
                obstacle_type=self.obstacle_type
            )
            self.obstacles.append(obstacle)
    
    def update(self, dt):
        for obstacle in self.obstacles:
            obstacle.update(dt)
    
    def check_collisions(self, player):
        for obstacle in self.obstacles:
            if obstacle.collides_with(player):
                return True
        return False
    
    def increase_speed(self, multiplier):
        self.speed *= multiplier
        for obstacle in self.obstacles:
            obstacle.speed = self.speed
    
    def draw(self, screen):
        for obstacle in self.obstacles:
            obstacle.draw(screen)
