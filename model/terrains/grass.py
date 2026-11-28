
# Kart-Engine v2.3

import pygame
from constants import TILE_SIZE


class Grass:
    """[TERRA-7] Terrain herbe : faible adhérence."""

    def __init__(self):
        self.friction = 0.75
        self.drift_threshold = 0.3
        self.color = (45, 130, 55)

    def get_sprite(self) -> pygame.Surface:
        surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
        surface.fill(self.color)
        pygame.draw.rect(surface, (30, 100, 40), surface.get_rect(), 2)
        return surface
