""" A class to store all settings for Alien Invasion. """
""" Una clase para almacenar todas las configuraciones para Alien Invasion. """
class Settings:


    def __init__(self):

        """ Initialize the game's settings. """
        """ Inicializa la configuración del juego. """

        """ Initialize the game's static settings. """
        """ Inicializa la configuración estática del juego. """
        
        # Screen settings.
        # Ajustes de pantalla.
        self.screen_width = 1200
        self.screen_height = 800

        # Set the background color.
        # Establecer el color de fondo. (Red, Green, Blue)
        self.bg_color = (230, 230, 230)

        # Ship settings.
        # Configuraciones de la nave.
        self.ship_limit = 5

        # Bullet settings.
        # Configuración de las balas.
        self.bullet_width = 3
        self.bullet_height = 12
        self.bullet_color = (0, 0, 255)
        self.bullet_allowed = 4

        # Alien settings.
        # Configuración extraterrestre.
        self.fleet_drop_speed = 0.1
       
        # How quickly the game speeds up.
        # Que tan rápido se acelera el juego.
        self.speedup_scale = 1.1

        # How quickly the alien point values increase.
        # Qué tan rápido aumentan los valores de puntos extraterrestres.
        self.score_scale = 1.5

        self.initialize_dynamic_settings()

    
    def initialize_dynamic_settings(self):

        """ Initialize settings that change throughout the game. """
        """ Inicializa configuraciones que cambian a lo largo del juego. """
        self.ship_speed = 3.0
        self.bullet_speed = 2.0
        self.alien_speed = 0.2

        # Scoring.
        # Puntuación.
        self.alien_points = 50

        # fleet_direction of 1 represents right; -1 represents left.
        # fleet_direction de 1 representa la derecha; -1 representa a la izquierda.
        self.fleet_direction = 1

    
    def increase_speed(self):

        """ Increase speed settings and alien point values. """
        """ Aumente la configuración de velocidad y valores de puntos extraterrestres. """
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale

        self.alien_points = int(self.alien_points * self.score_scale)
        print(self.alien_points)