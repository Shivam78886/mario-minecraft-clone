import pygame
from settings import TILE_SIZE


class GoalPole(pygame.sprite.Sprite):
    def __init__(self, pos, height_tiles=8):
        super().__init__()
        height = TILE_SIZE * max(3, height_tiles)
        width = TILE_SIZE
        self.image = pygame.Surface((width + TILE_SIZE, height), pygame.SRCALPHA)

        pole_width = max(4, width // 6)
        pole_rect = pygame.Rect(width // 2 - pole_width // 2, 0, pole_width, height)
        pygame.draw.rect(self.image, (248, 248, 248), pole_rect)
        pygame.draw.rect(self.image, (180, 180, 180), pole_rect, 2)

        flag_height = TILE_SIZE * 2
        flag_points = [
            (pole_rect.right, TILE_SIZE // 2),
            (pole_rect.right + TILE_SIZE, TILE_SIZE // 2 + flag_height // 2),
            (pole_rect.right, TILE_SIZE // 2 + flag_height)
        ]
        pygame.draw.polygon(self.image, (238, 64, 53), flag_points)
        pygame.draw.lines(self.image, (120, 0, 0), False, flag_points, 2)

        crystal_radius = TILE_SIZE // 4
        pygame.draw.circle(
            self.image,
            (255, 255, 255),
            (pole_rect.centerx, crystal_radius * 2),
            crystal_radius
        )
        pygame.draw.circle(
            self.image,
            (200, 200, 200),
            (pole_rect.centerx, crystal_radius * 2),
            crystal_radius,
            2
        )

        bottom_left = (pos[0], pos[1] + TILE_SIZE)
        self.rect = self.image.get_rect(bottomleft=bottom_left)
