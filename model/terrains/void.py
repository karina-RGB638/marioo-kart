
# Kart-Engine v2.3

import pygame
from constants import TILE_SIZE


class Void:
    """[TERRA-7] Terrain vide : la voiture doit retourner au checkpoint."""

    def __init__(self):
        self.friction = 0.0
        self.drift_threshold = 0.0
        self.color = (10, 10, 15)

    def get_sprite(self) -> pygame.Surface:
        surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
        surface.fill(self.color)
        pygame.draw.rect(surface, (40, 40, 50), surface.get_rect(), 2)
        return surface
