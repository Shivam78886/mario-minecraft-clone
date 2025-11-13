import os
import pygame
from settings import *


def load_image(path, size=None, fallback_color=(255, 0, 0)):
    """Load an image from assets or return a fallback colored surface."""
    if os.path.exists(path):
        img = pygame.image.load(path).convert_alpha()
        if size:
            img = pygame.transform.scale(img, size)
        return img
    surf = pygame.Surface(size or (TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
    surf.fill(fallback_color)
    return surf


PLAYER_PALETTE = {
    '.': None,
    'H': (201, 46, 46),
    'h': (168, 30, 30),
    'S': (252, 206, 162),
    's': (224, 178, 138),
    'M': (120, 72, 42),
    'R': (226, 58, 44),
    'O': (28, 87, 204),
    'o': (20, 64, 150),
    'X': (243, 203, 79),
    'G': (242, 242, 242),
    'B': (70, 44, 32)
}

PLAYER_PATTERNS = {
    'idle': [
        "....HHHH....",
        "...HHHHHH...",
        "..HhHHHHhH..",
        "..HSSSSSSH..",
        ".HSSMMMMSSH.",
        ".HSSSSSSSSH.",
        ".RRRRRRRRR..",
        ".ROOXXOOOR..",
        ".ROOOOOOOR..",
        ".ROOooooOR..",
        ".ROO....OR..",
        ".GO......OG.",
        ".GO......OG.",
        "..BB....BB..",
        "..BB....BB..",
        ".BBB....BBB."
    ],
    'walk1': [
        "....HHHH....",
        "...HHHHHH...",
        "..HhHHHHhH..",
        "..HSSSSSSH..",
        ".HSSMMMMSSH.",
        ".HSSSSSSSSH.",
        ".RRRRRRRRR..",
        ".ROOXXOOOR..",
        ".ROOOOOOOR..",
        ".ROOooooOR..",
        ".ROO....OR..",
        ".GO......OG.",
        ".GO......OG.",
        ".BB....BB...",
        "BB......BB..",
        "B........BB."
    ],
    'walk2': [
        "....HHHH....",
        "...HHHHHH...",
        "..HhHHHHhH..",
        "..HSSSSSSH..",
        ".HSSMMMMSSH.",
        ".HSSSSSSSSH.",
        ".RRRRRRRRR..",
        ".ROOXXOOOR..",
        ".ROOOOOOOR..",
        ".ROOooooOR..",
        ".ROO....OR..",
        ".GO......OG.",
        ".GO......OG.",
        "...BB....BB.",
        "..BB......BB",
        "..BB........"
    ],
    'jump': [
        "....HHHH....",
        "...HHHHHH...",
        "..HhHHHHhH..",
        "..HSSSSSSH..",
        ".HSSMMMMSSH.",
        ".HSSSSSSSSH.",
        "..RRRRRRR...",
        ".GROXXOORG..",
        ".GROOOOOORG.",
        "..ROooooOR..",
        "..ROO..OOR..",
        "...OO..OO...",
        "...OO..OO...",
        "...BB..BB...",
        "...BB..BB...",
        "...BB..BB..."
    ]
}


def generate_player_frame(frame_key, size):
    pattern = PLAYER_PATTERNS.get(frame_key, PLAYER_PATTERNS['idle'])
    rows = len(pattern)
    cols = len(pattern[0])
    base = pygame.Surface((cols, rows), pygame.SRCALPHA)
    for y, row in enumerate(pattern):
        for x, char in enumerate(row):
            color = PLAYER_PALETTE.get(char)
            if color is None:
                continue
            base.fill(color, pygame.Rect(x, y, 1, 1))
    if size:
        base = pygame.transform.scale(base, size)
    return base


def load_or_generate_sprite(path, size, frame_key):
    if os.path.exists(path):
        return load_image(path, size)
    return generate_player_frame(frame_key, size)


class Player(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        # Try loading frames from assets; fall back to colored surfaces
        size = (TILE_SIZE, TILE_SIZE * 2)
        assets_dir = os.path.join('assets', 'sprites')
        self.idle_image = load_or_generate_sprite(os.path.join(assets_dir, 'player_idle.png'), size, 'idle')
        self.walk_images = [
            load_or_generate_sprite(os.path.join(assets_dir, 'player_walk1.png'), size, 'walk1'),
            load_or_generate_sprite(os.path.join(assets_dir, 'player_walk2.png'), size, 'walk2')
        ]
        self.jump_image = load_or_generate_sprite(os.path.join(assets_dir, 'player_jump.png'), size, 'jump')

        self.image = self.idle_image
        self.rect = self.image.get_rect(topleft=pos)

        # Movement variables
        self.direction = pygame.math.Vector2(0, 0)
        # Use configured max speed
        self.speed = PLAYER_MAX_SPEED
        self.gravity = GRAVITY
        self.jump_speed = JUMP_SPEED
        self.on_ground = False
        self.state = IDLE

        # Animation
        self.walk_index = 0
        self.anim_timer = 0.0
        self.anim_speed = 0.12

        # Player meta
        self.is_alive = True

    def jump(self):
        if self.on_ground:
            self.direction.y = self.jump_speed
            self.on_ground = False
            self.state = JUMPING

    def apply_gravity(self):
        self.direction.y += self.gravity
        if self.direction.y > 12:  # Terminal velocity
            self.direction.y = 12

    def get_input(self):
        keys = pygame.key.get_pressed()

        # Horizontal movement
        if keys[pygame.K_LEFT]:
            self.direction.x = -1
            if self.on_ground:
                self.state = WALKING
        elif keys[pygame.K_RIGHT]:
            self.direction.x = 1
            if self.on_ground:
                self.state = WALKING
        else:
            self.direction.x = 0
            if self.on_ground:
                self.state = IDLE

    def handle_collision(self, block):
        # Vertical collisions
        if self.direction.y > 0:
            self.rect.bottom = block.rect.top
            self.direction.y = 0
            self.on_ground = True
            if self.state in (JUMPING, FALLING):
                self.state = IDLE
        elif self.direction.y < 0:
            self.rect.top = block.rect.bottom
            self.direction.y = 0

        # Horizontal collisions
        if self.direction.x > 0:
            self.rect.right = block.rect.left
        elif self.direction.x < 0:
            self.rect.left = block.rect.right

    def handle_enemy_collision(self, enemy):
        # If player is falling onto enemy
        if self.direction.y > 0:
            self.bounce()
            enemy.die()
        else:
            self.take_damage()

    def bounce(self):
        self.direction.y = self.jump_speed * 0.6

    def take_damage(self):
        # Implement damage logic here
        self.is_alive = False

    def update(self, blocks=None):
        # blocks may be passed by Group.update
        self.get_input()
        self.apply_gravity()

        # Horizontal movement and collisions
        dx = int(self.direction.x * self.speed)
        if dx != 0:
            self.rect.x += dx
            if blocks is not None:
                for block in blocks:
                    if self.rect.colliderect(block.rect):
                        if dx > 0:
                            self.rect.right = block.rect.left
                        elif dx < 0:
                            self.rect.left = block.rect.right

        # Vertical movement and collisions
        # Assume not on ground until a collision sets it
        self.on_ground = False
        dy = int(self.direction.y)
        if dy != 0:
            self.rect.y += dy
            if blocks is not None:
                for block in blocks:
                    if self.rect.colliderect(block.rect):
                        if dy > 0:
                            # Land on top of block
                            self.rect.bottom = block.rect.top
                            self.direction.y = 0
                            self.on_ground = True
                            if self.state in (JUMPING, FALLING):
                                self.state = IDLE
                        elif dy < 0:
                            # Hit head on block
                            self.rect.top = block.rect.bottom
                            self.direction.y = 0

        # Update state for falling
        if self.direction.y > 0 and not self.on_ground:
            self.state = FALLING

        # If vertical movement was zero but player is exactly on a block, mark on_ground
        if not self.on_ground and blocks is not None:
            probe = self.rect.copy()
            probe.y += 1
            for block in blocks:
                if probe.colliderect(block.rect):
                    self.on_ground = True
                    if self.state in (JUMPING, FALLING):
                        self.state = IDLE
                    break

        # Simple animation handling
        self.anim_timer += self.anim_speed
        if self.state == WALKING and len(self.walk_images) > 0:
            if self.anim_timer >= 1.0:
                self.walk_index = (self.walk_index + 1) % len(self.walk_images)
                self.anim_timer = 0.0
            self.image = self.walk_images[self.walk_index]
        elif self.state in (JUMPING, FALLING):
            self.image = self.jump_image
        else:
            self.image = self.idle_image
