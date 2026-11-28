
# Kart-Engine v2.3

import pygame
from constants import TILE_SIZE

from model.terrains.road import Road
from model.terrains.grass import Grass
from model.terrains.dirt import Dirt
from model.terrains.ice import Ice
from model.terrains.void import Void


class RoadTile:

    def __init__(self, col: int, row: int, terrain=None):
        self.col = col
        self.row = row
        self.terrain = terrain if terrain is not None else Road()
        self.sprite = None

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite

        surface = self.terrain.get_sprite()

        if tile_size != TILE_SIZE:
            surface = pygame.transform.scale(
                surface, (tile_size, tile_size)
            )

        self.sprite = surface
        return self.sprite
