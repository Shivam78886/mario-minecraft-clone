import pygame
from settings import *


class Player(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self.image = self.build_sprite()
        self.rect = self.image.get_rect(topleft=pos)

        self.velocity = pygame.math.Vector2(0, 0)
        self.acceleration = pygame.math.Vector2(0, 0)
        self.on_ground = False
        self.state = IDLE
        self.facing_right = True
        self.is_alive = True

    def jump(self):
        if self.on_ground:
            self.velocity.y = JUMP_SPEED
            self.on_ground = False
            self.state = JUMPING

    def get_input(self):
        keys = pygame.key.get_pressed()
        self.acceleration.x = 0

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.acceleration.x = -PLAYER_ACCELERATION
            self.facing_right = False
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.acceleration.x = PLAYER_ACCELERATION
            self.facing_right = True

    def apply_horizontal_physics(self):
        if self.on_ground:
            self.velocity.x *= PLAYER_FRICTION
        else:
            self.velocity.x *= PLAYER_AIR_FRICTION

        if self.acceleration.x != 0:
            accel = self.acceleration.x
            if not self.on_ground:
                accel *= PLAYER_AIR_ACCELERATION / PLAYER_ACCELERATION
            self.velocity.x += accel

        if abs(self.velocity.x) < 0.05:
            self.velocity.x = 0
        self.velocity.x = max(-PLAYER_MAX_SPEED, min(self.velocity.x, PLAYER_MAX_SPEED))

    def apply_gravity(self):
        self.velocity.y += GRAVITY
        if self.velocity.y > MAX_FALL_SPEED:
            self.velocity.y = MAX_FALL_SPEED

    def bounce(self):
        self.velocity.y = JUMP_SPEED * 0.6

    def take_damage(self):
        self.is_alive = False
        self.state = FALLING

    def handle_horizontal_collisions(self, blocks):
        hits = pygame.sprite.spritecollide(self, blocks, False)
        for block in hits:
            if self.velocity.x > 0:
                self.rect.right = block.rect.left
            elif self.velocity.x < 0:
                self.rect.left = block.rect.right
            self.velocity.x = 0

    def handle_vertical_collisions(self, blocks):
        hits = pygame.sprite.spritecollide(self, blocks, False)
        self.on_ground = False
        for block in hits:
            if self.velocity.y > 0:
                self.rect.bottom = block.rect.top
                self.velocity.y = 0
                self.on_ground = True
                self.state = IDLE if self.acceleration.x == 0 else WALKING
            elif self.velocity.y < 0:
                self.rect.top = block.rect.bottom
                self.velocity.y = 0
        if self.velocity.y > 1 and not self.on_ground:
            self.state = FALLING

    def handle_enemy_collision(self, enemy):
        if self.velocity.y > 0:
            self.bounce()
            enemy.die()
        else:
            self.take_damage()

    def update(self, blocks):
        self.get_input()
        self.apply_horizontal_physics()
        self.rect.x += self.velocity.x
        self.handle_horizontal_collisions(blocks)

        self.apply_gravity()
        self.rect.y += self.velocity.y
        self.handle_vertical_collisions(blocks)

    def build_sprite(self):
        surface = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
        surface.fill((0, 0, 0, 0))
        pixel = TILE_SIZE // 4

        # Boots
        pygame.draw.rect(surface, (66, 40, 24), (0, TILE_SIZE - pixel, TILE_SIZE, pixel))

        # Overalls
        pygame.draw.rect(surface, (24, 87, 204), (pixel // 2, pixel * 2, TILE_SIZE - pixel, pixel * 2))
        pygame.draw.rect(surface, (24, 87, 204), (pixel, pixel * 3, TILE_SIZE - pixel * 2, pixel))

        # Shirt sleeves
        pygame.draw.rect(surface, (233, 59, 48), (0, pixel * 2, pixel, pixel))
        pygame.draw.rect(surface, (233, 59, 48), (TILE_SIZE - pixel, pixel * 2, pixel, pixel))

        # Torso
        pygame.draw.rect(surface, (233, 59, 48), (pixel, pixel * 2, TILE_SIZE - pixel * 2, pixel))

        # Head
        head_color = (252, 206, 162)
        pygame.draw.rect(surface, head_color, (pixel, 0, TILE_SIZE - pixel * 2, pixel * 2))

        # Hair / hat brim
        pygame.draw.rect(surface, (150, 52, 46), (pixel, 0, TILE_SIZE - pixel * 2, pixel // 2))
        pygame.draw.rect(surface, (178, 34, 34), (pixel // 2, pixel // 2, TILE_SIZE - pixel, pixel // 2))

        # Eyes
        eye_color = (0, 0, 0)
        pygame.draw.rect(surface, eye_color, (pixel + 2, pixel, pixel // 2, pixel // 2))
        pygame.draw.rect(surface, eye_color, (TILE_SIZE - pixel - pixel // 2 - 2, pixel, pixel // 2, pixel // 2))

        return surface
