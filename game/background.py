"""
Background Renderer
"""

import pygame
import config
import random


class Background:
    def __init__(self, cell_size, play_width, play_height):

        self.cell_size = cell_size
        self.play_width = play_width
        self.play_height = play_height
        
        # Creates the background surface
        self.surface = pygame.Surface((play_width, play_height))
        self._render_background()
    
    def _render_background(self):
        # layout: safe zone, bike lane, grass, street x3, bus stop
        
        for row in range(config.GRID_HEIGHT):
            # Inverts the row for screen rendering
            screen_row = (config.GRID_HEIGHT - 1) - row
            y = screen_row * self.cell_size
            
            # Row 0 (bottom): Safe zone (sidewalk)
            if row == 0:
                self._draw_safe_zone(y)
            
            # Row 1: Bike lane
            elif row == 1:
                self._draw_bike_lane(y)
            
            # Row 2: Grass strip with lawn mower
            elif row == 2:
                self._draw_grass(y)
            
            # Rows 3-5: Street 
            elif row in [3, 4, 5]:
                self._draw_street(y, row)
            
            # Row 6 (top): Bus stop area
            elif row == 6:
                self._draw_bus_stop_area(y)
    
    
    def _draw_safe_zone(self, y):
        # Light gray sidewalk
        sidewalk_color = (180, 180, 180)
        
        rect = pygame.Rect(0, y, self.play_width, self.cell_size)
        pygame.draw.rect(self.surface, sidewalk_color, rect)
        
        # Sidewalk texture
        random.seed(10)
        for _ in range(60):
            x = random.randint(0, self.play_width)
            sw_y = random.randint(y, y + self.cell_size)
            shade = random.randint(-15, 15)
            dot_color = (180 + shade, 180 + shade, 180 + shade)
            pygame.draw.circle(self.surface, dot_color, (x, sw_y), 1)
        
        # Sidewalk panels
        for i in range(0, self.play_width, 80):
            pygame.draw.line(self.surface, (150, 150, 150), (i, y), (i, y + self.cell_size), 2)
        
        # "START" text
        font = pygame.font.Font(None, 40)
        text = font.render("START", True, config.MAROON)
        text_rect = text.get_rect(center=(self.play_width // 2, y + self.cell_size // 2))
        # Shadow
        shadow = font.render("START", True, (100, 100, 100))
        self.surface.blit(shadow, (text_rect.x + 2, text_rect.y + 2))
        self.surface.blit(text, text_rect)
    
    def _draw_bike_lane(self, y):
        # Reddish-brown pavement
        base_color = (139, 90, 70)
        
        # Fill base
        rect = pygame.Rect(0, y, self.play_width, self.cell_size)
        pygame.draw.rect(self.surface, base_color, rect)
        
        # Adds a subtle texture (random dots for pavement)
        random.seed(42)  # makes it consistent
        for _ in range(80):
            x = random.randint(0, self.play_width)
            dot_y = random.randint(y, y + self.cell_size)
            color_variation = random.randint(-10, 10)
            dot_color = (
                max(0, min(255, base_color[0] + color_variation)),
                max(0, min(255, base_color[1] + color_variation)),
                max(0, min(255, base_color[2] + color_variation))
            )
            pygame.draw.circle(self.surface, dot_color, (x, dot_y), 2)
        
        # Bike lane edge lines (white)
        pygame.draw.line(self.surface, (255, 255, 255), (0, y), (self.play_width, y), 2)
        pygame.draw.line(self.surface, (255, 255, 255), (0, y + self.cell_size - 1), 
                        (self.play_width, y + self.cell_size - 1), 2)
        
        # Draw bike lane markings (white dashed line in middle)
        for x in range(0, self.play_width, 50):
            line_y = y + self.cell_size // 2
            pygame.draw.line(self.surface, (255, 255, 255), 
                           (x, line_y), (x + 25, line_y), 3)
        
        # Bike icon (white)
        icon_x = self.play_width - 80
        icon_y = y + self.cell_size // 2
        # Simple bike icon
        pygame.draw.circle(self.surface, (255, 255, 255), (icon_x - 10, icon_y + 5), 6, 2)
        pygame.draw.circle(self.surface, (255, 255, 255), (icon_x + 10, icon_y + 5), 6, 2)
        pygame.draw.line(self.surface, (255, 255, 255), (icon_x - 10, icon_y + 5), (icon_x, icon_y - 5), 2)
        pygame.draw.line(self.surface, (255, 255, 255), (icon_x, icon_y - 5), (icon_x + 10, icon_y + 5), 2)
    
    def _draw_grass(self, y):
        # Base green
        base_green = (60, 120, 60)
        
        # Fill base
        rect = pygame.Rect(0, y, self.play_width, self.cell_size)
        pygame.draw.rect(self.surface, base_green, rect)
        
        # Add grass texture (vertical lines and dots)
        random.seed(y)  # Different seed per row for variety
        for _ in range(150):
            x = random.randint(0, self.play_width)
            grass_y = random.randint(y, y + self.cell_size)
            
            # Random shade of green
            shade = random.randint(-25, 35)
            grass_color = (
                max(0, min(255, base_green[0] + shade)),
                max(0, min(255, base_green[1] + shade)),
                max(0, min(255, base_green[2] + shade))
            )
            
            # Small grass blades (vertical lines)
            if random.random() > 0.3:
                blade_height = random.randint(2, 5)
                pygame.draw.line(self.surface, grass_color,
                               (x, grass_y), (x, grass_y - blade_height), 1)
            else:
                pygame.draw.circle(self.surface, grass_color, (x, grass_y), 1)
        
        # Add small flowers/details randomly
        random.seed(y + 100)
        for _ in range(5):
            flower_x = random.randint(20, self.play_width - 20)
            flower_y = random.randint(y + 10, y + self.cell_size - 10)
            # Small yellow flowers
            pygame.draw.circle(self.surface, (255, 220, 100), (flower_x, flower_y), 3)
            pygame.draw.circle(self.surface, (255, 200, 50), (flower_x, flower_y), 2)
    
    def _draw_street(self, y, row):
        # Dark gray asphalt
        asphalt_color = (70, 70, 70)
        
        # Fill base
        rect = pygame.Rect(0, y, self.play_width, self.cell_size)
        pygame.draw.rect(self.surface, asphalt_color, rect)
        
        # Add asphalt texture (small dots and cracks)
        random.seed(row + 50)
        for _ in range(120):
            x = random.randint(0, self.play_width)
            dot_y = random.randint(y, y + self.cell_size)
            shade = random.randint(-15, 15)
            dot_color = (
                max(0, min(255, asphalt_color[0] + shade)),
                max(0, min(255, asphalt_color[1] + shade)),
                max(0, min(255, asphalt_color[2] + shade))
            )
            pygame.draw.circle(self.surface, dot_color, (x, dot_y), 1)
        
        # Add road cracks
        random.seed(row + 200)
        for _ in range(3):
            crack_x = random.randint(50, self.play_width - 50)
            crack_start_y = random.randint(y + 10, y + self.cell_size - 30)
            crack_length = random.randint(15, 40)
            pygame.draw.line(self.surface, (50, 50, 50),
                           (crack_x, crack_start_y), 
                           (crack_x + random.randint(-10, 10), crack_start_y + crack_length), 2)
        
        # Draw lane markings (yellow dashed lines)
        # Middle lane is row 4, not row 3 (Do NOT confuse!!)
        if row == 4: 
            for x in range(0, self.play_width, 70):
                line_y = y + self.cell_size // 2
                pygame.draw.line(self.surface, (255, 220, 100),
                               (x, line_y), (x + 35, line_y), 4)
        
        # Street edges 
        pygame.draw.line(self.surface, (50, 50, 50),
                        (0, y), (self.play_width, y), 3)
    
    def _draw_bus_stop_area(self, y):
        # Grass background
        base_green = (60, 120, 60)
        rect = pygame.Rect(0, y, self.play_width, self.cell_size)
        pygame.draw.rect(self.surface, base_green, rect)
        
        # Add grass texture
        random.seed(500)
        for _ in range(150):
            x = random.randint(0, self.play_width)
            grass_y = random.randint(y, y + self.cell_size)
            shade = random.randint(-25, 35)
            grass_color = (
                max(0, min(255, base_green[0] + shade)),
                max(0, min(255, base_green[1] + shade)),
                max(0, min(255, base_green[2] + shade))
            )
            if random.random() > 0.3:
                blade_height = random.randint(2, 5)
                pygame.draw.line(self.surface, grass_color,
                               (x, grass_y), (x, grass_y - blade_height), 1)
            else:
                pygame.draw.circle(self.surface, grass_color, (x, grass_y), 1)
        
        # Sidewalk strip at top
        sidewalk_y = y + 10
        sidewalk_rect = pygame.Rect(0, sidewalk_y, self.play_width, 35)
        pygame.draw.rect(self.surface, (180, 180, 180), sidewalk_rect)
        
        # Sidewalk texture
        random.seed(600)
        for _ in range(40):
            x = random.randint(0, self.play_width)
            sw_y = random.randint(sidewalk_y, sidewalk_y + 35)
            shade = random.randint(-10, 10)
            dot_color = (180 + shade, 180 + shade, 180 + shade)
            pygame.draw.circle(self.surface, dot_color, (x, sw_y), 1)
        
        # Sidewalk cracks
        random.seed(700)
        for i in range(0, self.play_width, 120):
            crack_x = i + random.randint(-15, 15)
            pygame.draw.line(self.surface, (150, 150, 150),
                           (crack_x, sidewalk_y), 
                           (crack_x + random.randint(-5, 5), sidewalk_y + 35), 2)
        
        # Bus stop bench (left side)
        bench_x = self.play_width - 480
        bench_y = y + 125
        # Bench seat
        pygame.draw.rect(self.surface, (139, 90, 43), (bench_x, bench_y, 60, 10), border_radius=3)
        # Bench back
        pygame.draw.rect(self.surface, (139, 90, 43), (bench_x, bench_y - 15, 60, 12), border_radius=3)
        # Bench legs
        pygame.draw.rect(self.surface, (100, 70, 30), (bench_x + 5, bench_y, 6, 12))
        pygame.draw.rect(self.surface, (100, 70, 30), (bench_x + 49, bench_y, 6, 12))
        
        # Bus stop sign 
        sign_x = self.play_width - 350
        sign_y = (y + self.cell_size // 2) + 10
        
        # Pole (metallic gray)
        pole_rect = pygame.Rect(sign_x - 4, sign_y - 25, 8, 50)
        pygame.draw.rect(self.surface, (120, 120, 120), pole_rect, border_radius=2)
        pygame.draw.rect(self.surface, (100, 100, 100), pole_rect, width=1, border_radius=2)
        
        # Sign background 
        sign_rect = pygame.Rect(sign_x - 110, sign_y - 42, 220, 42)
        pygame.draw.rect(self.surface, config.MAROON, sign_rect, border_radius=5)
        pygame.draw.rect(self.surface, config.WHITE, sign_rect, width=3, border_radius=5)
        
        # "DRAGON EXPRESS" text 
        font = pygame.font.Font(None, 22)
        text = font.render("DRAGON EXPRESS STOP", True, config.WHITE)
        text_rect = text.get_rect(center=(sign_x, sign_y - 21))
        self.surface.blit(text, text_rect)
        
    
    def draw(self, screen, offset_x, offset_y):
        screen.blit(self.surface, (offset_x, offset_y))
