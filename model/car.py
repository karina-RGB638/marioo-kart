
# Kart-Engine v2.3

import pygame
from constants import (
    CAR_ACCELERATION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE
)


class Car:

    def __init__(self, start_col: int, start_row: int):
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2

        self.speed: float = 0.0

        # Orientation initiale vers le bas du circuit
        self.angle: float = 180.0

        self.current_terrain = None

        # Dernier checkpoint validé
        self.last_checkpoint_x = self.x
        self.last_checkpoint_y = self.y

        # Informations sur les cases
        self.previous_tile = (start_col, start_row)
        self.last_boost_tile = None

        self.sprite = self.build_sprite()

    def accelerate(self) -> None:
        self.speed += CAR_ACCELERATION

        # Limite de vitesse
        self.speed = min(self.speed, 5.0)

    def update_position(self) -> None:
        # Déplacement selon la direction de la voiture
        direction = pygame.math.Vector2(
            0, -1
        ).rotate(-self.angle)

        self.x += self.speed * direction.x
        self.y += self.speed * direction.y

    def slow_down(self) -> None:
        """Ralentissement progressif de la voiture."""
        self.speed *= 0.98

        if abs(self.speed) < 0.01:
            self.speed = 0.0

    def turn_left(self) -> None:
        self.angle += 3

    def turn_right(self) -> None:
        self.angle -= 3

    def set_checkpoint(self) -> None:
        self.last_checkpoint_x = self.x
        self.last_checkpoint_y = self.y

    def return_to_checkpoint(self) -> None:
        self.x = self.last_checkpoint_x
        self.y = self.last_checkpoint_y
        self.speed = 0.0

    def build_sprite(self) -> pygame.Surface:
        surf = pygame.Surface(
            (CAR_WIDTH, CAR_HEIGHT),
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            surf,
            (255, 0, 0),
            (0, 0, CAR_WIDTH, CAR_HEIGHT),
            border_radius=5
        )

        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        rotated = pygame.transform.rotate(
            self.sprite,
            -self.angle
        )

        rect = rotated.get_rect(
            center=(int(self.x), int(self.y))
        )

        return rotated, rect
