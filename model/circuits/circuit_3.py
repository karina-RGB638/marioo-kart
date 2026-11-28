
# Kart-Engine v2.3

from model.road_tile import RoadTile
from model.terrains.road import Road
from model.terrains.grass import Grass
from model.terrains.dirt import Dirt
from model.terrains.ice import Ice
from model.circuit import Circuit


def create_circuit_3():
    """Crée un circuit défi avec glace, terre et raccourci."""

    road_cells = set()

    # Grande ligne du bas
    for col in range(2, 14):
        road_cells.add((col, 9))

    # Côté droit
    for row in range(3, 10):
        road_cells.add((13, row))

    # Ligne du haut
    for col in range(5, 14):
        road_cells.add((col, 3))

    # Côté gauche
    for row in range(3, 10):
        road_cells.add((5, row))

    # Passage intérieur en zigzag
    for col in range(5, 9):
        road_cells.add((col, 6))

    for row in range(6, 9):
        road_cells.add((8, row))

    for col in range(8, 12):
        road_cells.add((col, 8))

    # Terrains
    grid = []

    for row in range(12):
        line = []

        for col in range(16):
            if (col, row) in road_cells:
                terrain = Road()
            else:
                terrain = Grass()

            if (col, row) in [(6, 9), (7, 9), (8, 9)]:
                terrain = Dirt()

            if (col, row) in [(10, 3), (11, 3), (13, 4), (13, 5)]:
                terrain = Ice()

            line.append(RoadTile(col, row, terrain))

        grid.append(line)

    return Circuit(grid)
