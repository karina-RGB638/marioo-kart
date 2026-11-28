
# Kart-Engine v2.3

import pygame
from constants import TILE_SIZE


class Dirt:
    """[TERRA-7] Terrain terre : adhérence réduite."""

    def __init__(self):
        self.friction = 0.65
        self.drift_threshold = 0.25
        self.color = (130, 85, 45)

    def get_sprite(self) -> pygame.Surface:
        surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
        surface.fill(self.color)
        pygame.draw.rect(surface, (100, 65, 35), surface.get_rect(), 2)
        return surface
