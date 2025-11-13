import pygame
from settings import *
from sprites.blocks import Block, Brick, QuestionBlock, Ground, Pipe, Wall, Cloud
from sprites.enemies import Goomba, Coin
from sprites.goal import GoalPole


class Level:
    BLUEPRINTS = {
        1: {
            "width_tiles": 150,
            "ground_y": 18,
            "player_start": (2, 14),
            "platforms": [
                {"start": (12, 12), "length": 4, "type": "brick"},
                {"start": (28, 10), "length": 5, "type": "brick"},
                {"start": (63, 11), "length": 5, "type": "brick"},
                {"start": (100, 9), "length": 6, "type": "brick"}
            ],
            "question_blocks": [(14, 11), (15, 11), (32, 9), (64, 10), (65, 10)],
            "bricks": [(20, 13), (21, 13), (22, 13), (72, 12), (73, 12), (110, 10)],
            "pipes": [
                {"tile_pos": (20, 14), "height": 4},
                {"tile_pos": (36, 13), "height": 5},
                {"tile_pos": (50, 14), "height": 4},
                {"tile_pos": (84, 14), "height": 4}
            ],
            "walls": [
                {"tile_pos": (130, 12), "height": 6},
                {"tile_pos": (133, 12), "height": 6}
            ],
            "stairs": [
                {"base": (90, 17), "height": 4, "direction": "right"},
                {"base": (105, 17), "height": 3, "direction": "left"}
            ],
            "clouds": [(6, 4), (18, 3), (30, 5), (42, 3), (55, 4), (70, 5), (95, 4), (120, 3), (140, 5)],
            "cloud_offset": 5,
            "enemies": [
                {"tile_pos": (14, 17), "type": "goomba"},
                {"tile_pos": (25, 17), "type": "goomba"},
                {"tile_pos": (40, 17), "type": "goomba"},
                {"tile_pos": (66, 17), "type": "goomba"},
                {"tile_pos": (92, 17), "type": "goomba"}
            ],
            "goal_x": 145,
            "goal": {"tile_pos": (145, 17), "height": 8}
        },
        2: {
            "width_tiles": 200,
            "ground_y": 18,
            "player_start": (3, 12),
            "platforms": [
                {"start": (18, 9), "length": 6, "type": "brick"},
                {"start": (46, 11), "length": 4, "type": "block"},
                {"start": (70, 10), "length": 6, "type": "brick"},
                {"start": (120, 8), "length": 8, "type": "brick"},
                {"start": (150, 10), "length": 5, "type": "brick"}
            ],
            "question_blocks": [(20, 8), (21, 8), (47, 10), (71, 9), (122, 7), (151, 9), (152, 9)],
            "bricks": [(30, 12), (31, 12), (90, 11), (91, 11), (92, 11), (155, 11)],
            "pipes": [
                {"tile_pos": (26, 13), "height": 5},
                {"tile_pos": (60, 14), "height": 4},
                {"tile_pos": (88, 14), "height": 4},
                {"tile_pos": (118, 13), "height": 5},
                {"tile_pos": (150, 14), "height": 4},
                {"tile_pos": (172, 14), "height": 5}
            ],
            "walls": [
                {"tile_pos": (180, 11), "height": 7},
                {"tile_pos": (182, 12), "height": 6},
                {"tile_pos": (186, 13), "height": 5}
            ],
            "stairs": [
                {"base": (100, 17), "height": 4, "direction": "right"},
                {"base": (140, 17), "height": 5, "direction": "right"},
                {"base": (165, 17), "height": 4, "direction": "left"}
            ],
            "clouds": [(10, 4), (24, 3), (38, 5), (58, 4), (76, 3), (96, 4), (112, 3), (136, 4), (158, 3), (184, 5)],
            "cloud_offset": 5,
            "enemies": [
                {"tile_pos": (22, 17), "type": "goomba"},
                {"tile_pos": (35, 17), "type": "goomba"},
                {"tile_pos": (58, 17), "type": "goomba"},
                {"tile_pos": (82, 17), "type": "goomba"},
                {"tile_pos": (125, 17), "type": "goomba"},
                {"tile_pos": (170, 17), "type": "goomba"}
            ],
            "goal_x": 195,
            "goal": {"tile_pos": (195, 17), "height": 8}
        },
        3: {
            "width_tiles": 220,
            "ground_y": 19,
            "player_start": (4, 13),
            "platforms": [
                {"start": (12, 11), "length": 6, "type": "brick"},
                {"start": (34, 9), "length": 8, "type": "brick"},
                {"start": (60, 12), "length": 5, "type": "block"},
                {"start": (92, 10), "length": 6, "type": "brick"},
                {"start": (130, 8), "length": 7, "type": "brick"},
                {"start": (165, 11), "length": 6, "type": "block"}
            ],
            "question_blocks": [(16, 10), (36, 8), (37, 8), (93, 9), (131, 7), (166, 10), (205, 9)],
            "bricks": [(20, 14), (21, 14), (45, 12), (46, 12), (110, 13), (150, 9), (151, 9), (190, 11)],
            "pipes": [
                {"tile_pos": (25, 15), "height": 5},
                {"tile_pos": (48, 16), "height": 4},
                {"tile_pos": (78, 15), "height": 5},
                {"tile_pos": (112, 16), "height": 4},
                {"tile_pos": (144, 15), "height": 5},
                {"tile_pos": (188, 15), "height": 5}
            ],
            "walls": [
                {"tile_pos": (200, 12), "height": 6},
                {"tile_pos": (203, 11), "height": 7}
            ],
            "stairs": [
                {"base": (118, 18), "height": 4, "direction": "right"},
                {"base": (175, 18), "height": 5, "direction": "left"}
            ],
            "clouds": [(8, 5), (28, 4), (48, 5), (70, 4), (98, 5), (122, 3), (148, 4), (176, 5), (198, 4), (214, 5)],
            "cloud_offset": 6,
            "enemies": [
                {"tile_pos": (18, 18), "type": "goomba"},
                {"tile_pos": (42, 18), "type": "goomba"},
                {"tile_pos": (64, 18), "type": "goomba"},
                {"tile_pos": (90, 18), "type": "goomba"},
                {"tile_pos": (134, 18), "type": "goomba"},
                {"tile_pos": (162, 18), "type": "goomba"},
                {"tile_pos": (186, 18), "type": "goomba"}
            ],
            "goal_x": 215,
            "goal": {"tile_pos": (215, 18), "height": 9}
        },
        4: {
            "width_tiles": 240,
            "ground_y": 18,
            "player_start": (5, 12),
            "platforms": [
                {"start": (14, 8), "length": 8, "type": "brick"},
                {"start": (40, 10), "length": 5, "type": "brick"},
                {"start": (70, 9), "length": 6, "type": "brick"},
                {"start": (100, 11), "length": 8, "type": "block"},
                {"start": (140, 10), "length": 8, "type": "brick"},
                {"start": (178, 9), "length": 7, "type": "brick"},
                {"start": (210, 11), "length": 6, "type": "block"}
            ],
            "question_blocks": [(18, 7), (19, 7), (71, 8), (101, 10), (102, 10), (141, 9), (179, 8), (211, 10), (212, 10)],
            "bricks": [(32, 12), (33, 12), (60, 11), (61, 11), (108, 13), (142, 12), (170, 10), (200, 12), (230, 11)],
            "pipes": [
                {"tile_pos": (26, 13), "height": 5},
                {"tile_pos": (52, 14), "height": 4},
                {"tile_pos": (88, 14), "height": 4},
                {"tile_pos": (122, 13), "height": 5},
                {"tile_pos": (156, 13), "height": 5},
                {"tile_pos": (190, 14), "height": 4},
                {"tile_pos": (220, 14), "height": 4}
            ],
            "walls": [
                {"tile_pos": (205, 11), "height": 6},
                {"tile_pos": (208, 12), "height": 5},
                {"tile_pos": (236, 12), "height": 6}
            ],
            "stairs": [
                {"base": (118, 17), "height": 4, "direction": "right"},
                {"base": (160, 17), "height": 5, "direction": "left"},
                {"base": (198, 17), "height": 4, "direction": "right"}
            ],
            "clouds": [(12, 4), (30, 5), (56, 4), (84, 5), (112, 4), (140, 5), (168, 4), (196, 5), (220, 4), (234, 5)],
            "cloud_offset": 6,
            "enemies": [
                {"tile_pos": (22, 17), "type": "goomba"},
                {"tile_pos": (44, 17), "type": "goomba"},
                {"tile_pos": (68, 17), "type": "goomba"},
                {"tile_pos": (94, 17), "type": "goomba"},
                {"tile_pos": (120, 17), "type": "goomba"},
                {"tile_pos": (150, 17), "type": "goomba"},
                {"tile_pos": (176, 17), "type": "goomba"},
                {"tile_pos": (204, 17), "type": "goomba"}
            ],
            "goal_x": 235,
            "goal": {"tile_pos": (235, 17), "height": 9}
        },
        5: {
            "width_tiles": 260,
            "ground_y": 19,
            "player_start": (6, 13),
            "platforms": [
                {"start": (20, 10), "length": 7, "type": "brick"},
                {"start": (52, 12), "length": 6, "type": "block"},
                {"start": (82, 9), "length": 9, "type": "brick"},
                {"start": (124, 10), "length": 7, "type": "brick"},
                {"start": (162, 12), "length": 6, "type": "block"},
                {"start": (196, 9), "length": 9, "type": "brick"},
                {"start": (232, 11), "length": 7, "type": "brick"}
            ],
            "question_blocks": [(22, 9), (54, 11), (83, 8), (84, 8), (126, 9), (164, 11), (198, 8), (233, 10), (234, 10), (248, 9)],
            "bricks": [(30, 13), (31, 13), (62, 14), (96, 12), (128, 12), (168, 13), (206, 11), (240, 12)],
            "pipes": [
                {"tile_pos": (34, 15), "height": 5},
                {"tile_pos": (74, 16), "height": 4},
                {"tile_pos": (114, 15), "height": 5},
                {"tile_pos": (150, 16), "height": 4},
                {"tile_pos": (184, 15), "height": 5},
                {"tile_pos": (218, 16), "height": 4},
                {"tile_pos": (246, 16), "height": 4}
            ],
            "walls": [
                {"tile_pos": (210, 12), "height": 6},
                {"tile_pos": (212, 11), "height": 7},
                {"tile_pos": (255, 12), "height": 6}
            ],
            "stairs": [
                {"base": (140, 18), "height": 5, "direction": "right"},
                {"base": (188, 18), "height": 5, "direction": "left"},
                {"base": (224, 18), "height": 4, "direction": "right"}
            ],
            "clouds": [(16, 4), (36, 5), (58, 4), (78, 5), (102, 4), (134, 5), (158, 4), (190, 5), (214, 4), (242, 5)],
            "cloud_offset": 7,
            "enemies": [
                {"tile_pos": (24, 18), "type": "goomba"},
                {"tile_pos": (48, 18), "type": "goomba"},
                {"tile_pos": (70, 18), "type": "goomba"},
                {"tile_pos": (96, 18), "type": "goomba"},
                {"tile_pos": (122, 18), "type": "goomba"},
                {"tile_pos": (150, 18), "type": "goomba"},
                {"tile_pos": (176, 18), "type": "goomba"},
                {"tile_pos": (202, 18), "type": "goomba"},
                {"tile_pos": (228, 18), "type": "goomba"}
            ],
            "goal_x": 255,
            "goal": {"tile_pos": (255, 18), "height": 9}
        }
    }

    def __init__(self, level_num):
        self.level_num = level_num if level_num in self.BLUEPRINTS else 1
        self.blueprint = self.BLUEPRINTS[self.level_num]
        # Sprite groups
        self.blocks = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.coins = pygame.sprite.Group()
        self.decorations = pygame.sprite.Group()
        self.goal_group = pygame.sprite.Group()
        # Level metrics and defaults
        self.height_tiles = SCREEN_HEIGHT // TILE_SIZE
        self.player_pos = (100, SCREEN_HEIGHT - TILE_SIZE * 4)
        self.world_width = SCREEN_WIDTH
        self.goal_x = SCREEN_WIDTH - TILE_SIZE * 2
        self.ground_y = self.height_tiles - 2
        # Build the level geometry
        self.create_level()

    def tile_to_pixel(self, tile_pos):
        return tile_pos[0] * TILE_SIZE, tile_pos[1] * TILE_SIZE

    def create_level(self):
        width_tiles = self.blueprint.get('width_tiles', SCREEN_WIDTH // TILE_SIZE)
        ground_y = self.blueprint.get('ground_y', self.height_tiles - 2)
        self.ground_y = ground_y
        self.world_width = width_tiles * TILE_SIZE
        self.goal_x = self.blueprint.get('goal_x', width_tiles - 2) * TILE_SIZE
        self.player_pos = self.tile_to_pixel(self.blueprint.get('player_start', (2, ground_y - 2)))

        # Build core level geometry
        self.build_ground(width_tiles, ground_y)
        self.build_platforms(self.blueprint.get('platforms', []))
        self.build_question_blocks(self.blueprint.get('question_blocks', []))
        self.build_coins_near_questions(self.blueprint.get('question_blocks', []))
        self.build_bricks(self.blueprint.get('bricks', []))
        self.build_pipes(self.blueprint.get('pipes', []))
        self.build_walls(self.blueprint.get('walls', []))
        self.build_stairs(self.blueprint.get('stairs', []))
        self.build_clouds(self.blueprint.get('clouds', []))
        self.build_enemies(self.blueprint.get('enemies', []))
        self.build_goal(self.blueprint.get('goal'))
        # Ensure player spawn is placed on top of the nearest block or ground
        # Assume player height is roughly 2 tiles; if spawn is floating, snap to surface
        player_px, player_py = self.player_pos
        player_width = TILE_SIZE
        player_height = TILE_SIZE * 2
        # Find blocks that overlap player's x column
        column_blocks = [b for b in self.blocks if b.rect.left <= player_px < b.rect.right]
        if column_blocks:
            # choose the topmost block (smallest y) that is below or at the player's y
            candidate = min(column_blocks, key=lambda b: b.rect.top)
            # Place player on top of this block
            spawn_y = candidate.rect.top - player_height
            self.player_pos = (player_px, spawn_y)
        else:
            # No block in column: snap to ground level
            ground_y = self.ground_y * TILE_SIZE
            spawn_y = ground_y - player_height
            self.player_pos = (player_px, spawn_y)

    def build_ground(self, width_tiles, ground_y):
        for x in range(width_tiles):
            for y in range(ground_y, self.height_tiles):
                self.blocks.add(Ground((x * TILE_SIZE, y * TILE_SIZE)))

    def build_platforms(self, platforms):
        for platform in platforms:
            is_brick = platform.get('type', 'brick') == 'brick'
            start_x, y = platform['start']
            for offset in range(platform.get('length', 1)):
                pos = ((start_x + offset) * TILE_SIZE, y * TILE_SIZE)
                # Brick takes only pos; Block requires a size argument
                if is_brick:
                    self.blocks.add(Brick(pos))
                else:
                    self.blocks.add(Block(pos, TILE_SIZE))

    def build_question_blocks(self, positions):
        for tile in positions:
            self.blocks.add(QuestionBlock(self.tile_to_pixel(tile)))

    def build_coins_near_questions(self, positions):
        # spawn a coin slightly above each question block as a sample
        for tile in positions:
            px, py = self.tile_to_pixel(tile)
            coin_pos = (px, py - TILE_SIZE)
            self.coins.add(Coin(coin_pos))

    def build_bricks(self, positions):
        for tile in positions:
            self.blocks.add(Brick(self.tile_to_pixel(tile)))

    def build_pipes(self, pipes):
        for data in pipes:
            tile_x, tile_y = data['tile_pos']
            height_tiles = data.get('height', 3)
            width_tiles = data.get('width', 2)
            pos = (tile_x * TILE_SIZE, tile_y * TILE_SIZE)
            self.blocks.add(Pipe(pos, height_tiles, width_tiles))

    def build_walls(self, walls):
        for data in walls:
            tile_x, tile_y = data['tile_pos']
            height_tiles = data.get('height', 3)
            pos = (tile_x * TILE_SIZE, tile_y * TILE_SIZE)
            self.blocks.add(Wall(pos, height_tiles))

    def build_stairs(self, stair_specs):
        for spec in stair_specs:
            base_x, base_y = spec['base']
            height = spec.get('height', 4)
            direction = spec.get('direction', 'right')
            for step in range(height):
                x_tile = base_x + step if direction == 'right' else base_x - step
                for stack in range(step + 1):
                    y_tile = base_y - stack
                    self.blocks.add(Brick(self.tile_to_pixel((x_tile, y_tile))))

    def build_clouds(self, clouds):
        cloud_offset = self.blueprint.get('cloud_offset', 0)
        for tile in clouds:
            x, y = tile
            target_y = min(self.ground_y - 2, y + cloud_offset)
            cloud = Cloud(self.tile_to_pixel((x, max(1, target_y))))
            self.decorations.add(cloud)

    def build_enemies(self, enemies):
        for enemy_data in enemies:
            tile_pos = enemy_data['tile_pos']
            pos = self.tile_to_pixel(tile_pos)
            if enemy_data.get('type', 'goomba') == 'goomba':
                self.enemies.add(Goomba(pos))

    def reached_goal(self, player_rect):
        for flag in self.goal_group:
            if player_rect.colliderect(flag.rect):
                return True
        return player_rect.right >= self.goal_x

    def build_goal(self, goal_data):
        if goal_data is None:
            tile_x = int(self.goal_x / TILE_SIZE)
            tile_y = self.blueprint.get('ground_y', self.height_tiles - 2)
            goal_data = {"tile_pos": (tile_x, tile_y), "height": 8}
        tile_x, tile_y = goal_data['tile_pos']
        pos = self.tile_to_pixel((tile_x, tile_y))
        flag = GoalPole(pos, goal_data.get('height', 8))
        self.goal_group.add(flag)
        self.goal_x = flag.rect.right
