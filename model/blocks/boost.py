
# Kart-Engine v2.3

import pygame
from constants import TILE_SIZE


class Boost:
    def __init__(self, col: int, row: int, power: float = 0.5):
        self.col = col
        self.row = row
        self.power = power

    def get_sprite(self) -> pygame.Surface:
        surface = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)

        pygame.draw.rect(
            surface,
            (255, 140, 0),
            (5, 5, TILE_SIZE - 10, TILE_SIZE - 10),
            border_radius=8
        )

        pygame.draw.polygon(
            surface,
            (255, 255, 0),
            [
                (TILE_SIZE // 2, 10),
                (TILE_SIZE - 12, TILE_SIZE // 2),
                (TILE_SIZE // 2, TILE_SIZE - 10),
                (TILE_SIZE // 2 + 5, TILE_SIZE // 2)
            ]
        )

        return surface
