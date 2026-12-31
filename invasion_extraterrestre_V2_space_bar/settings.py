""" A class to store all settings for Alien Invasion. """
""" Una clase para almacenar todas las configuraciones para Alien Invasion. """
class Settings:


    def __init__(self):

        """ Initialize the game's settings. """
        """ Inicializa la configuración del juego. """

        self.screen_width = 1200
        self.screen_height = 800

        # Set the background color.
        # Establecer el color de fondo. (Red, Green, Blue)
        self.bg_color = (230, 230, 230)

        # Ship settings.
        # Configuraciones de la nave.
        self.ship_speed = 2.0

        # Bullet settings.
        # Configuración de las balas.
        self.bullet_speed = 1.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)