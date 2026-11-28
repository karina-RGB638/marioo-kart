
# Kart-Engine v2.3

from model.road_tile import RoadTile
from model.terrains.void import Void
from model.blocks.checkpoint import Checkpoint
from model.blocks.finish_line import FinishLine
from model.blocks.boost import Boost
from constants import TILE_SIZE


class Circuit:

    def __init__(self, grid: list[list[RoadTile]]):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0
        self.void = Void()

        # Vérification de la régularité de la grille
        if any(len(row) != self.cols for row in grid):
            raise ValueError("La grille du circuit doit être régulière.")

        # Éléments de course
        self.checkpoints: list[Checkpoint] = []
        self.finish_line: FinishLine | None = None
        self.boosts: list[Boost] = []

    # Récupération d'une case
    def get_tile(self, col: int, row: int) -> RoadTile | None:
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    # Récupération d'une case à partir de pixels
    def get_tile_at_pixel(
        self, px: float, py: float
    ) -> RoadTile | None:
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    # Détection du terrain sous une voiture
    def get_terrain_at_pixel(self, px: float, py: float):
        tile = self.get_tile_at_pixel(px, py)

        if tile is None:
            return self.void

        return tile.terrain

    # Ajout des checkpoints
    def add_checkpoint(self, checkpoint: Checkpoint) -> None:
        if any(cp.number == checkpoint.number for cp in self.checkpoints):
            raise ValueError("Ce numéro de checkpoint existe déjà.")

        self.checkpoints.append(checkpoint)
        self.checkpoints.sort(key=lambda cp: cp.number)

    # Détection d'un checkpoint
    def get_checkpoint_at_pixel(
        self, px: float, py: float
    ) -> Checkpoint | None:
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)

        for checkpoint in self.checkpoints:
            if checkpoint.col == col and checkpoint.row == row:
                return checkpoint

        return None

    # Ajout de la ligne d'arrivée
    def set_finish_line(self, finish_line: FinishLine) -> None:
        self.finish_line = finish_line

    # Détection de la ligne d'arrivée
    def is_finish_line_at_pixel(
        self, px: float, py: float
    ) -> bool:
        if self.finish_line is None:
            return False

        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)

        return (
            self.finish_line.col == col
            and self.finish_line.row == row
        )

    # Ajout d'une zone de boost
    def add_boost(self, boost: Boost) -> None:
        self.boosts.append(boost)

    # Détection d'une zone de boost
    def get_boost_at_pixel(
        self, px: float, py: float
    ) -> Boost | None:
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)

        for boost in self.boosts:
            if boost.col == col and boost.row == row:
                return boost

        return None

    # Dimensions du circuit en pixels
    def pixel_width(self) -> int:
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        return self.rows * TILE_SIZE
