# Import the modules.
# Importar los módulos.

# Contains functionalities to exit the game.
# Contiene funcionalidades para salir del juego.
import sys
from time import sleep

# Contains functionalities that we need to create a game.
# Contiene funcionalidades que necesitamos para crear un juego.
import pygame


# Contains the game settings.
# Contiene las configuraciones del juego.
from settings import Settings

from game_stats import GameStats

from ship import Ship

from bullet import Bullet

from alien import Alien

from button import Button

from scoreboard import Scoreboard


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

        # Create an instance to store game statistics,
        # and create a scoreboard.
        # Crear una instancia para almacenar estadísticas del juego.
        # y crear un marcador.
        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        # 'Self' refers to the AlienInvasion object.
        # 'Self' se refiere al objeto AlienInvasion.
        self.ship = Ship(self)

        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()

        """ Make the Play button. """
        """ Haz el botón Jugar. """
        self.play_button = Button(self, "Play")

       
    def run_game(self):

        """ Start the main loop for the game. """
        """ Iniciar el bucle principal para el juego. """
        while True:

            self._check_events()

            if self.stats.game_active:
                
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
                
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

            elif event.type == pygame.MOUSEBUTTONDOWN:

                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)
    

    def _check_play_button(self, mouse_pos):

        """ Start a new game when the player clicks Play. """
        """ Comienza un nuevo juego cuando el jugador hace clic en Play. """
        """  print(mouse_pos)
        print(self.play_button.rect) """

        button_clicked = self.play_button.rect.collidepoint(mouse_pos) #Devuelve un valor booleano y lo almacena en la variable button_clicked

        if  button_clicked and not self.stats.game_active:

            print(f"Total Naves Espaciales: {self.settings.ship_limit}")

            """ Reset the game settings. """
            """ Restablecer la configuración del juego. """
            self.settings.initialize_dynamic_settings()

            """ Reset the game statistics. """
            """ Restablecer las estadísticas del juego. """
            self.stats.reset_stats()
            self.stats.game_active = True
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_ships()

            """ Get rid of any remaining aliens and bullets. """
            """ Deshazte de los extraterrestres y las balas restantes. """
            self.aliens.empty()
            self.bullets.empty()

            """ Create a new fleet and center the ship. """
            """ Crea una nueva flota y centra la nave. """
            self._create_fleet()
            self.ship.center_ship()

            # Hide the mouse cursor.
            # Oculta el cursor del mouse.
            pygame.mouse.set_visible(False)


    def _start_game(self):

        if  not self.stats.game_active:

            print(f"Total Naves Espaciales: {self.settings.ship_limit}")

            """ Reset the game settings. """
            """ Restablecer la configuración del juego. """
            self.settings.initialize_dynamic_settings()

            """ Reset the game statistics. """
            """ Restablecer las estadísticas del juego. """
            self.stats.reset_stats()
            self.stats.game_active = True
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_ships()

            """ Get rid of any remaining aliens and bullets. """
            """ Deshazte de los extraterrestres y las balas restantes. """
            self.aliens.empty()
            self.bullets.empty()

            """ Create a new fleet and center the ship. """
            """ Crea una nueva flota y centra la nave. """
            self._create_fleet()
            self.ship.center_ship()

            # Hide the mouse cursor.
            # Oculta el cursor del mouse.
            pygame.mouse.set_visible(False)


    def _check_keydown_events(self, event):

        """ Respond to keypresses. """
        """ Responder a las pulsaciones de teclas. """
        if event.key == pygame.K_RIGHT:
            
            self.ship.moving_right = True
            # print(event)

        elif event.key == pygame.K_LEFT:

            self.ship.moving_left = True

        elif event.key == pygame.K_SPACE and self.stats.game_active:
            
            self._fire_bullet()
        
        elif event.key == pygame.K_q:

            sys.exit()
        
        elif event.key == pygame.K_p:

            self._start_game()
    

    def _check_keyup_events(self, event):

        """ Respond to key releases. """
        """ Responder a tecla sin oprimir. """
        if event.key == pygame.K_RIGHT:

            self.ship.moving_right = False

        elif event.key == pygame.K_LEFT:

            self.ship.moving_left = False

    
    def _fire_bullet(self):

        """ Create a new bullet and add it to the bullets group. """
        """ Cree una nueva bala y agréguela al grupo de balas. """
        if len(self.bullets) < self.settings.bullet_allowed:
            
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
    

    def _update_bullets(self):

        """ Update position of bullets and get rid of old bullets. """
        """ Actualice la posición de las balas y elimine las balas viejas. """
        self.bullets.update()

        """ Get rid of bullets that have disappeared. """
        """ Deshacerse de las balas que han desaparecido. """
        for bullet in self.bullets.copy():

            if bullet.rect.bottom <= 0:

                self.bullets.remove(bullet)
            
            # print(len(self.bullets))

        self._check_bullet_alien_collisions()

    
    def _check_bullet_alien_collisions(self):

        """ Check for any bullets that have hit aliens. If so, get rid of the bullet and the alien. """
        """ Verifique si hay balas que hayan golpeado a los extraterrestres. Si es así, deshazte de la bala y del alienígena. """
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)

        """ if collisions:
            print(collisions) """

        if collisions:
            
            for aliens in collisions.values():
                
                self.stats.score += self.settings.alien_points * len(aliens)

            self.sb.prep_score()
            self.sb.check_high_score()

        # if not self.aliens:
        if len(self.aliens) == 0:

            # Destroy existing bullets and create new fleet.
            # Destruye las balas existentes y crea una nueva flota.
            self.bullets.empty()
            self._create_fleet()
            self.settings.increase_speed()
            
            # Increase level.
            # Aumentar el nivel.
            self.stats.level += 1
            self.sb.prep_level()


    def _update_aliens(self):

        """ Check if the fleet is at an edge, then update the positions
        of all aliens in the fleet. """
        """ Verifique si la flota está en un borde, luego actualice las posiciones
        de todos los extraterrestres en la flota. """
        self._check_fleet_edges()

        # Update the positions of all aliens in the fleet.
        # Acutualiza las posiciones de todos los extraterrestres de la flota.
        self.aliens.update()

        # Look for alien-ship collisions.
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        
        """ Look for aliens hitting the bottom of the screen. """
        """ Busque extraterrestres que lleguen a la parte inferior de la pantalla. """
        self._check_aliens_bottom()

        
    def _create_fleet(self):

        """ Create the fleet of aliens. """
        """ Crea la flota de alienígenas. """
        # Create an alien and find the number of aliens in a row.
        # Crea un extraterrestre y encuentra el número de extraterrestres en una fila.
        """ Spacing between each alien is equal to one alien width. """
        """ El espacio entre cada alienígena es igual al ancho de un alienígena. """
        alien = Alien(self)
        # alien_width = alien.rect.width
        alien_width, alien_height = alien.rect.size
        available_space_x = self.settings.screen_width - (2 * alien_width)
        number_aliens_x = available_space_x // (2 * alien_width)

        # Determine the number of rows of aliens that fit on the screen.
        # Determina el número de extraterrestres que caben en la pantalla.
        ship_height = self.ship.rect.height
        available_space_y = (self.settings.screen_height -
                             (3 * alien_height) - ship_height)
        number_rows = available_space_y // (2 * alien_height)

        # Create the first row of aliens.
        # Crea la primera fila de extraterrestres.
        """ for alien_number in range(number_aliens_x):

            self._create_alien(alien_number) """
        
        # Create the full fleet of aliens.
        # Crea la flota completa de extraterrestres.
        for row_number in range(number_rows):

            for alien_number in range(number_aliens_x):

                self._create_alien(alien_number, row_number)

    
    def _create_alien(self, alien_number, row_number):

        """ Create an alien and place it in the row. """
        """ Crea un alienígena y colócalo en la fila. """
        alien = Alien(self)
        # alien_width = alien.rect.width
        alien_width, alien_height = alien.rect.size
        alien.x = alien_width + 2 * alien_width * alien_number
        alien.rect.x = alien.x
        alien.rect.y = alien.rect.height + 2 * alien.rect.height * row_number
        # print(alien.rect.y)
        # print(f"Nave Top: {alien.rect.top}, Nave Bottom: {alien.rect.bottom}")
        self.aliens.add(alien)


    def _check_fleet_edges(self):

        """ Respond appropriateky in any aliens have reached an adege. """
        """ Responda apropiadamente si algún extraterrestre ha alcanzado un límite. """
        for alien in self.aliens.sprites():

            if alien.check_edges():

                self._change_fleet_direction()        
                """ Cuando encuentre un alien que haya llegado a alguno de los dos límites (izquierdo-derecho) 
                cambia la dirección y rompe el for. """
                break

        
    def _change_fleet_direction(self):
    
        """ Drop the entire fleet and change the fleet's direction. """
        """ Suelta toda la flota y cambia la dirección de la flota. """
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

        
    def _update_screen(self):

        """ Update images on the screen, and flip to the new screen. """
        """ Actualizar imágenes en la pantalla y cambie a la nueva pantalla. """
        
        # Redraw the screen during each pass through the loop.
        # Redibujar la pantalla durante cada paso a través del bucle.
        self.screen.fill(self.settings.bg_color)

        # Draw the ship at its current location.
        # Dibuja la nave en su ubicación actual.
        self.ship.blitme()

        for bullet in self.bullets.sprites():

            bullet.draw_bullet()

        self.aliens.draw(self.screen)

        """ Draw the score information. """
        """ Dibujar la información de la puntuación. """
        self.sb.show_score()

        """ Draw the play button if the game is inactive. """
        """ Dibuja el botón Play si el juego está inactivo. """
        if not self.stats.game_active:
            # print(self.stats.game_active)
            self.play_button.draw_button()
        
        # print(self.stats.game_active)

        # Make the most recently drawn screen visible.
        # Hacer visible la pantalla dibujada más recientemente.
        pygame.display.flip()
    

    def _ship_hit(self):

        if self.stats.ships_left > 0:
                        
            """ Respond to the ship being hit by an alien. """
            """ Responder a la nave siendo golpeada por un extraterrestre. """

            # Decrement ships_left, and update scoreboard.
            # Decrementar ships_left, y actualizar el marcador.
            self.stats.ships_left -= 1
            self.sb.prep_ships()

            # Get rid of any remaining aliens and bullets.
            # Deshazte de los extraterrestres y las balas restantes.
            self.aliens.empty()
            self.bullets.empty()

            # Create a new fleet and center the ship.
            # Crea una nueva flota y centra la nave.
            self._create_fleet()
            self.ship.center_ship()

            # Pause.
            # Pausa.
            sleep(0.5)            

            print(f"Total Naves Espaciales: {self.stats.ships_left}")
        
        else:

            self.stats.game_active = False
            pygame.mouse.set_visible(True)


    def _check_aliens_bottom(self):

        """ Check if any aliens have reached the bottom of the screen. """
        """ Comprueba si algún extraterrestre ha llegado al final de la pantalla. """
        screen_rect = self.screen.get_rect()

        for alien in self.aliens.sprites():
            if alien.rect.bottom >= screen_rect.bottom:

                """ Treat this the same as if the ship got hit. """
                """ Trate esto de la misma manera que si la nave fuera impactada. """
                self._ship_hit()
                break


if __name__ == '__main__':

    # Make a game instance, and run the game.
    # Cree una instancia de juego, y ejecute el juego.
    ai = AlienInvasion()
    ai.run_game()
    # AlienInvasion().run_game()