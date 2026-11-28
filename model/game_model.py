
# Kart-Engine v2.3

from constants import GameState, GRID_ROWS, GRID_COLS, TILE_SIZE

from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile

from model.terrains.road import Road
from model.terrains.grass import Grass
from model.terrains.void import Void

from model.blocks.checkpoint import Checkpoint
from model.blocks.finish_line import FinishLine
from model.blocks.boost import Boost
from model.blocks.start_position import StartPosition

from model.race_coordinator import RaceCoordinator


class GameModel:

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None

        # Les deux voitures
        self.car: Car | None = None
        self.car2: Car | None = None

        # Positions de départ
        self.start_positions = []

        # Gestion de la course
        self.race_coordinator = RaceCoordinator(total_laps=3)

    def load_circuit(self) -> None:
        grid = []

        # Création du circuit rectangulaire
        for row in range(GRID_ROWS):
            line = []

            for col in range(GRID_COLS):

                # Côté gauche et côté droit
                left_side = col in (2, 3) and 2 <= row <= 9
                right_side = col in (12, 13) and 2 <= row <= 9

                # Partie supérieure et inférieure
                top_side = row in (2, 3) and 2 <= col <= 13
                bottom_side = row in (8, 9) and 2 <= col <= 13

                if left_side or right_side or top_side or bottom_side:
                    terrain = Road()
                else:
                    terrain = Grass()

                line.append(RoadTile(col, row, terrain))

            grid.append(line)

        self.circuit = Circuit(grid=grid)

        # Création des checkpoints dans l'ordre
        self.circuit.add_checkpoint(Checkpoint(5, 9, 0))
        self.circuit.add_checkpoint(Checkpoint(12, 6, 1))
        self.circuit.add_checkpoint(Checkpoint(8, 2, 2))

        # Ligne d'arrivée
        self.circuit.set_finish_line(FinishLine(2, 3))

        # Zone de boost
        self.circuit.add_boost(Boost(8, 9, 0.5))

        # Positions de départ des joueurs
        self.start_positions = [
            StartPosition(2, 4, 1),
            StartPosition(3, 4, 2)
        ]

        self.spawn_car()

    def spawn_car(self) -> None:
        if self.circuit is None:
            return

        self.car = Car(2, 4)
        self.car2 = Car(3, 4)

        # Initialisation de la course
        self.race_coordinator = RaceCoordinator(total_laps=3)
        self.race_coordinator.checkpoints = self.circuit.checkpoints

        self.race_coordinator.register_player(1)
        self.race_coordinator.register_player(2)

        # Mémorisation des cases de départ
        for car in (self.car, self.car2):
            car.previous_tile = (
                int(car.x // TILE_SIZE),
                int(car.y // TILE_SIZE)
            )

            car.last_boost_tile = None

    def update_car(self, car: Car, player_id: int) -> None:
        if self.circuit is None:
            return

        if self.race_coordinator.is_finished():
            return

        # Déplacement de la voiture
        car.update_position()

        col = int(car.x // TILE_SIZE)
        row = int(car.y // TILE_SIZE)

        current_tile = (col, row)

        # Détection du terrain
        terrain = self.circuit.get_terrain_at_pixel(
            car.x,
            car.y
        )

        car.current_terrain = terrain

        # Retour au dernier checkpoint si la voiture tombe dans le vide
        if isinstance(terrain, Void):
            car.return_to_checkpoint()

            car.current_terrain = self.circuit.get_terrain_at_pixel(
                car.x,
                car.y
            )

            car.previous_tile = (
                int(car.x // TILE_SIZE),
                int(car.y // TILE_SIZE)
            )

            car.last_boost_tile = None
            return

        # Application de la friction du terrain
        car.speed *= terrain.friction

        # Détection d'une nouvelle case
        entered_new_tile = current_tile != car.previous_tile

        if entered_new_tile:

            # Détection des checkpoints
            checkpoint = self.circuit.get_checkpoint_at_pixel(
                car.x,
                car.y
            )

            if checkpoint is not None:

                old_checkpoint = (
                    self.race_coordinator.player_checkpoints[player_id]
                )

                self.race_coordinator.pass_checkpoint(
                    player_id,
                    checkpoint.number
                )

                new_checkpoint = (
                    self.race_coordinator.player_checkpoints[player_id]
                )

                # Sauvegarde du checkpoint validé
                if new_checkpoint != old_checkpoint:
                    car.set_checkpoint()

            # Détection de la ligne d'arrivée
            if self.circuit.is_finish_line_at_pixel(
                car.x,
                car.y
            ):
                self.race_coordinator.cross_finish_line(player_id)

            # Détection de la zone de boost
            boost = self.circuit.get_boost_at_pixel(
                car.x,
                car.y
            )

            if boost is not None and car.last_boost_tile != current_tile:
                car.speed += boost.power
                car.last_boost_tile = current_tile

            elif boost is None:
                car.last_boost_tile = None

        # Mémorisation de la case actuelle
        car.previous_tile = current_tile

    def update(self) -> None:
        if self.state != GameState.RACING:
            return

        if self.circuit is None:
            return

        # Mise à jour du joueur 1
        if self.car is not None:
            self.update_car(self.car, 1)

        # Mise à jour du joueur 2
        if self.car2 is not None:
            self.update_car(self.car2, 2)

    def is_race_finished(self) -> bool:
        return self.race_coordinator.is_finished()

    def get_winner(self):
        return self.race_coordinator.get_winner()
