
# Kart-Engine v2.3

import pygame
from constants import (
    WINDOW_WIDTH, TILE_SIZE,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT,
    COLOR_PANEL, COLOR_PANEL_BORDER,
    GameState
)
from model.game_model import GameModel


class GameView:

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)
        self.small_font = pygame.font.SysFont("Arial", 20)
        self.winner_font = pygame.font.SysFont("Arial", 42, bold=True)

    def draw(self, model: GameModel) -> None:
        self.screen.fill(COLOR_BG)

        if model.state == GameState.MENU:
            self._draw_menu(model)

        elif model.state == GameState.RACING:
            self._draw_racing(model)

        pygame.display.flip()

    def _draw_menu(self, model: GameModel) -> None:
        cx = WINDOW_WIDTH // 2

        title_surf = self.font.render(
            "Jeu de course 2D", True, COLOR_ACCENT
        )
        self.screen.blit(
            title_surf,
            title_surf.get_rect(center=(cx, 160))
        )

        options = [
            ("JOUER (Enter)", GameState.RACING),
            ("QUITTER (Escape)", None)
        ]

        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)

            pygame.draw.rect(
                self.screen, COLOR_PANEL, rect, border_radius=8
            )
            pygame.draw.rect(
                self.screen, COLOR_PANEL_BORDER,
                rect, 2, border_radius=8
            )

            text_surf = self.font.render(
                label, True,
                COLOR_ACCENT if i == 0 else COLOR_TEXT
            )
            self.screen.blit(
                text_surf,
                text_surf.get_rect(center=rect.center)
            )

    def _draw_racing(self, model: GameModel) -> None:
        if model.circuit is None:
            return

        circuit = model.circuit

        # Afficher le terrain
        for row_idx, row in enumerate(circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(
                    sprite,
                    (col_idx * TILE_SIZE, row_idx * TILE_SIZE)
                )

        # Afficher les positions de départ
        for start in model.start_positions:
            self.screen.blit(
                start.get_sprite(),
                (start.col * TILE_SIZE, start.row * TILE_SIZE)
            )

        # Afficher les checkpoints
        for checkpoint in circuit.checkpoints:
            self.screen.blit(
                checkpoint.get_sprite(),
                (checkpoint.col * TILE_SIZE, checkpoint.row * TILE_SIZE)
            )

        # Afficher la ligne d'arrivée
        if circuit.finish_line is not None:
            finish = circuit.finish_line
            self.screen.blit(
                finish.get_sprite(),
                (finish.col * TILE_SIZE, finish.row * TILE_SIZE)
            )

        # Afficher les boosts
        for boost in circuit.boosts:
            self.screen.blit(
                boost.get_sprite(),
                (boost.col * TILE_SIZE, boost.row * TILE_SIZE)
            )

        # Afficher les voitures
        if model.car is not None:
            surf, rect = model.car.get_rotated_sprite()
            self.screen.blit(surf, rect)

        if model.car2 is not None:
            surf, rect = model.car2.get_rotated_sprite()
            self.screen.blit(surf, rect)

        # Afficher les informations de course
        self._draw_race_info(model)

    def _draw_race_info(self, model: GameModel) -> None:
        # Fond du panneau
        panel = pygame.Surface((300, 85), pygame.SRCALPHA)
        panel.fill((20, 20, 20, 210))
        self.screen.blit(panel, (10, 10))

        # Nombre de tours du joueur 1
        laps1 = model.race_coordinator.get_player_laps(1)
        text1 = self.small_font.render(
            f"Joueur 1 : {laps1}/3 tours",
            True, (255, 255, 255)
        )
        self.screen.blit(text1, (20, 20))

        # Nombre de tours du joueur 2
        laps2 = model.race_coordinator.get_player_laps(2)
        text2 = self.small_font.render(
            f"Joueur 2 : {laps2}/3 tours",
            True, (255, 255, 255)
        )
        self.screen.blit(text2, (20, 52))

        # Afficher le gagnant
        winner = model.get_winner()

        if winner is not None:
            message = f"JOUEUR {winner} A GAGNE !"

            text = self.winner_font.render(
                message, True, (255, 220, 0)
            )

            rect = text.get_rect(
                center=(WINDOW_WIDTH // 2, 100)
            )

            background = rect.inflate(40, 30)
            pygame.draw.rect(
                self.screen,
                (20, 20, 20),
                background,
                border_radius=12
            )

            self.screen.blit(text, rect)
