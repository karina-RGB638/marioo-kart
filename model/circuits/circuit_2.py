
# Kart-Engine v2.3

from model.road_tile import RoadTile
from model.terrains.road import Road
from model.terrains.grass import Grass
from model.terrains.dirt import Dirt
from model.terrains.ice import Ice
from model.circuit import Circuit


def create_circuit_2():
    """Crée un circuit sinueux avec plusieurs virages."""

    road_cells = set()

    # Départ et première ligne
    for col in range(2, 8):
        road_cells.add((col, 9))

    # Virage vers le haut
    for row in range(5, 10):
        road_cells.add((7, row))

    # Ligne supérieure
    for col in range(7, 13):
        road_cells.add((col, 5))

    # Virage vers le bas
    for row in range(5, 9):
        road_cells.add((12, row))

    # Passage vers la gauche
    for col in range(9, 13):
        road_cells.add((col, 8))

    # Chicane centrale
    for row in range(3, 9):
        road_cells.add((9, row))

    for col in range(5, 10):
        road_cells.add((col, 3))

    # Dernier virage vers le bas
    for row in range(3, 10):
        road_cells.add((5, row))

    grid = []

    for row in range(12):
        line = []

        for col in range(16):
            if (col, row) in road_cells:
                terrain = Road()
            else:
                terrain = Grass()

            if (col, row) in [(6, 9), (7, 9)]:
                terrain = Dirt()

            if (col, row) in [(9, 4), (9, 5)]:
                terrain = Ice()

            line.append(RoadTile(col, row, terrain))

        grid.append(line)

    return Circuit(grid)
