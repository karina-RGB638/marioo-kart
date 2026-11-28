
# Kart-Engine v2.3

import pygame
from constants import TILE_SIZE


class Road:
    """[TERRA-7] Terrain route : adhérence normale."""

    def __init__(self):
        self.friction = 0.95
        self.drift_threshold = 0.5
        self.color = (80, 80, 90)

    def get_sprite(self) -> pygame.Surface:
        surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
        surface.fill(self.color)
        pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)
        return surface
