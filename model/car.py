
# Kart-Engine v2.3

import pygame
import math
from constants import (
    CAR_ACCELERATION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE
)

GRIP_SCALE = 0.87


class Car:

    def __init__(
        self,
        start_col: int,
        start_row: int,
        color=(255, 0, 0)
    ):
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2

        self.speed = 0.0
        self.angle = 180.0

        self.vx = 0.0
        self.vy = 0.0
        self.terrain_grip = 0.15
        self.reverse_mode = False

        self.start_col = start_col
        self.start_row = start_row
        self.respawn_col = start_col
        self.respawn_row = start_row

        self.current_terrain = None
        self.last_checkpoint_x = self.x
        self.last_checkpoint_y = self.y

        self.previous_tile = (start_col, start_row)
        self.last_boost_tile = None

        # Couleur personnalisée de la voiture
        self.color = color

        self.sprite = self.build_sprite()

    def accelerate(self):
        self.speed = min(self.speed + CAR_ACCELERATION, 5.0)

    def brake(self):
        braking_force = CAR_ACCELERATION * 3

        if self.speed > 0:
            self.speed = max(0.0, self.speed - braking_force)
        elif self.reverse_mode:
            self.speed = max(self.speed - CAR_ACCELERATION, -2.0)

    def slow_down(self):
        self.apply_friction()

    def apply_friction(self):
        self.speed *= 0.98

        if abs(self.speed) < 0.01:
            self.speed = 0.0

        if self.speed == 0.0:
            self.vx *= 0.98
            self.vy *= 0.98

    def set_terrain(self, terrain_type):
        grips = {
            "road": 0.15,
            "grass": 0.08,
            "dirt": 0.06,
            "ice": 0.02,
            "void": 0.0
        }

        self.terrain_grip = grips.get(terrain_type, 0.15)

    def update_terrain(self, circuit):
        terrain = circuit.get_terrain_at_pixel(self.x, self.y)
        self.current_terrain = terrain

        terrain_type = getattr(terrain, "terrain_type", None)

        if terrain_type is None:
            terrain_type = type(terrain).__name__.lower()

        self.set_terrain(terrain_type)

    def turn_left(self):
        self.angle = (self.angle + 3) % 360

    def turn_right(self):
        self.angle = (self.angle - 3) % 360

    def update_position(self):
        angle_rad = math.radians(self.angle)

        target_vx = self.speed * math.sin(angle_rad)
        target_vy = -self.speed * math.cos(angle_rad)

        grip = self.terrain_grip * GRIP_SCALE

        self.vx += (target_vx - self.vx) * grip
        self.vy += (target_vy - self.vy) * grip

        self.x += self.vx
        self.y += self.vy

    def is_on_void(self, circuit):
        terrain = circuit.get_terrain_at_pixel(self.x, self.y)
        return type(terrain).__name__.lower() == "void"

    def is_valid_respawn(self, circuit):
        terrain = circuit.get_terrain_at_pixel(
            self.respawn_col * TILE_SIZE + TILE_SIZE // 2,
            self.respawn_row * TILE_SIZE + TILE_SIZE // 2
        )

        return type(terrain).__name__.lower() != "void"

    def set_respawn_point(self, col, row, circuit):
        tile = circuit.get_tile(col, row)

        if tile is None:
            return False

        if type(tile.terrain).__name__.lower() == "void":
            return False

        self.respawn_col = col
        self.respawn_row = row
        return True

    def reset_position(self, col, row):
        self.x = col * TILE_SIZE + TILE_SIZE // 2
        self.y = row * TILE_SIZE + TILE_SIZE // 2
        self.speed = 0.0
        self.vx = 0.0
        self.vy = 0.0
        self.angle = 180.0
        self.reverse_mode = False

    def set_checkpoint(self):
        self.last_checkpoint_x = self.x
        self.last_checkpoint_y = self.y

    def return_to_checkpoint(self):
        self.x = self.last_checkpoint_x
        self.y = self.last_checkpoint_y
        self.speed = 0.0
        self.vx = 0.0
        self.vy = 0.0

    def build_sprite(self):
        surf = pygame.Surface(
            (CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA
        )

        pygame.draw.rect(
            surf,
            self.color,
            (0, 0, CAR_WIDTH, CAR_HEIGHT),
            border_radius=5
        )

        # Petit pare-brise pour mieux distinguer l'avant
        pygame.draw.rect(
            surf,
            (220, 230, 255),
            (5, 6, CAR_WIDTH - 10, 10),
            border_radius=3
        )

        return surf

    def get_rotated_sprite(self):
        rotated = pygame.transform.rotate(self.sprite, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
