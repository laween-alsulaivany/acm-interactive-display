"""
Game Manager
"""

import pygame
import time
import random
import config
from game.player import Player
from game.lane import Lane
from game.pedestrian import Pedestrian
from game.background import Background
from utils.input_handler import InputHandler


class GameManager:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # Calculates cell size to fit screen
        self.cell_size = min(
            screen_width // config.GRID_WIDTH,
            screen_height // config.GRID_HEIGHT
        )
        
        # Calculates actual play area (centered)
        self.play_width = config.GRID_WIDTH * self.cell_size
        self.play_height = config.GRID_HEIGHT * self.cell_size
        self.offset_x = (screen_width - self.play_width) // 2
        self.offset_y = (screen_height - self.play_height) // 2
        
        # Game state
        self.state = "playing"  # playing, won, or died
        self.win_time = None
        self.death_time = None
        self.death_message = ""
        self.game_start_time = time.time()
        
        # Initialize background
        self.background = Background(self.cell_size, self.play_width, self.play_height)
        
        # Initialize player
        start_x = config.GRID_WIDTH // 2
        start_y = config.PLAYER_START_ROW
        self.player = Player(start_x, start_y, self.cell_size)
        
        # Initialize lanes with obstacles
        self.lanes = []
        # Bike lane, grass lane, and street lanes
        for lane_num in [config.BIKE_LANE, config.GRASS_LANE] + config.STREET_LANES:
            lane = Lane(lane_num, self.cell_size, config.OBSTACLES_PER_LANE)
            self.lanes.append(lane)
        
        # Initialize pedestrians (crossing vertically with random spacing)
        self.pedestrians = []
        pedestrian_speed = config.BASE_OBSTACLE_SPEED * 1.5
        
        # Create pedestrians at random X positions with random Y offsets
        for i in range(config.PEDESTRIANS_COUNT):
            # Random X position across the grid
            grid_x = random.randint(1, config.GRID_WIDTH - 2)
            # Random initial Y offset so they don't appear together
            initial_offset = random.uniform(0, config.GRID_HEIGHT * self.cell_size)
            pedestrian = Pedestrian(grid_x, pedestrian_speed, self.cell_size, initial_offset)
            self.pedestrians.append(pedestrian)
        
        # Input handler
        self.input_handler = InputHandler()
        
        # Font for UI
        pygame.font.init()
        self.font_large = pygame.font.Font(None, config.FONT_SIZE_LARGE)
        self.font_medium = pygame.font.Font(None, config.FONT_SIZE_MEDIUM)
        self.font_small = pygame.font.Font(None, config.FONT_SIZE_SMALL)
        
    def handle_input(self):
        """Handle player input"""
        if self.state == "playing":
            dx, dy = self.input_handler.get_movement()
            if dx != 0 or dy != 0:
                self.player.move(dx, dy)
        
        # Check mode switch (not implemented yet)
        if self.input_handler.check_mode_switch():
            print("Mode switch triggered (not implemented)")
    
    def update(self, dt):
        """
        Update game state
        
        Args:
            dt: Delta time in seconds
        """
        if self.state == "playing":
            # Update obstacles
            for lane in self.lanes:
                lane.update(dt)
            
            # Update pedestrians
            for pedestrian in self.pedestrians:
                pedestrian.update(dt)
            
            # Only check collisions if player is NOT in the safe starting zone
            if self.player.grid_y != config.PLAYER_START_ROW:
                # Check collisions with lane obstacles
                for lane in self.lanes:
                    if lane.check_collisions(self.player):
                        # Player died! Choose message based on obstacle type
                        self.state = "died"
                        self.death_time = time.time()
                        
                        # Get context-aware death message based on obstacle type
                        if lane.obstacle_type == config.OBSTACLE_TYPES["BIKE"]:
                            self.death_message = random.choice(config.DEATH_MESSAGES_BIKE)
                        elif lane.obstacle_type == config.OBSTACLE_TYPES["CAR"]:
                            self.death_message = random.choice(config.DEATH_MESSAGES_CAR)
                        elif lane.obstacle_type == config.OBSTACLE_TYPES["MOWER"]:
                            self.death_message = random.choice(config.DEATH_MESSAGES_MOWER)
                        else:
                            self.death_message = "Quibbles got squished!"
                        break
                
                # Check collisions with pedestrians
                if self.state == "playing":  # Only check if not already dead
                    for pedestrian in self.pedestrians:
                        if pedestrian.collides_with(self.player):
                            # Player died!
                            self.state = "died"
                            self.death_time = time.time()
                            self.death_message = random.choice(config.DEATH_MESSAGES_PEDESTRIAN)
                            break
            
            # Check win condition
            if self.player.at_goal():
                self.state = "won"
                self.win_time = time.time()
        
        elif self.state == "died":
            # Show death message briefly, then reset
            if self.death_time and time.time() - self.death_time > config.DEATH_MESSAGE_DURATION:
                self.player.reset()
                self.state = "playing"
                self.death_time = None
        
        elif self.state == "won":
            # Auto-reset after display time
            if self.win_time and time.time() - self.win_time > config.WIN_DISPLAY_TIME:
                self.reset_game()
    
    def reset_game(self):
        self.state = "playing"
        self.win_time = None
        self.death_time = None
        self.death_message = ""
        self.game_start_time = time.time()
        self.player.reset()
        
        # Reset lanes
        self.lanes.clear()
        for lane_num in [config.BIKE_LANE, config.GRASS_LANE] + config.STREET_LANES:
            lane = Lane(lane_num, self.cell_size, config.OBSTACLES_PER_LANE)
            self.lanes.append(lane)
        
        # Reset pedestrians (with new random positions)
        self.pedestrians.clear()
        pedestrian_speed = config.BASE_OBSTACLE_SPEED * 1.5
        
        # Create pedestrians at random X positions with random Y offsets
        for i in range(config.PEDESTRIANS_COUNT):
            # Random X position across the grid
            grid_x = random.randint(1, config.GRID_WIDTH - 2)
            # Random initial Y offset so they don't appear together
            initial_offset = random.uniform(0, config.GRID_HEIGHT * self.cell_size)
            pedestrian = Pedestrian(grid_x, pedestrian_speed, self.cell_size, initial_offset)
            self.pedestrians.append(pedestrian)
    
    def draw(self, screen):
        """
        Draw game
        
        Args:
            screen: Pygame screen surface
        """
        # Fill background
        screen.fill(config.BG_COLOR)
        
        # Create play area surface
        play_surface = pygame.Surface((self.play_width, self.play_height))
        
        # Draw background (campus street)
        self.background.draw(play_surface, 0, 0)
        
        # Draw grid lines (optional)
        if config.SHOW_GRID_LINES:
            self._draw_grid_lines(play_surface)
        
        # Draw obstacles
        for lane in self.lanes:
            lane.draw(play_surface)
        
        # Draw pedestrians
        for pedestrian in self.pedestrians:
            pedestrian.draw(play_surface)
        
        # Draw player
        self.player.draw(play_surface)
        
        # Blit play area to screen (centered)
        screen.blit(play_surface, (self.offset_x, self.offset_y))
        
        # Draw UI
        self._draw_ui(screen)
        
        # Draw win message
        if self.state == "won":
            self._draw_win_message(screen)
        
        # Draw death message
        if self.state == "died":
            self._draw_death_message(screen)
    
    def _draw_grid_lines(self, surface):
        for x in range(config.GRID_WIDTH + 1):
            pygame.draw.line(
                surface, (100, 100, 100),
                (x * self.cell_size, 0),
                (x * self.cell_size, self.play_height), 1
            )
        
        for y in range(config.GRID_HEIGHT + 1):
            pygame.draw.line(
                surface, (100, 100, 100),
                (0, y * self.cell_size),
                (self.play_width, y * self.cell_size), 1
            )
    
    def _draw_ui(self, screen):
        # Title
        title = self.font_medium.render("ACM Interactive Display", True, config.WHITE)
        screen.blit(title, (20, 20))
        
        # Controls hint
        controls = self.font_small.render("Arrow Keys / WASD to Move", True, config.GRAY)
        screen.blit(controls, (120, self.screen_height - 40))
        
        # Mode switch progress indicator
        progress = self.input_handler.get_mode_switch_progress()
        if progress is not None:
            bar_width = 200
            bar_height = 20
            bar_x = self.screen_width - bar_width - 20
            bar_y = 60
            
            # Background
            pygame.draw.rect(screen, config.GRAY, 
                           (bar_x, bar_y, bar_width, bar_height))
            # Progress
            pygame.draw.rect(screen, config.MAROON,
                           (bar_x, bar_y, int(bar_width * progress), bar_height))
            # Border
            pygame.draw.rect(screen, config.WHITE,
                           (bar_x, bar_y, bar_width, bar_height), 2)
            
            text = self.font_small.render("Hold M for Mode Switch", True, config.WHITE)
            screen.blit(text, (bar_x, bar_y - 25))
    
    def _draw_win_message(self, screen):
        # Semi-transparent overlay
        overlay = pygame.Surface((self.screen_width, self.screen_height))
        overlay.set_alpha(200)
        overlay.fill(config.BLACK)
        screen.blit(overlay, (0, 0))
        
        # Win message
        text = self.font_large.render(config.WIN_MESSAGE, True, config.MAROON)
        text_rect = text.get_rect(center=(self.screen_width // 2, self.screen_height // 2))
        
        # Background for text
        bg_rect = text_rect.inflate(40, 40)
        pygame.draw.rect(screen, config.WHITE, bg_rect, border_radius=10)
        pygame.draw.rect(screen, config.MAROON, bg_rect, width=4, border_radius=10)
        
        screen.blit(text, text_rect)
        
        # Subtitle (uncomment in the future)
        # subtitle = self.font_medium.render("Great job!", True, config.WHITE)
        # subtitle_rect = subtitle.get_rect(center=(self.screen_width // 2, self.screen_height // 2 + 60))
        # screen.blit(subtitle, subtitle_rect)
    
    def _draw_death_message(self, screen):
        if self.death_time:
            elapsed = time.time() - self.death_time
            # Fade out effect over the duration
            progress = elapsed / config.DEATH_MESSAGE_DURATION
            
            # Semi-transparent red overlay that fades out
            overlay = pygame.Surface((self.screen_width, self.screen_height))
            overlay_alpha = int(128 * (1 - progress))  # Fade from 128 to 0
            overlay.set_alpha(overlay_alpha)
            overlay.fill(config.MAROON)
            screen.blit(overlay, (0, 0))
            
            # Message 
            text = self.font_large.render(self.death_message, True, config.WHITE)
            text_rect = text.get_rect(center=(self.screen_width // 2, self.screen_height // 2))
            
            # Background for text
            bg_rect = text_rect.inflate(60, 60)
            
            # Shadow
            shadow_rect = bg_rect.copy()
            shadow_rect.move_ip(4, 4)
            pygame.draw.rect(screen, config.BLACK, shadow_rect, border_radius=15)
            
            # Main background
            pygame.draw.rect(screen, config.MAROON, bg_rect, border_radius=15)
            pygame.draw.rect(screen, config.WHITE, bg_rect, width=4, border_radius=15)
            
            screen.blit(text, text_rect)
