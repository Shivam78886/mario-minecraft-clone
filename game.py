import math
import os
import struct
import wave
import pygame
from settings import *
from sprites.player import Player
from levels import Level


def ensure_theme_music():
    music_path = os.path.join('assets', 'sounds', 'theme.wav')
    if os.path.exists(music_path):
        return music_path

    os.makedirs(os.path.dirname(music_path), exist_ok=True)
    sample_rate = 22050
    amplitude = 18000
    melody = [
        (262, 0.2), (330, 0.2), (392, 0.2), (523, 0.3),
        (494, 0.15), (392, 0.2), (330, 0.2), (392, 0.35),
        (330, 0.2), (262, 0.25), (330, 0.2), (440, 0.2),
        (392, 0.35), (294, 0.2), (330, 0.2), (262, 0.3)
    ]

    frames = bytearray()
    for freq, duration in melody:
        total_samples = int(duration * sample_rate)
        for i in range(total_samples):
            sample = amplitude * math.sin(2 * math.pi * freq * (i / sample_rate))
            frames.extend(struct.pack('<h', int(sample)))
        # Small silence between notes
        pause_samples = int(sample_rate * 0.02)
        frames.extend(struct.pack('<h', 0) * pause_samples)

    with wave.open(music_path, 'w') as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(frames)

    return music_path


class Game:
    def __init__(self):
        self.state = PLAYING
        self.current_level = 1
        self.camera_offset = pygame.math.Vector2(0, 0)
        try:
            self.font = pygame.font.SysFont('Futura', 22)
        except Exception:
            # Fallback if system fonts are not available (headless/test env)
            try:
                self.font = pygame.font.Font(None, 22)
            except Exception:
                # Last resort: create a small dummy object with a render method
                class DummyFont:
                    def render(self, *args, **kwargs):
                        return pygame.Surface((0, 0))
                self.font = DummyFont()
        self.music_started = False
        self.setup_sprite_groups()
        self.load_level(self.current_level)
        self.start_music()
    def setup_sprite_groups(self):
        self.players = pygame.sprite.Group()
        self.items = pygame.sprite.Group()
        self.goal_group = pygame.sprite.Group()
        self.coins = pygame.sprite.Group()
        self.score = 0

    def load_level(self, level_number):
        self.level = Level(level_number)
        self.current_level = self.level.level_num
        self.setup_sprite_groups()
        self.decorations = self.level.decorations
        self.blocks = self.level.blocks
        self.enemies = self.level.enemies
        # Level may provide an initial coin group
        self.coins = getattr(self.level, 'coins', pygame.sprite.Group())
        self.goal_group = self.level.goal_group
        self.camera_offset.update(0, 0)
        self.state = PLAYING

        self.player = Player(self.level.player_pos)
        self.players.add(self.player)

    def start_music(self):
        if self.music_started:
            return
        music_path = ensure_theme_music()
        try:
            pygame.mixer.music.load(music_path)
            pygame.mixer.music.set_volume(0.35)
            pygame.mixer.music.play(-1)
            self.music_started = True
        except pygame.error:
            self.music_started = False

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP):
                if self.state == PLAYING:
                    self.player.jump()
            if event.key == pygame.K_r and self.state == GAME_OVER:
                self.reset_level()
            if event.key == pygame.K_n:
                self.advance_level()

    def update(self):
        if self.state != PLAYING:
            return

        # Update sprites (Player.update accepts blocks as optional param)
        self.players.update(self.blocks)
        self.enemies.update(self.blocks)

        # coin collection
        if hasattr(self, 'coins') and self.coins:
            coin_hits = pygame.sprite.spritecollide(self.player, self.coins, True)
            if coin_hits:
                self.score += len(coin_hits) * 100

        self.update_camera()
        self.handle_player_enemy_collisions()
        self.check_goal_reached()
        self.handle_bounds()

    def handle_player_enemy_collisions(self):
        hits = pygame.sprite.spritecollide(self.player, self.enemies, False)
        for enemy in hits:
            self.player.handle_enemy_collision(enemy)
            if not self.player.is_alive:
                self.state = GAME_OVER

    def handle_bounds(self):
        if self.player.rect.top > SCREEN_HEIGHT + TILE_SIZE:
            self.state = GAME_OVER
        if self.state == GAME_OVER:
            return

    def advance_level(self):
        max_level = max(Level.BLUEPRINTS.keys())
        next_level = self.current_level + 1
        if next_level > max_level:
            next_level = 1
        self.load_level(next_level)

    def reset_level(self):
        self.load_level(self.current_level)
        self.state = PLAYING

    def update_camera(self):
        target_x = self.player.rect.centerx - SCREEN_WIDTH // 2
        max_offset = max(0, self.level.world_width - SCREEN_WIDTH)
        self.camera_offset.x = max(0, min(target_x, max_offset))

    def draw(self, screen):
        self.draw_background(screen)
        self.draw_decorations(screen)
        self.draw_group(screen, self.blocks)
        if hasattr(self, 'coins'):
            self.draw_group(screen, self.coins)
        self.draw_group(screen, self.goal_group)
        self.draw_group(screen, self.enemies)
        self.draw_group(screen, self.players)
        self.draw_ui(screen)

    def draw_background(self, screen):
        screen.fill(SKY_BLUE)
        horizon_rect = pygame.Rect(0, SCREEN_HEIGHT - TILE_SIZE * 4, SCREEN_WIDTH, TILE_SIZE * 4)
        pygame.draw.rect(screen, HORIZON_BLUE, horizon_rect)

    def draw_decorations(self, screen):
        for sprite in self.decorations:
            offset_rect = sprite.rect.move(-self.camera_offset.x * sprite.parallax, 0)
            screen.blit(sprite.image, offset_rect)

    def draw_group(self, screen, group):
        for sprite in group:
            offset_rect = sprite.rect.move(-self.camera_offset.x, 0)
            screen.blit(sprite.image, offset_rect)

    def check_goal_reached(self):
        if self.state != PLAYING:
            return
        if pygame.sprite.spritecollideany(self.player, self.goal_group):
            self.advance_level()
        elif self.level.reached_goal(self.player.rect):
            self.advance_level()

    def draw_ui(self, screen):
        level_text = self.font.render(f"World {self.current_level}", True, WHITE)
        screen.blit(level_text, (16, 12))
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        screen.blit(score_text, (SCREEN_WIDTH - score_text.get_width() - 16, 12))
        if self.state == GAME_OVER:
            prompt = self.font.render("Game Over - Press R to Retry", True, WHITE)
            screen.blit(prompt, (SCREEN_WIDTH // 2 - prompt.get_width() // 2, SCREEN_HEIGHT // 3))
