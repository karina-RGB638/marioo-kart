
# Kart-Engine v2.3

import pygame


MAPPINGS = {
    1: {
        pygame.K_UP: "accelerate",
    },
    2: {
        pygame.K_z: "accelerate",
    },
}


class InputHandler:

    def __init__(self):
        self.mappings = MAPPINGS

    def get_inputs(self, player: int = 1) -> dict:
        mapping = self.mappings.get(player, {})
        keys = pygame.key.get_pressed()

        inputs = {
            action: False
            for action in mapping.values()
        }

        for key, action in mapping.items():
            if keys[key]:
                inputs[action] = True

        return inputs
