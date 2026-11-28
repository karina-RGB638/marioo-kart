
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

    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)
        self.title_font = pygame.font.SysFont("Arial", 38, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 20)
        self.winner_font = pygame.font.SysFont("Arial", 42, bold=True)

    def draw(self, model):
        self.screen.fill(COLOR_BG)

        if model.state == GameState.MENU:
            if model.menu_mode == "main":
                self._draw_menu(model)
            else:
                self._draw_circuit_selection(model)

        elif model.state == GameState.RACING:
            self._draw_racing(model)

        pygame.display.flip()

    def _draw_menu(self, model):
        cx = WINDOW_WIDTH // 2

        title = self.title_font.render(
            "KART ENGINE", True, COLOR_ACCENT
        )
        self.screen.blit(title, title.get_rect(center=(cx, 180)))

        self._draw_button("JOUER", cx, 330)
        self._draw_button("QUITTER", cx, 420)

        info = self.small_font.render(
            "Appuie sur ENTREE pour jouer",
            True, COLOR_TEXT
        )
        self.screen.blit(info, info.get_rect(center=(cx, 510)))

    def _draw_button(self, label, cx, y):
        rect = pygame.Rect(cx - 150, y - 28, 300, 56)

        pygame.draw.rect(
            self.screen, COLOR_PANEL, rect, border_radius=10
        )
        pygame.draw.rect(
            self.screen, COLOR_PANEL_BORDER, rect, 2, border_radius=10
        )

        text = self.font.render(label, True, COLOR_ACCENT)
        self.screen.blit(text, text.get_rect(center=rect.center))

    def _draw_circuit_selection(self, model):
        cx = WINDOW_WIDTH // 2

        title = self.title_font.render(
            "CHOISIS TON CIRCUIT", True, COLOR_ACCENT
        )
        self.screen.blit(title, title.get_rect(center=(cx, 140)))

        names = [
            "Circuit 1 - Classique",
            "Circuit 2 - Sinueux",
            "Circuit 3 - Défi",
            "Circuit 4 - Expert"
        ]

        descriptions = [
            "Grande boucle et passage intérieur",
            "Virages et chicane",
            "Glace, terre et raccourci",
            "Circuit complexe avec plusieurs passages"
        ]

        for i, name in enumerate(names):
            y = 240 + i * 95
            rect = pygame.Rect(cx - 280, y - 30, 560, 65)

            selected = i == model.selected_circuit_index

            color = COLOR_ACCENT if selected else COLOR_PANEL_BORDER

            pygame.draw.rect(
                self.screen, COLOR_PANEL, rect, border_radius=10
            )
            pygame.draw.rect(
                self.screen, color, rect, 3, border_radius=10
            )

            text = self.font.render(
                name, True, COLOR_TEXT
            )
            self.screen.blit(
                text, text.get_rect(center=(cx, y - 8))
            )

            desc = self.small_font.render(
                descriptions[i], True, COLOR_TEXT
            )
            self.screen.blit(
                desc, desc.get_rect(center=(cx, y + 15))
            )

        info = self.small_font.render(
            "GAUCHE / DROITE : choisir     ENTREE : jouer     ECHAP : retour",
            True, COLOR_TEXT
        )
        self.screen.blit(info, info.get_rect(center=(cx, 680)))

    def _draw_racing(self, model):
        if model.circuit is None:
            return

        circuit = model.circuit

        for row_idx, row in enumerate(circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(
                    sprite,
                    (col_idx * TILE_SIZE, row_idx * TILE_SIZE)
                )

        for start in model.start_positions:
            self.screen.blit(
                start.get_sprite(),
                (start.col * TILE_SIZE, start.row * TILE_SIZE)
            )

        for checkpoint in circuit.checkpoints:
            self.screen.blit(
                checkpoint.get_sprite(),
                (checkpoint.col * TILE_SIZE, checkpoint.row * TILE_SIZE)
            )

        if circuit.finish_line is not None:
            finish = circuit.finish_line
            self.screen.blit(
                finish.get_sprite(),
                (finish.col * TILE_SIZE, finish.row * TILE_SIZE)
            )

        for boost in circuit.boosts:
            self.screen.blit(
                boost.get_sprite(),
                (boost.col * TILE_SIZE, boost.row * TILE_SIZE)
            )

        if model.car is not None:
            surf, rect = model.car.get_rotated_sprite()
            self.screen.blit(surf, rect)

        if model.car2 is not None:
            surf, rect = model.car2.get_rotated_sprite()
            self.screen.blit(surf, rect)

        self._draw_race_info(model)

    def _draw_race_info(self, model):
        panel = pygame.Surface((300, 85), pygame.SRCALPHA)
        panel.fill((20, 20, 20, 210))
        self.screen.blit(panel, (10, 10))

        laps1 = model.race_coordinator.get_player_laps(1)
        laps2 = model.race_coordinator.get_player_laps(2)

        text1 = self.small_font.render(
            f"Joueur 1 : {laps1}/3 tours",
            True, (255, 255, 255)
        )
        text2 = self.small_font.render(
            f"Joueur 2 : {laps2}/3 tours",
            True, (255, 255, 255)
        )

        self.screen.blit(text1, (20, 20))
        self.screen.blit(text2, (20, 52))

        winner = model.get_winner()

        if winner is not None:
            message = f"JOUEUR {winner} A GAGNE !"
            text = self.winner_font.render(
                message, True, (255, 220, 0)
            )
            rect = text.get_rect(
                center=(WINDOW_WIDTH // 2, 100)
            )

            pygame.draw.rect(
                self.screen,
                (20, 20, 20),
                rect.inflate(40, 30),
                border_radius=12
            )
            self.screen.blit(text, rect)
