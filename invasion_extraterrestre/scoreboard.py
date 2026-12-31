import pygame.font

# from pygame.sprite import Group

from ship import Ship


class Scoreboard:


    def __init__(self, ai_game):

        """ Initialize scorekeeping attributes. """
        """ Inicializar atributos de puntuación. """
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats

        """ Font settings for scoring information. """
        """ Configuración de fuentes para información de puntuación. """
        self.text_color = (30, 30, 30)
        self.font = pygame.font.SysFont(None, 48)

        """ Prepare the initial score images. """
        """ Preparar las imágenes de la puntuación inicial. """
        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_ships()

    
    def prep_score(self):

        """ Turn the score into a rendered image. """
        """ Convierte el puntaje en una imagen renderizada. """
        rounded_score = round(self.stats.score, -1)
        score_str = "{:,}".format(rounded_score)
        self.score_image = self.font.render(score_str, True,
                                            self.text_color, self.settings.bg_color)
        
        """ Display the score at the top right of the screen. """
        """ Muestra la puntuación en la parte superior derecha de la pantalla. """
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    
    def prep_high_score(self):

        """ Turn the high score into a rendered image. """
        """ Convierta la puntuación más alta en una imagen renderizada. """
        high_score = round(self.stats.high_score, -1)
        high_score_str = "{:,}".format(high_score)
        self.high_score_image = self.font.render(high_score_str, True,
                                                 self.text_color, self.settings.bg_color)

        """ Center the high score at the top of the screen. """
        """ Centre la puntuación más alta en la parte superior de la pantalla. """
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = self.score_rect.top


    def prep_level(self):

        """ Turn the level into a rendered image. """
        """ Convierte el nivel en una imagen renderizada. """
        level_str = str(self.stats.level)
        self.level_image = self.font.render(level_str, True,
                                       self.text_color, self.settings.bg_color)

        """ Position the level below the score. """
        """ Coloque el nivel debajo de la puntuación. """
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom + 10

    
    def prep_ships(self):

        """ Show how many ships are left. """
        """ Muestra cuantas naves quedan. """
        self.ships = pygame.sprite.Group()

        for ship_number in range(self.stats.ships_left):

            ship = Ship(self.ai_game)
            ship.rect.x = 10 + ship_number * ship.rect.width
            # print(ship.rect.x)
            ship.rect.y = 10
            self.ships.add(ship)

    
    def show_score(self):

        """ Draw scores, level and ships to the screen. """
        """ Dibujar las puntuaciones, el nivel y las naves en la pantalla. """
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.ships.draw(self.screen)


    def check_high_score(self):

        """ Check to see if there's a new high score. """
        """ Comprueba si hay una nueva puntuación alta. """
        if self.stats.score > self.stats.high_score:

            self.stats.high_score = self.stats.score
            self.prep_high_score()