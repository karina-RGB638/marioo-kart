
# Kart-Engine v2.3

import pygame


MAPPINGS = {
    # Joueur 1 : ZQSD
    1: {
        pygame.K_z: "accelerate",
        pygame.K_s: "brake",
        pygame.K_q: "left",
        pygame.K_d: "right",
    },

    # Joueur 2 : flèches directionnelles
    2: {
        pygame.K_UP: "accelerate",
        pygame.K_DOWN: "brake",
        pygame.K_LEFT: "left",
        pygame.K_RIGHT: "right",
    },
}


class InputHandler:

    def __init__(self):
        self.mappings = MAPPINGS

    def get_inputs(self, player: int = 1) -> dict:
        mapping = self.mappings.get(player, {})
        keys = pygame.key.get_pressed()

        inputs = {
            "accelerate": False,
            "brake": False,
            "left": False,
            "right": False,
        }

        for key, action in mapping.items():
            if keys[key]:
                inputs[action] = True

        return inputs
