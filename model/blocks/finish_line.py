
# Kart-Engine v2.3

import pygame
from constants import TILE_SIZE


class FinishLine:
    def __init__(self, col: int, row: int):
        self.col = col
        self.row = row

    def get_sprite(self) -> pygame.Surface:
        surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
        surface.fill((240, 240, 240))

        square_size = TILE_SIZE // 4

        for y in range(4):
            for x in range(4):
                if (x + y) % 2 == 0:
                    pygame.draw.rect(
                        surface,
                        (20, 20, 20),
                        (
                            x * square_size,
                            y * square_size,
                            square_size,
                            square_size
                        )
                    )

        return surface
