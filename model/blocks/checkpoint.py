
# Kart-Engine v2.3

import pygame
from constants import TILE_SIZE


class Checkpoint:
    def __init__(self, col: int, row: int, number: int):
        self.col = col
        self.row = row
        self.number = number
        self.position = (
            col * TILE_SIZE + TILE_SIZE // 2,
            row * TILE_SIZE + TILE_SIZE // 2
        )

    def get_sprite(self) -> pygame.Surface:
        surface = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
        pygame.draw.circle(
            surface,
            (255, 220, 0),
            (TILE_SIZE // 2, TILE_SIZE // 2),
            TILE_SIZE // 3,
            4
        )
        return surface
