game = Game()
#!/usr/bin/env /Users/shivamgorbade/Desktop/Try/.venv/bin/python
import pygame
import sys
from settings import *
from game import Game

# Initialize Pygame
pygame.init()
try:
    pygame.mixer.init()
except Exception:
    # If audio subsystem fails to initialize, continue without sound
    pass

# Set up the display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Super Mario Clone")

# Create game clock
clock = pygame.time.Clock()

# Create game instance


# Game loop
def main_loop():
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
