
# Kart-Engine v2.3

from constants import GameState, TILE_SIZE

from model.car import Car
from model.circuit import Circuit
from model.terrains.void import Void

from model.blocks.checkpoint import Checkpoint
from model.blocks.finish_line import FinishLine
from model.blocks.boost import Boost
from model.blocks.start_position import StartPosition

from model.race_coordinator import RaceCoordinator

from model.circuits.circuit_1 import create_circuit_1
from model.circuits.circuit_2 import create_circuit_2
from model.circuits.circuit_3 import create_circuit_3
from model.circuits.circuit_4 import create_circuit_4


class GameModel:

    def __init__(self):
        self.state = GameState.MENU
        self.menu_mode = "main"
        self.selected_circuit_index = 0

        self.circuit = None
        self.car = None
        self.car2 = None
        self.start_positions = []

        self.race_coordinator = RaceCoordinator(total_laps=3)

    def load_circuit(self, circuit_number=1):

        circuit_creators = {
            1: create_circuit_1,
            2: create_circuit_2,
            3: create_circuit_3,
            4: create_circuit_4
        }

        if circuit_number not in circuit_creators:
            raise ValueError("Numéro de circuit invalide.")

        # Création du circuit choisi
        self.circuit = circuit_creators[circuit_number]()

        # Positions de départ
        starts = {
            1: [(2, 4), (3, 4)],
            2: [(5, 8), (5, 9)],
            3: [(6, 9), (7, 9)],
            4: [(2, 10), (3, 10)]
        }

        # Checkpoints propres à chaque circuit
        checkpoints = {
            1: [(5, 9), (12, 6), (8, 2)],
            2: [(7, 9), (12, 5), (5, 3)],
            3: [(9, 8), (13, 5), (8, 3)],
            4: [(7, 10), (11, 6), (5, 2)]
        }

        # Ligne d'arrivée
        finish_lines = {
            1: (2, 3),
            2: (5, 4),
            3: (5, 4),
            4: (7, 10)
        }

        # Boosts
        boosts = {
            1: [(7, 9), (10, 5)],
            2: [(6, 9), (9, 3)],
            3: [(6, 9), (12, 3)],
            4: [(7, 9), (10, 10)]
        }

        self.start_positions = [
            StartPosition(col, row, player)
            for player, (col, row) in enumerate(starts[circuit_number], 1)
        ]

        for number, (col, row) in enumerate(
            checkpoints[circuit_number]
        ):
            self.circuit.add_checkpoint(
                Checkpoint(col, row, number)
            )

        finish_col, finish_row = finish_lines[circuit_number]
        self.circuit.set_finish_line(
            FinishLine(finish_col, finish_row)
        )

        for col, row in boosts[circuit_number]:
            self.circuit.add_boost(Boost(col, row, 0.5))

        self.spawn_car()

    def spawn_car(self):

        if self.circuit is None:
            return

        first = self.start_positions[0]
        second = self.start_positions[1]

        self.car = Car(first.col, first.row, color=(255, 0, 0))
        self.car2 = Car(second.col, second.row, color=(0, 100, 255))

        self.race_coordinator = RaceCoordinator(total_laps=3)
        self.race_coordinator.checkpoints = self.circuit.checkpoints

        self.race_coordinator.register_player(1)
        self.race_coordinator.register_player(2)

        for car in (self.car, self.car2):
            car.previous_tile = (
                int(car.x // TILE_SIZE),
                int(car.y // TILE_SIZE)
            )
            car.last_boost_tile = None

    def update_car(self, car, player_id):

        if self.circuit is None:
            return

        if self.race_coordinator.is_finished():
            return

        car.update_position()

        col = int(car.x // TILE_SIZE)
        row = int(car.y // TILE_SIZE)
        current_tile = (col, row)

        terrain = self.circuit.get_terrain_at_pixel(car.x, car.y)
        car.current_terrain = terrain

        if hasattr(car, "set_terrain"):
            car.set_terrain(type(terrain).__name__.lower())

        # Retour au dernier checkpoint dans le vide
        if isinstance(terrain, Void):
            car.return_to_checkpoint()
            car.current_terrain = self.circuit.get_terrain_at_pixel(
                car.x, car.y
            )
            car.previous_tile = (
                int(car.x // TILE_SIZE),
                int(car.y // TILE_SIZE)
            )
            car.last_boost_tile = None
            return

        # Friction
        car.speed *= terrain.friction

        entered_new_tile = current_tile != car.previous_tile

        if entered_new_tile:

            checkpoint = self.circuit.get_checkpoint_at_pixel(
                car.x, car.y
            )

            if checkpoint is not None:

                old_checkpoint = (
                    self.race_coordinator.player_checkpoints[player_id]
                )

                self.race_coordinator.pass_checkpoint(
                    player_id, checkpoint.number
                )

                new_checkpoint = (
                    self.race_coordinator.player_checkpoints[player_id]
                )

                if new_checkpoint != old_checkpoint:
                    car.set_checkpoint()
                    print(
                        "Checkpoint validé :",
                        checkpoint.number,
                        "Joueur :", player_id
                    )

            if self.circuit.is_finish_line_at_pixel(car.x, car.y):

                result = self.race_coordinator.cross_finish_line(
                    player_id
                )

                print("Tour validé :", result)
                print(
                    "Nombre de tours :",
                    self.race_coordinator.get_player_laps(player_id)
                )

            boost = self.circuit.get_boost_at_pixel(car.x, car.y)

            if boost is not None and car.last_boost_tile != current_tile:
                car.speed += boost.power
                car.last_boost_tile = current_tile

            elif boost is None:
                car.last_boost_tile = None

        car.previous_tile = current_tile

    def update(self):

        if self.state != GameState.RACING:
            return

        if self.circuit is None:
            return

        if self.car is not None:
            self.update_car(self.car, 1)

        if self.car2 is not None:
            self.update_car(self.car2, 2)

    def is_race_finished(self):
        return self.race_coordinator.is_finished()

    def get_winner(self):
        return self.race_coordinator.get_winner()
