class GameStats:


    """ Track statistics for Alien Invasion. """
    """ Seguimiento de estadísticas de Alien Invasion. """
    def __init__(self, ai_game):

        """ Initialize statistics. """
        """ Inicializar estadísticas. """
        self.settings = ai_game.settings
        self.reset_stats()

        """ Start game in an inactive state. """
        """ Iniciar el juego en un estado inactivo. """
        self.game_active = False

        # High score should never be reset.
        # La puntuación más alta nunca debe restablecerse.
        self.high_score = 0


    def reset_stats(self):

        """ Initialize statistics that can change during the game. """
        """ Inicializar estadísticas que pueden cambiar durante el juego. """
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1