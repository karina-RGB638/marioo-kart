
# Kart-Engine v2.3

from model.road_tile import RoadTile
from model.terrains.road import Road
from model.terrains.grass import Grass
from model.terrains.dirt import Dirt
from model.terrains.ice import Ice
from model.circuit import Circuit


def create_circuit_4():
    """Crée un circuit expert avec chicanes et raccourcis."""

    road_cells = set()

    # Grande ligne de départ
    for col in range(2, 8):
        road_cells.add((col, 10))

    # Première montée
    for row in range(6, 11):
        road_cells.add((7, row))

    # Virage vers la droite
    for col in range(7, 12):
        road_cells.add((col, 6))

    # Montée vers le haut
    for row in range(2, 7):
        road_cells.add((11, row))

    # Grande ligne supérieure
    for col in range(5, 12):
        road_cells.add((col, 2))

    # Descente à gauche
    for row in range(2, 5):
        road_cells.add((5, row))

    # Chicane centrale
    for col in range(5, 9):
        road_cells.add((col, 4))

    for row in range(4, 8):
        road_cells.add((8, row))

    for col in range(8, 12):
        road_cells.add((col, 8))

    # Passage inférieur
    for row in range(8, 11):
        road_cells.add((11, row))

    for col in range(8, 12):
        road_cells.add((col, 10))

    # Raccourci intérieur
    for col in range(3, 6):
        road_cells.add((col, 7))

    for row in range(7, 10):
        road_cells.add((3, row))

    for col in range(3, 8):
        road_cells.add((col, 9))

    # Création de la grille
    grid = []

    for row in range(12):
        line = []

        for col in range(16):
            if (col, row) in road_cells:
                terrain = Road()
            else:
                terrain = Grass()

            # Zones de terre
            if (col, row) in [(7, 9), (8, 9), (9, 10)]:
                terrain = Dirt()

            # Zones de glace
            if (col, row) in [(10, 2), (11, 3), (11, 4)]:
                terrain = Ice()

            line.append(RoadTile(col, row, terrain))

        grid.append(line)

    return Circuit(grid)
