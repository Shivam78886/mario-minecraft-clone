import logging
import time
import os

from game import Game

os.makedirs('logs', exist_ok=True)
import pygame

# Initialize pygame subsystems needed for Game (display, font, mixer)
try:
    pygame.init()
    # create a minimal display so key/get_pressed and fonts work
    pygame.display.set_mode((1, 1))
    pygame.font.init()
except Exception as e:
    print('Warning: pygame initialization in smoke_test failed:', e)

logging.basicConfig(
    filename=os.path.join('logs', 'smoke_test.log'),
    level=logging.DEBUG,
    format='%(asctime)s %(levelname)s: %(message)s'
)
logger = logging.getLogger()
logger.addHandler(logging.StreamHandler())

def run_smoke(frames=120):
    logger.info('Starting smoke test')
    try:
        g = Game()
        for i in range(frames):
            g.update()
            # emulate a minimal tick
            time.sleep(0.01)
        logger.info('Smoke test completed successfully')
    except Exception as e:
        logger.exception('Smoke test failed')

if __name__ == '__main__':
    run_smoke()
