
# Kart-Engine v2.3

import pygame
import sys

from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS, GameState
)
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler


class GameController:

    def __init__(self):
        self.screen = pygame.display.set_mode(
            (WINDOW_WIDTH, WINDOW_HEIGHT)
        )
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.running = True

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()

            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)

    def handle_keydown(self, key):

        if self.model.state == GameState.MENU:
            self.handle_menu_key(key)

    def handle_menu_key(self, key):

        # Menu principal
        if self.model.menu_mode == "main":

            if key == pygame.K_RETURN:
                self.model.menu_mode = "circuits"

            elif key == pygame.K_ESCAPE:
                self.quit()

        # Sélection du circuit
        elif self.model.menu_mode == "circuits":

            if key == pygame.K_RIGHT:
                self.model.selected_circuit_index = (
                    (self.model.selected_circuit_index + 1) % 4
                )

            elif key == pygame.K_LEFT:
                self.model.selected_circuit_index = (
                    (self.model.selected_circuit_index - 1) % 4
                )

            elif key == pygame.K_RETURN:
                circuit_number = (
                    self.model.selected_circuit_index + 1
                )

                self.model.load_circuit(circuit_number)
                self.model.state = GameState.RACING

            elif key == pygame.K_ESCAPE:
                self.model.menu_mode = "main"

    def update(self):

        if self.model.state != GameState.RACING:
            return

        p1_input = self.input_handler.get_inputs(1)
        p2_input = self.input_handler.get_inputs(2)

        if self.model.car is not None:
            self.apply_input(self.model.car, p1_input)

        if self.model.car2 is not None:
            self.apply_input(self.model.car2, p2_input)

        self.model.update()

    def apply_input(self, car, player_input):

        if player_input["accelerate"]:
            car.accelerate()

        if player_input["brake"]:
            if not hasattr(car, "brake_was_pressed"):
                car.brake_was_pressed = False

            if not car.brake_was_pressed:
                car.reverse_mode = car.speed <= 0.05

            car.brake()
            car.brake_was_pressed = True

        else:
            car.brake_was_pressed = False

        if player_input["left"]:
            car.turn_left()

        if player_input["right"]:
            car.turn_right()

    def render(self):
        self.view.draw(self.model)

    def quit(self):
        self.running = False
        pygame.quit()
        sys.exit()
