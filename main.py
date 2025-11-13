#!/usr/bin/env /Users/shivamgorbade/Desktop/Try/.venv/bin/python
import os
import pygame
import sys
from settings import *
from game import Game

import logging
import traceback

# Setup logging
os.makedirs('logs', exist_ok=True)
logging.basicConfig(
    filename=os.path.join('logs', 'game.log'),
    level=logging.DEBUG,
    format='%(asctime)s %(levelname)s: %(message)s'
)
logging.getLogger().addHandler(logging.StreamHandler(sys.stdout))

# Global exception hook to log unhandled exceptions
def log_exception(exc_type, exc_value, exc_tb):
    logging.error('Uncaught exception:', exc_info=(exc_type, exc_value, exc_tb))

sys.excepthook = log_exception

# Initialize Pygame
pygame.init()
try:
    pygame.mixer.init()
except Exception as e:
    logging.warning('Mixer init failed: %s', e)

# Set up the display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Super Mario Clone")

# Create game clock
clock = pygame.time.Clock()

# Create game instance
game = Game()
print('DEBUG: Game instance created')

# Game loop
def main_loop():
    print('DEBUG: entering main loop')
    while True:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            game.handle_input(event)
        
        # Update game state
        game.update()
        
        # Draw everything
        screen.fill(SKY_BLUE)
        game.draw(screen)
        pygame.display.flip()
        
        # Maintain 60 FPS
        clock.tick(60)


if __name__ == '__main__':
    main_loop()
