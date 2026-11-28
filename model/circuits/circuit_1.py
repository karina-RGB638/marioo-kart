
# Kart-Engine v2.3

from model.road_tile import RoadTile
from model.terrains.road import Road
from model.terrains.grass import Grass
from model.terrains.dirt import Dirt
from model.terrains.ice import Ice
from model.circuit import Circuit


def create_circuit_1():
    """Crée le circuit classique avec un passage intérieur."""

    road_cells = set()

    # Grande boucle extérieure
    for col in range(2, 14):
        road_cells.add((col, 2))
        road_cells.add((col, 3))
        road_cells.add((col, 8))
        road_cells.add((col, 9))

    for row in range(2, 10):
        road_cells.add((2, row))
        road_cells.add((3, row))
        road_cells.add((12, row))
        road_cells.add((13, row))

    # Passage intérieur avec des virages
    for row in range(5, 9):
        road_cells.add((5, row))
        road_cells.add((6, row))
        road_cells.add((10, row))
        road_cells.add((11, row))

    for col in range(5, 11):
        road_cells.add((col, 5))
        road_cells.add((col, 6))

    grid = []

    for row in range(12):
        line = []
        for col in range(16):
            if (col, row) in road_cells:
                terrain = Road()
            else:
                terrain = Grass()

            # Terre sur une partie de la piste
            if (col, row) in [(4, 9), (5, 9)]:
                terrain = Dirt()

            # Glace sur le côté droit
            if (col, row) in [(12, 5), (13, 5)]:
                terrain = Ice()

            line.append(RoadTile(col, row, terrain))

        grid.append(line)

    return Circuit(grid)
