"""
ACM Interactive Display
"""

import pygame
import sys
import config
from game.game_manager import GameManager


def main():
    pygame.init()
    
    # Get display info for auto-detection
    display_info = pygame.display.Info()
    screen_width = display_info.current_w
    screen_height = display_info.current_h
    
    print(f"Detected display: {screen_width}x{screen_height}")
    
    # Create screen
    if config.FULLSCREEN:
        screen = pygame.display.set_mode((screen_width, screen_height), pygame.FULLSCREEN)
    else:
        screen_width, screen_height = 1280, 720
        screen = pygame.display.set_mode((screen_width, screen_height))
    
    pygame.display.set_caption(config.WINDOW_TITLE)
    
    game = GameManager(screen_width, screen_height)
    
    clock = pygame.time.Clock()
    
    running = True
    while running:
        dt = clock.tick(config.TARGET_FPS) / 1000.0
        
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_F11:
                    # Toggle fullscreen (for development)
                    pygame.display.toggle_fullscreen()
        
        # Game logic
        game.handle_input()
        game.update(dt)
        
        # Rendering
        game.draw(screen)
        pygame.display.flip()
    
    # Cleanup
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
