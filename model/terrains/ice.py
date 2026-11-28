
# Kart-Engine v2.3

import pygame
from constants import TILE_SIZE


class Ice:
    """[TERRA-7] Terrain glace : très faible adhérence."""

    def __init__(self):
        self.friction = 0.3
        self.drift_threshold = 0.1
        self.color = (130, 210, 240)

    def get_sprite(self) -> pygame.Surface:
        surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
        surface.fill(self.color)
        pygame.draw.rect(surface, (90, 170, 210), surface.get_rect(), 2)
        return surface
