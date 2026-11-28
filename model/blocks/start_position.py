
# Kart-Engine v2.3

import pygame
from constants import TILE_SIZE


class StartPosition:
    def __init__(self, col: int, row: int, player: int):
        self.col = col
        self.row = row
        self.player = player

    def get_sprite(self) -> pygame.Surface:
        surface = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)

        color = (255, 0, 0) if self.player == 1 else (0, 100, 255)

        pygame.draw.circle(
            surface,
            color,
            (TILE_SIZE // 2, TILE_SIZE // 2),
            TILE_SIZE // 3
        )

        return surface

