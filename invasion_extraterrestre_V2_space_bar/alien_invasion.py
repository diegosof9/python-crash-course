# Import the modules.
# Importar los módulos.

# Contains functionalities to exit the game.
# Contiene funcionalidades para salir del juego.
import sys


# Contains functionalities that we need to create a game.
# Contiene funcionalidades que necesitamos para crear un juego.
import pygame


# Contains the game settings.
# Contiene las configuraciones del juego.
from settings import Settings

from ship import Ship

from bullet import Bullet


""" Overall class to manage game assets and behavior. """
""" Clase general para administrar los elementos y el comportamiento del juego. """
class AlienInvasion:


    def __init__(self):

        """ Initialize the game, and create game resources. """
        """ Inicializa el juego, y crea recursos del juego. """
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        # self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        # self.settings.screen_width = self.screen.get_rect().width
        # self.settings.screen_height = self.screen.get_rect().height
        pygame.display.set_caption("Alien Invasion")

        # Instance variable.
        # Self refers to the AlienInvasion object.
        self.ship = Ship(self)

        self.bullet = Bullet(self)

       
    def run_game(self):

        """ Start the main loop for the game. """
        """ Iniciar el bucle principal para el juego. """
        while True:

            self._check_events()
            self.ship.update()
            self.bullet.fire_bullet(self)
            self.bullet.bullets.update()
            self._update_screen()
                       
            # print(self.ship.rect.right)
    
    
    def _check_events(self):

        """ Respond to keypresses and mouse events. """
        """ Responder a las pulsaciones de teclas y eventos del ratón. """
        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                sys.exit()

            elif event.type == pygame.KEYDOWN:
                
                self._check_keydown_events(event)
                
            elif event.type == pygame.KEYUP:

                self._check_keyup_events(event)
    

    def _check_keydown_events(self, event):

        """ Respond to keypresses. """
        """ Responder a las pulsaciones de teclas. """
        if event.key == pygame.K_RIGHT:
            
            self.ship.moving_right = True
            # print(event)

        elif event.key == pygame.K_LEFT:

            self.ship.moving_left = True

        elif event.key == pygame.K_SPACE:
            
            self.bullet.space_bar = True
        
        elif event.key == pygame.K_q:

            sys.exit()
    

    def _check_keyup_events(self, event):

        """ Respond to key releases. """
        """ Responder a tecla sin oprimir. """
        if event.key == pygame.K_RIGHT:

            self.ship.moving_right = False

        elif event.key == pygame.K_LEFT:

            self.ship.moving_left = False
        
        elif event.key == pygame.K_SPACE:
            
            self.bullet.space_bar = False

    
    # def _fire_bullet(self):

    #     """ Create a new bullet and add it to the bullets group. """
    #     """ Cree una nueva bala y agréguela al grupo de balas. """
    #     new_bullet = Bullet(self)
    #     self.bullets.add(new_bullet)

    
    def _update_screen(self):

        """ Update images on the screen, and flip to the new screen. """
        """ Actualizar imágenes en la pantalla y cambie a la nueva pantalla. """
        # Redraw the screen during each pass through the loop.
        # Redibujar la pantalla durante cada paso a través del bucle.
        self.screen.fill(self.settings.bg_color)

        # Draw the ship.
        # Dibujar la nave.
        self.ship.blitme()

        for bullet in self.bullet.bullets.sprites():

            bullet.draw_bullet()

        # Make the most recently drawn screen visible.
        # Hacer visible la pantalla dibujada más recientemente.
        pygame.display.flip()


if __name__ == '__main__':

    # Make a game instance, and run the game.
    # Cree una instancia de juego, y ejecute el juego.
    AlienInvasion().run_game()
    # ai.run_game()