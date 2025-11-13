import pygame
from settings import *


PIXEL_STEP = max(2, TILE_SIZE // 8)


def create_checker_surface(width, height, primary, secondary, step=PIXEL_STEP):
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    for y in range(0, height, step):
        for x in range(0, width, step):
            color = primary if (x // step + y // step) % 2 == 0 else secondary
            surface.fill(color, pygame.Rect(x, y, step, step))
    return surface


def create_grass_surface(width, height):
    dirt = create_checker_surface(width, height, (124, 82, 45), (99, 64, 34))
    surface = dirt
    grass_height = PIXEL_STEP * 2
    pygame.draw.rect(surface, (72, 160, 72), (0, 0, width, grass_height))
    for blade_x in range(0, width, PIXEL_STEP):
        blade_height = grass_height + (blade_x // PIXEL_STEP % 3)
        pygame.draw.rect(surface, (96, 200, 96), (blade_x, 0, PIXEL_STEP // 2 or 1, blade_height))
    pygame.draw.line(surface, (36, 105, 36), (0, grass_height), (width, grass_height), 2)
    return surface


def create_brick_surface(width, height):
    surface = create_checker_surface(width, height, (193, 115, 71), (168, 97, 58))
    mortar = (120, 78, 48)
    row_height = PIXEL_STEP * 2
    for y in range(row_height, height, row_height):
        pygame.draw.line(surface, mortar, (0, y), (width, y), 2)
    for y in range(0, height, row_height):
        offset = 0 if (y // row_height) % 2 == 0 else PIXEL_STEP * 2
        for x in range(offset, width, PIXEL_STEP * 4):
            pygame.draw.line(surface, mortar, (x, y), (x, min(height, y + row_height)), 2)
    return surface


def create_question_surface(width, height):
    base = create_checker_surface(width, height, (240, 195, 48), (214, 170, 32))
    pygame.draw.rect(base, (255, 233, 138), base.get_rect(), 2)
    q_width = PIXEL_STEP * 2
    q_x = width // 2 - q_width
    q_y = height // 3
    pygame.draw.rect(base, (92, 64, 32), (q_x, q_y, q_width * 2, PIXEL_STEP))
    pygame.draw.rect(base, (92, 64, 32), (q_x + q_width * 2, q_y + PIXEL_STEP, PIXEL_STEP, PIXEL_STEP))
    pygame.draw.rect(base, (92, 64, 32), (q_x + q_width * 2, q_y + PIXEL_STEP * 2, PIXEL_STEP, PIXEL_STEP))
    pygame.draw.rect(base, (92, 64, 32), (q_x + q_width, q_y + PIXEL_STEP * 2, PIXEL_STEP, PIXEL_STEP))
    pygame.draw.rect(base, (92, 64, 32), (width // 2 - PIXEL_STEP // 2, height - PIXEL_STEP * 2, PIXEL_STEP, PIXEL_STEP))
    return base


def create_pipe_surface(width, height):
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    for x in range(width):
        ratio = x / max(1, width - 1)
        color = (
            int(42 + ratio * 50),
            int(110 + ratio * 70),
            int(60 + ratio * 40)
        )
        pygame.draw.line(surface, color, (x, 0), (x, height))
    pygame.draw.rect(surface, (78, 190, 110), (0, 0, width, PIXEL_STEP * 2))
    pygame.draw.rect(surface, (180, 255, 200, 90), (PIXEL_STEP, PIXEL_STEP, width - PIXEL_STEP * 2, PIXEL_STEP))
    pygame.draw.rect(surface, (24, 66, 38), surface.get_rect(), 2)
    return surface


def create_cloud_surface(width, height):
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    block = PIXEL_STEP * 2
    for y in range(0, height, block):
        for x in range(0, width, block):
            color = CLOUD_WHITE if (x // block + y // block) % 2 == 0 else (235, 235, 235)
            pygame.draw.rect(surface, color, (x, y, block, block))
    pygame.draw.rect(surface, CLOUD_OUTLINE, surface.get_rect(), 2)
    return surface


class Block(pygame.sprite.Sprite):
    def __init__(self, pos, size, color=BRICK_BROWN):
        super().__init__()
        if isinstance(size, (int, float)):
            width = height = int(size)
        else:
            width, height = size
        self.image = pygame.Surface((width, height), pygame.SRCALPHA)
        self.image.fill(color)
        self.rect = self.image.get_rect(topleft=pos)


class Brick(Block):
    def __init__(self, pos):
        super().__init__(pos, TILE_SIZE, BRICK_BROWN)
        self.image = create_brick_surface(self.rect.width, self.rect.height)
        self.breakable = True


class QuestionBlock(Block):
    def __init__(self, pos):
        super().__init__(pos, TILE_SIZE, (240, 195, 48))
        self.image = create_question_surface(self.rect.width, self.rect.height)
        self.has_item = True


class Ground(Block):
    def __init__(self, pos):
        super().__init__(pos, TILE_SIZE, GROUND_BROWN)
        self.image = create_grass_surface(self.rect.width, self.rect.height)


class Wall(Block):
    def __init__(self, pos, height_tiles=3):
        super().__init__(
            pos,
            (TILE_SIZE, TILE_SIZE * height_tiles),
            BRICK_BROWN
        )
        self.image = create_brick_surface(self.rect.width, self.rect.height)


class Pipe(Block):
    def __init__(self, pos, height_tiles=3, width_tiles=2):
        super().__init__(
            pos,
            (TILE_SIZE * width_tiles, TILE_SIZE * height_tiles),
            PIPE_GREEN
        )
        self.image = create_pipe_surface(self.rect.width, self.rect.height)


class Cloud(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        width = TILE_SIZE * 3
        height = TILE_SIZE * 2
        self.image = create_cloud_surface(width, height)
        self.rect = self.image.get_rect(topleft=pos)
        self.parallax = 0.55
