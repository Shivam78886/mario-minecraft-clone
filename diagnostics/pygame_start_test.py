import pygame
import time

print('TEST: Starting pygame init test')
try:
    pygame.init()
    print('TEST: pygame.init() ok')
    try:
        pygame.mixer.init()
        print('TEST: mixer.init() ok')
    except Exception as e:
        print('TEST: mixer.init() failed:', e)

    screen = pygame.display.set_mode((640, 480))
    pygame.display.set_caption('Pygame startup test')
    print('TEST: display created')

    start = time.time()
    while time.time() - start < 3.0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print('TEST: quit event received')
                pygame.quit()
                raise SystemExit(0)
        # fill and flip to ensure the window updates
        screen.fill((50, 120, 200))
        pygame.display.flip()
        time.sleep(0.01)

    pygame.quit()
    print('TEST: pygame quit normally')
except Exception as ex:
    print('TEST: exception during startup test:', ex)
    try:
        pygame.quit()
    except Exception:
        pass
