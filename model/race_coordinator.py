
# Kart-Engine v2.3


class RaceCoordinator:

    def __init__(self, total_laps: int = 3):
        self.total_laps = total_laps

        # Liste des checkpoints du circuit
        self.checkpoints = []

        # Nombre de tours de chaque joueur
        self.player_laps = {}

        # Dernier checkpoint validé par chaque joueur
        self.player_checkpoints = {}

        # Identifiant du gagnant
        self.winner = None

    def register_player(self, player_id: int) -> None:
        """Enregistre un joueur dans la course."""
        self.player_laps[player_id] = 0
        self.player_checkpoints[player_id] = -1

    def pass_checkpoint(
        self,
        player_id: int,
        checkpoint_number: int
    ) -> bool:
        """Valide un checkpoint uniquement dans le bon ordre."""

        if player_id not in self.player_laps:
            return False

        if self.is_finished():
            return False

        expected = self.player_checkpoints[player_id] + 1

        if checkpoint_number != expected:
            return False

        if checkpoint_number >= len(self.checkpoints):
            return False

        self.player_checkpoints[player_id] = checkpoint_number
        return True

    def cross_finish_line(self, player_id: int) -> bool:
        """Valide un tour si tous les checkpoints ont été franchis."""

        if player_id not in self.player_laps:
            return False

        if self.is_finished():
            return False

        # Vérification des checkpoints
        if self.checkpoints:
            last_checkpoint = len(self.checkpoints) - 1

            if self.player_checkpoints[player_id] != last_checkpoint:
                return False

        # Un tour supplémentaire est validé
        self.player_laps[player_id] += 1

        # Réinitialisation des checkpoints pour le tour suivant
        self.player_checkpoints[player_id] = -1

        # Détection du gagnant
        if self.player_laps[player_id] >= self.total_laps:
            self.winner = player_id

        return True

    def get_player_laps(self, player_id: int) -> int:
        """Retourne le nombre de tours d'un joueur."""
        return self.player_laps.get(player_id, 0)

    def is_finished(self) -> bool:
        """Indique si un joueur a gagné."""
        return self.winner is not None

    def get_winner(self):
        """Retourne le numéro du joueur gagnant."""
        return self.winner
