"""
Input Handler
"""

import pygame
import time


class InputHandler:
    def __init__(self):
        self.last_move_time = 0
        self.mode_switch_start = None
        self.move_cooldown = 0.15
        
    def get_movement(self):
        current_time = time.time()
        
        # Check cooldown
        if current_time - self.last_move_time < self.move_cooldown:
            return (0, 0)
        
        keys = pygame.key.get_pressed()
        dx, dy = 0, 0
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx = -1
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx = 1
        elif keys[pygame.K_UP] or keys[pygame.K_w]:
            dy = 1
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dy = -1
        
        # If movement detected, update cooldown
        if dx != 0 or dy != 0:
            self.last_move_time = current_time
        
        return (dx, dy)
    
    def check_mode_switch(self):
        keys = pygame.key.get_pressed()
        current_time = time.time()
        
        if keys[pygame.K_m]:
            # Start timing if just pressed
            if self.mode_switch_start is None:
                self.mode_switch_start = current_time
            # Check if held long enough
            elif current_time - self.mode_switch_start >= 2.0:
                self.mode_switch_start = None
                return True
        else:
            # Reset if released
            self.mode_switch_start = None
        
        return False
    
    def get_mode_switch_progress(self):
        if self.mode_switch_start is None:
            return None
        
        elapsed = time.time() - self.mode_switch_start
        return min(elapsed / 2.0, 1.0)
