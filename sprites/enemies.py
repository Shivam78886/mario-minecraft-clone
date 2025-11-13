import pygame
from settings import *


class Enemy(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self.direction = pygame.math.Vector2(-1, 0)
        self.speed = 1.5
        self.gravity = GRAVITY * 0.6
        self.max_fall = MAX_FALL_SPEED

    def reverse_direction(self):
        self.direction.x *= -1

    def die(self):
        self.kill()

    def apply_gravity(self):
        self.direction.y += self.gravity
        if self.direction.y > self.max_fall:
            self.direction.y = self.max_fall

    def update(self, blocks):
        self.rect.x += self.direction.x * self.speed
        self.handle_horizontal_collisions(blocks)
        self.apply_gravity()
        self.rect.y += self.direction.y
        self.handle_vertical_collisions(blocks)

    def handle_horizontal_collisions(self, blocks):
        hits = pygame.sprite.spritecollide(self, blocks, False)
        for block in hits:
            if self.direction.x > 0:
                self.rect.right = block.rect.left
            else:
                self.rect.left = block.rect.right
            self.reverse_direction()

    def handle_vertical_collisions(self, blocks):
        hits = pygame.sprite.spritecollide(self, blocks, False)
        for block in hits:
            if self.direction.y > 0:
                self.rect.bottom = block.rect.top
                self.direction.y = 0
            elif self.direction.y < 0:
                self.rect.top = block.rect.bottom
                self.direction.y = 0


class Goomba(Enemy):
    def __init__(self, pos):
        super().__init__(pos)
        self.image = pygame.Surface((TILE_SIZE, TILE_SIZE))
        self.image.fill((139, 69, 19))
        self.rect = self.image.get_rect(topleft=pos)
        self.speed = 2
