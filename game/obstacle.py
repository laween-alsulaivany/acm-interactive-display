"""
Obstacle Class
"""

import pygame
import config
import random


class Obstacle:
    def __init__(self, lane, grid_x, speed, cell_size, direction=1, obstacle_type=None):

        self.lane = lane
        self.grid_x = grid_x
        self.speed = speed
        self.cell_size = cell_size
        self.direction = direction
        
        # Select random obstacle type if not provided
        if obstacle_type is None:
            obstacle_type = random.choice(config.OBSTACLE_TYPES)
        self.type = obstacle_type
        
        # Pixel position (float for smooth movement)
        self.x = float(grid_x * cell_size)
        # Inverted Y so lane 0 is at bottom of screen instead of top
        inverted_lane = (config.GRID_HEIGHT - 1) - lane
        self.y = float(inverted_lane * cell_size)
        
        # Create sprites
        self.sprite = self._create_sprite()
        self.rect = self.sprite.get_rect()
        self._update_rect()
    
    def _create_sprite(self):
        sprite_size = int(self.cell_size * 0.7)
        surface = pygame.Surface((sprite_size, sprite_size), pygame.SRCALPHA)
        
        # Draw different sprites based on obstacle type
        if self.type["name"] == "BIKE":
            self._draw_bike(surface, sprite_size)
        elif self.type["name"] == "CAR":
            self._draw_car(surface, sprite_size)
        elif self.type["name"] == "MOWER":
            self._draw_mower(surface, sprite_size)
        elif self.type["name"] == "PEDESTRIAN":
            self._draw_pedestrian(surface, sprite_size)
        
        return surface
    
    def _draw_bike(self, surface, size):
        center = size // 2
        
        # Bike frame (red/maroon)
        frame_color = (180, 30, 30)
        
        # Wheels (black circles with spokes)
        wheel_radius = size // 6
        wheel_y = int(size * 0.65)
        
        # Back wheel
        back_wheel_x = int(size * 0.3)
        pygame.draw.circle(surface, (40, 40, 40), (back_wheel_x, wheel_y), wheel_radius)
        pygame.draw.circle(surface, (200, 200, 200), (back_wheel_x, wheel_y), wheel_radius - 3, 2)
        # Spokes
        for angle in range(0, 360, 45):
            import math
            end_x = back_wheel_x + int(wheel_radius * 0.8 * math.cos(math.radians(angle)))
            end_y = wheel_y + int(wheel_radius * 0.8 * math.sin(math.radians(angle)))
            pygame.draw.line(surface, (100, 100, 100), (back_wheel_x, wheel_y), (end_x, end_y), 1)
        
        # Front wheel
        front_wheel_x = int(size * 0.7)
        pygame.draw.circle(surface, (40, 40, 40), (front_wheel_x, wheel_y), wheel_radius)
        pygame.draw.circle(surface, (200, 200, 200), (front_wheel_x, wheel_y), wheel_radius - 3, 2)
        # Spokes
        for angle in range(0, 360, 45):
            import math
            end_x = front_wheel_x + int(wheel_radius * 0.8 * math.cos(math.radians(angle)))
            end_y = wheel_y + int(wheel_radius * 0.8 * math.sin(math.radians(angle)))
            pygame.draw.line(surface, (100, 100, 100), (front_wheel_x, wheel_y), (end_x, end_y), 1)
        
        # Frame
        seat_x, seat_y = back_wheel_x, int(size * 0.35)
        handle_x, handle_y = front_wheel_x, int(size * 0.4)
        
        # Seat post
        pygame.draw.line(surface, frame_color, (back_wheel_x, wheel_y), (seat_x, seat_y), 4)
        # Top tube
        pygame.draw.line(surface, frame_color, (seat_x, seat_y), (handle_x, handle_y), 4)
        # Down tube
        pygame.draw.line(surface, frame_color, (seat_x, seat_y), (front_wheel_x, wheel_y), 4)
        # Fork
        pygame.draw.line(surface, frame_color, (handle_x, handle_y), (front_wheel_x, wheel_y), 3)
        
        # Seat
        pygame.draw.ellipse(surface, (60, 60, 60), (seat_x - 8, seat_y - 5, 16, 10))
        
        # Handlebars
        pygame.draw.line(surface, (80, 80, 80), (handle_x - 8, handle_y), (handle_x + 8, handle_y), 3)
    
    def _draw_car(self, surface, size):
        center = size // 2
        
        # Car body dimensions
        car_width = int(size * 0.65)
        car_height = int(size * 0.45)
        car_x = center - car_width // 2
        car_y = int(size * 0.35)
        
        # Random car colors (various colors)
        import random
        car_colors = [
            (180, 50, 50),    # Red
            (50, 70, 150),    # Blue
            (60, 60, 60),     # Dark gray
            (200, 200, 200),  # Silver
            config.MAROON,    # MSUM maroon
        ]
        car_color = random.choice(car_colors)
        
        # Car body (rounded rectangle)
        body_rect = pygame.Rect(car_x, car_y, car_width, car_height)
        pygame.draw.rect(surface, car_color, body_rect, border_radius=8)
        pygame.draw.rect(surface, (40, 40, 40), body_rect, width=2, border_radius=8)
        
        # Roof/cabin (smaller rounded rect on top)
        roof_width = int(car_width * 0.6)
        roof_height = int(car_height * 0.5)
        roof_x = center - roof_width // 2
        roof_y = car_y - roof_height + 5
        roof_rect = pygame.Rect(roof_x, roof_y, roof_width, roof_height)
        # Slightly darker shade for roof
        roof_color = tuple(max(0, c - 30) for c in car_color)
        pygame.draw.rect(surface, roof_color, roof_rect, border_radius=8)
        pygame.draw.rect(surface, (40, 40, 40), roof_rect, width=2, border_radius=8)
        
        # Windows (light blue)
        window_color = (150, 200, 230)
        # Front window
        front_window = pygame.Rect(roof_x + 5, roof_y + 5, roof_width // 2 - 7, roof_height - 10)
        pygame.draw.rect(surface, window_color, front_window, border_radius=3)
        # Back window
        back_window = pygame.Rect(roof_x + roof_width // 2 + 2, roof_y + 5, roof_width // 2 - 7, roof_height - 10)
        pygame.draw.rect(surface, window_color, back_window, border_radius=3)
        
        # Wheels (black circles with gray rims)
        wheel_radius = int(car_height * 0.25)
        wheel_y = car_y + car_height
        # Front wheel
        front_wheel_x = car_x + int(car_width * 0.25)
        pygame.draw.circle(surface, (40, 40, 40), (front_wheel_x, wheel_y), wheel_radius)
        pygame.draw.circle(surface, (120, 120, 120), (front_wheel_x, wheel_y), wheel_radius - 2, 2)
        # Back wheel
        back_wheel_x = car_x + int(car_width * 0.75)
        pygame.draw.circle(surface, (40, 40, 40), (back_wheel_x, wheel_y), wheel_radius)
        pygame.draw.circle(surface, (120, 120, 120), (back_wheel_x, wheel_y), wheel_radius - 2, 2)
        
        # Headlights (small yellow circles)
        pygame.draw.circle(surface, (255, 240, 100), (car_x + 5, car_y + car_height // 2), 3)
        # Taillights (small red circles)
        pygame.draw.circle(surface, (255, 50, 50), (car_x + car_width - 5, car_y + car_height // 2), 3)
    
    def _draw_mower(self, surface, size):
        center = size // 2
        
        # Mower body (green and red)
        body_width = int(size * 0.5)
        body_height = int(size * 0.35)
        body_x = center - body_width // 2
        body_y = int(size * 0.4)
        
        # Main body (red)
        pygame.draw.rect(surface, (200, 50, 50), (body_x, body_y, body_width, body_height), border_radius=5)
        pygame.draw.rect(surface, (150, 30, 30), (body_x, body_y, body_width, body_height), width=2, border_radius=5)
        
        # Motor housing on top
        motor_width = int(body_width * 0.6)
        motor_height = int(body_height * 0.5)
        motor_x = center - motor_width // 2
        motor_y = body_y - motor_height + 5
        pygame.draw.rect(surface, (180, 180, 180), (motor_x, motor_y, motor_width, motor_height), border_radius=3)
        
        # Handle
        handle_x = center
        handle_start_y = motor_y
        handle_end_y = motor_y - int(size * 0.25)
        pygame.draw.line(surface, (80, 80, 80), (handle_x, handle_start_y), (handle_x, handle_end_y), 4)
        # Handle grip
        pygame.draw.line(surface, (60, 60, 60), (handle_x - 10, handle_end_y), (handle_x + 10, handle_end_y), 5)
        
        # Wheels (black)
        wheel_radius = 6
        wheel_y = body_y + body_height
        # Front wheels
        pygame.draw.circle(surface, (40, 40, 40), (body_x + 8, wheel_y), wheel_radius)
        pygame.draw.circle(surface, (40, 40, 40), (body_x + body_width - 8, wheel_y), wheel_radius)
        # Back wheels (smaller)
        pygame.draw.circle(surface, (40, 40, 40), (body_x + 8, body_y + 5), 4)
        pygame.draw.circle(surface, (40, 40, 40), (body_x + body_width - 8, body_y + 5), 4)
        
        # Grass catcher bag (green)
        bag_width = int(body_width * 0.4)
        bag_height = int(body_height * 0.6)
        bag_x = body_x + body_width - bag_width - 5
        bag_y = motor_y
        pygame.draw.rect(surface, (100, 150, 100), (bag_x, bag_y, bag_width, bag_height), border_radius=3)
        
        # "MSUM" text on side
        font = pygame.font.Font(None, 14)
        text = font.render("MSUM", True, config.WHITE)
        text_rect = text.get_rect(center=(center, body_y + body_height // 2))
        surface.blit(text, text_rect)
    
    def _draw_pedestrian(self, surface, size):
        center = size // 2
        
        # Body proportions
        head_y = int(size * 0.25)
        body_y = int(size * 0.45)
        
        # Backpack (maroon)
        backpack_width = int(size * 0.4)
        backpack_height = int(size * 0.35)
        backpack_x = center - backpack_width // 2
        backpack_y = body_y
        pygame.draw.rect(surface, config.MAROON, 
                        (backpack_x, backpack_y, backpack_width, backpack_height), 
                        border_radius=5)
        # Backpack straps
        pygame.draw.line(surface, (80, 80, 80), 
                        (backpack_x + 5, backpack_y), (center - 8, body_y - 5), 3)
        pygame.draw.line(surface, (80, 80, 80), 
                        (backpack_x + backpack_width - 5, backpack_y), (center + 8, body_y - 5), 3)
        # Backpack pocket
        pygame.draw.rect(surface, (100, 0, 20), 
                        (backpack_x + 5, backpack_y + 5, backpack_width - 10, backpack_height - 10), 
                        border_radius=3)
        
        # Head (circle)
        head_radius = int(size * 0.12)
        pygame.draw.circle(surface, (255, 220, 177), (center, head_y), head_radius)
        
        # Hair (dark)
        pygame.draw.arc(surface, (60, 40, 30), 
                       (center - head_radius, head_y - head_radius, head_radius * 2, head_radius * 2),
                       3.14, 6.28, 4)
        
        # Eyes
        pygame.draw.circle(surface, (50, 50, 50), (center - 4, head_y), 2)
        pygame.draw.circle(surface, (50, 50, 50), (center + 4, head_y), 2)
        
        # Body (hoodie - gray)
        body_width = int(size * 0.35)
        body_height = int(size * 0.25)
        pygame.draw.rect(surface, (120, 120, 120), 
                        (center - body_width // 2, body_y - 10, body_width, body_height),
                        border_radius=8)
        
        # Arms
        pygame.draw.line(surface, (255, 220, 177), 
                        (center - body_width // 2, body_y), (center - body_width // 2 - 5, body_y + 15), 4)
        pygame.draw.line(surface, (255, 220, 177), 
                        (center + body_width // 2, body_y), (center + body_width // 2 + 5, body_y + 15), 4)
        
        # Legs (jeans - blue)
        leg_y = body_y + body_height - 10
        pygame.draw.line(surface, (50, 70, 120), (center - 6, leg_y), (center - 6, leg_y + 20), 6)
        pygame.draw.line(surface, (50, 70, 120), (center + 6, leg_y), (center + 6, leg_y + 20), 6)
        
        # Shoes
        pygame.draw.ellipse(surface, (40, 40, 40), (center - 12, leg_y + 18, 10, 6))
        pygame.draw.ellipse(surface, (40, 40, 40), (center + 2, leg_y + 18, 10, 6))
    
    ##############
    # DEPRECATED #
    ##############
    # def _draw_coffee(self, surface, size):
    #     center = size // 2
        
    #     # Cup body (to-go cup shape)
    #     cup_width = int(size * 0.5)
    #     cup_height = int(size * 0.6)
    #     cup_x = center - cup_width // 2
    #     cup_y = int(size * 0.25)
        
    #     # Cup (brownish with gradient effect)
    #     cup_color = (139, 90, 43)
    #     # Main cup body (trapezoid shape)
    #     points = [
    #         (cup_x + 5, cup_y),  # Top left
    #         (cup_x + cup_width - 5, cup_y),  # Top right
    #         (cup_x + cup_width, cup_y + cup_height),  # Bottom right
    #         (cup_x, cup_y + cup_height)  # Bottom left
    #     ]
    #     pygame.draw.polygon(surface, cup_color, points)
    #     pygame.draw.polygon(surface, (100, 60, 30), points, 2)
        
    #     # Cup sleeve (maroon band in middle)
    #     sleeve_y = cup_y + cup_height // 3
    #     sleeve_height = cup_height // 3
    #     sleeve_points = [
    #         (cup_x + 7, sleeve_y),
    #         (cup_x + cup_width - 7, sleeve_y),
    #         (cup_x + cup_width - 3, sleeve_y + sleeve_height),
    #         (cup_x + 3, sleeve_y + sleeve_height)
    #     ]
    #     pygame.draw.polygon(surface, config.MAROON, sleeve_points)
        
    #     # "MSUM" text on sleeve
    #     font = pygame.font.Font(None, 16)
    #     text = font.render("MSUM", True, config.WHITE)
    #     text_rect = text.get_rect(center=(center, sleeve_y + sleeve_height // 2))
    #     surface.blit(text, text_rect)
        
    #     # Lid (dome shape)
    #     lid_rect = pygame.Rect(cup_x + 5, cup_y - 8, cup_width - 10, 12)
    #     pygame.draw.ellipse(surface, (220, 220, 220), lid_rect)
    #     pygame.draw.ellipse(surface, (180, 180, 180), lid_rect, 2)
        
    #     # Drinking hole
    #     pygame.draw.ellipse(surface, (80, 80, 80), (center - 3, cup_y - 5, 6, 4))
        
    #     # Steam (wavy lines)
    #     steam_color = (200, 200, 200, 150)
    #     for i in range(3):
    #         start_x = center - 10 + i * 10
    #         pygame.draw.line(surface, steam_color, (start_x, cup_y - 10), (start_x + 3, cup_y - 18), 2)
    

        ##############
    # DEPRECATED #
    ##############
    # def _draw_student(self, surface, size):
    #     center = size // 2
        
    #     # Body proportions
    #     head_y = int(size * 0.25)
    #     body_y = int(size * 0.45)
        
    #     # Backpack (maroon)
    #     backpack_width = int(size * 0.4)
    #     backpack_height = int(size * 0.35)
    #     backpack_x = center - backpack_width // 2
    #     backpack_y = body_y
    #     pygame.draw.rect(surface, config.MAROON, 
    #                     (backpack_x, backpack_y, backpack_width, backpack_height), 
    #                     border_radius=5)
    #     # Backpack straps
    #     pygame.draw.line(surface, (80, 80, 80), 
    #                     (backpack_x + 5, backpack_y), (center - 8, body_y - 5), 3)
    #     pygame.draw.line(surface, (80, 80, 80), 
    #                     (backpack_x + backpack_width - 5, backpack_y), (center + 8, body_y - 5), 3)
    #     # Backpack pocket
    #     pygame.draw.rect(surface, (100, 0, 20), 
    #                     (backpack_x + 5, backpack_y + 5, backpack_width - 10, backpack_height - 10), 
    #                     border_radius=3)
        
    #     # Head (circle)
    #     head_radius = int(size * 0.12)
    #     pygame.draw.circle(surface, (255, 220, 177), (center, head_y), head_radius)
        
    #     # Hair (dark)
    #     pygame.draw.arc(surface, (60, 40, 30), 
    #                    (center - head_radius, head_y - head_radius, head_radius * 2, head_radius * 2),
    #                    3.14, 6.28, 4)
        
    #     # Eyes
    #     pygame.draw.circle(surface, (50, 50, 50), (center - 4, head_y), 2)
    #     pygame.draw.circle(surface, (50, 50, 50), (center + 4, head_y), 2)
        
    #     # Body (hoodie - gray)
    #     body_width = int(size * 0.35)
    #     body_height = int(size * 0.25)
    #     pygame.draw.rect(surface, (120, 120, 120), 
    #                     (center - body_width // 2, body_y - 10, body_width, body_height),
    #                     border_radius=8)
        
    #     # Arms
    #     pygame.draw.line(surface, (255, 220, 177), 
    #                     (center - body_width // 2, body_y), (center - body_width // 2 - 5, body_y + 15), 4)
    #     pygame.draw.line(surface, (255, 220, 177), 
    #                     (center + body_width // 2, body_y), (center + body_width // 2 + 5, body_y + 15), 4)
        
    #     # Legs (jeans - blue)
    #     leg_y = body_y + body_height - 10
    #     pygame.draw.line(surface, (50, 70, 120), (center - 6, leg_y), (center - 6, leg_y + 20), 6)
    #     pygame.draw.line(surface, (50, 70, 120), (center + 6, leg_y), (center + 6, leg_y + 20), 6)
        
    #     # Shoes
    #     pygame.draw.ellipse(surface, (40, 40, 40), (center - 12, leg_y + 18, 10, 6))
    #     pygame.draw.ellipse(surface, (40, 40, 40), (center + 2, leg_y + 18, 10, 6))
    
    ##############
    # DEPRECATED #
    ##############
    # def _draw_books(self, surface, size):
    #     center = size // 2
        
    #     # Stack of 3 books
    #     book_width = int(size * 0.5)
    #     book_height = int(size * 0.15)
        
    #     # Bottom book (thick, blue)
    #     book1_y = int(size * 0.65)
    #     pygame.draw.rect(surface, (50, 70, 120), 
    #                     (center - book_width // 2, book1_y, book_width, book_height),
    #                     border_radius=2)
    #     pygame.draw.rect(surface, (30, 50, 100), 
    #                     (center - book_width // 2, book1_y, book_width, book_height), 2,
    #                     border_radius=2)
    #     # Spine
    #     pygame.draw.line(surface, (30, 50, 100), 
    #                     (center - book_width // 2 + 5, book1_y), 
    #                     (center - book_width // 2 + 5, book1_y + book_height), 2)
        
    #     # Middle book (maroon)
    #     book2_y = book1_y - book_height - 2
    #     pygame.draw.rect(surface, config.MAROON, 
    #                     (center - book_width // 2 + 5, book2_y, book_width - 10, book_height),
    #                     border_radius=2)
    #     pygame.draw.rect(surface, (80, 0, 15), 
    #                     (center - book_width // 2 + 5, book2_y, book_width - 10, book_height), 2,
    #                     border_radius=2)
    #     # "CS" text on book
    #     font = pygame.font.Font(None, 14)
    #     text = font.render("CS", True, config.WHITE)
    #     text_rect = text.get_rect(center=(center, book2_y + book_height // 2))
    #     surface.blit(text, text_rect)
        
    #     # Top book (green, slightly tilted)
    #     book3_y = book2_y - book_height - 2
    #     # Create tilted book surface
    #     book3_surf = pygame.Surface((book_width - 5, book_height), pygame.SRCALPHA)
    #     pygame.draw.rect(book3_surf, (85, 107, 47), (0, 0, book_width - 5, book_height), border_radius=2)
    #     pygame.draw.rect(book3_surf, (65, 87, 37), (0, 0, book_width - 5, book_height), 2, border_radius=2)
    #     # Rotate slightly
    #     import math
    #     rotated = pygame.transform.rotate(book3_surf, 5)
    #     surface.blit(rotated, (center - rotated.get_width() // 2, book3_y))
        
    #     # Pages (white edges)
    #     pygame.draw.line(surface, config.WHITE, 
    #                     (center + book_width // 2, book1_y), 
    #                     (center + book_width // 2, book1_y + book_height), 2)
    
    def _update_rect(self):
        self.rect.centerx = int(self.x + self.cell_size // 2)
        self.rect.centery = int(self.y + self.cell_size // 2)
    
    def update(self, dt):
        # Move horizontally
        self.x += self.speed * self.direction * dt * 60  # Normalize to 60 FPS
        
        # Wrap around screen
        max_x = config.GRID_WIDTH * self.cell_size
        if self.direction > 0 and self.x > max_x:
            self.x = -self.cell_size
        elif self.direction < 0 and self.x < -self.cell_size:
            self.x = max_x
        
        self._update_rect()
    
    def get_grid_x(self):
        return int(self.x / self.cell_size)
    
    def collides_with(self, player):
        # Check if in same lane
        if player.grid_y != self.lane:
            return False
        
        # Use circular collision for better feel
        # Calculates the distance between centers
        dx = self.rect.centerx - player.rect.centerx
        dy = self.rect.centery - player.rect.centery
        distance = (dx * dx + dy * dy) ** 0.5
        
        # Collision radius (smaller than actual sprites)
        collision_radius = (self.cell_size * config.COLLISION_TOLERANCE) / 2
        
        return distance < collision_radius
    
    def draw(self, screen):
        screen.blit(self.sprite, self.rect)
