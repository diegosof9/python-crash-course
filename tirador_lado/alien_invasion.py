import sys
import pygame

from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from random import randint


class AlienInvasion:


    def __init__(self):

        pygame.init()

        self.settings = Settings()
        
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        self.screen_rect = self.screen.get_rect()

        # print(self.screen_rect.right)

        pygame.display.set_caption("Alien Invasion")

        self.ship = Ship(self)
    
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self._create_fleet()

        self.total_extraterrestres = len(self.aliens)


    def run_game(self):

        while True:

            self._check_events()
            self.ship.update()
            self._update_bullets()
            self._update_aliens()
            self._update_screen()

    
    def _check_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                sys.exit()
            
            elif event.type == pygame.KEYDOWN:

                self._check_keydown_events(event)
            
            elif event.type == pygame.KEYUP:

                self._check_keyup_events(event)
    

    def _check_keydown_events(self, event):

        if event.key == pygame.K_UP:

            self.ship.moving_top = True

        elif event.key == pygame.K_DOWN:

            self.ship.moving_down = True

        elif event.key == pygame.K_SPACE:

            self._fire_bullet()

        elif event.key == pygame.K_q:

            sys.exit() 

    
    def _check_keyup_events(self, event):

        if event.key == pygame.K_UP:

            self.ship.moving_top = False

        elif event.key == pygame.K_DOWN:

            self.ship.moving_down = False


    def _fire_bullet(self):

        if len(self.bullets) < self.settings.bullet_allowed:

            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    
    def _update_bullets(self):

        self.bullets.update()

        for bullet in self.bullets.copy():

            if bullet.rect.right >= self.screen_rect.right:

                self.bullets.remove(bullet)
            
            # print(len(self.bullets))
                
        self._check_bullet_alien_collisions()
                
    
    def _check_bullet_alien_collisions(self):    
        
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
        
        total_extraterrestres_derribados = self.total_extraterrestres - len(self.aliens)

        print(f"Extraterrestres derribados: {total_extraterrestres_derribados}")

        if len(self.aliens) == 0:

            self.bullets.empty()
            self._create_fleet()            


    def _update_aliens(self):

        self._check_fleet_edges()

        self.aliens.update()
        

    def _create_fleet(self):

        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        available_space_y = self.settings.screen_height - (2 * alien_width)
        number_aliens_y = available_space_y // (2 * alien_width)


        ship_height = self.ship.rect.height
        available_space_x = (self.settings.screen_width -
                             (6 * alien_height) - ship_height)
        number_columns = available_space_x // (2 * alien_height)


        for row_number in range(number_columns):

            for alien_number in range(number_aliens_y):

                self._create_alien(alien_number, row_number)

    
    def _create_alien(self, alien_number, row_number):

        """ Create an alien and place it in the row. """
        """ Crea un alienígena y colócalo en la fila. """
        alien = Alien(self)
        # alien_width = alien.rect.width
        alien_width, alien_height = alien.rect.size        
        alien.rect.x = alien.screen_rect.width - ((alien.rect.width * 2) + (2 * alien.rect.width) * row_number)
        # alien.rect.y = alien.rect.height + 2 * alien.rect.height * row_number
        alien.y = alien_width + 2 * alien_width * alien_number
        alien.rect.y = alien.y
        # print(f"Nave Coordenada x: {alien.rect.x}, Nave Coordenada y: {alien.rect.y}")
        print(f"Nave Top: {alien.rect.top}, Nave Bottom: {alien.rect.bottom}")


        # Ubicar a los extraterrestres de forma aleatoria.
        alien.rect.x += randint(-40, 20)
        alien.rect.y += randint(-40, 20)
        

        self.aliens.add(alien)

    
    def _check_fleet_edges(self):

        for alien in self.aliens.sprites():

            if alien.check_edges():

                self._change_fleet_direction()

                break
    

    def _change_fleet_direction(self):

        for alien in self.aliens.sprites():

            alien.rect.x -= self.settings.fleet_drop_speed
        
        self.settings.fleet_direction *= -1

       
    def _update_screen(self):

        self.screen.fill(self.settings.bg_color)

        self.ship.blitme()

        for bullet in self.bullets.sprites():

            bullet.draw_bullet()

        self.aliens.draw(self.screen)

        pygame.display.flip()


if __name__ == '__main__':

    ai = AlienInvasion()
    ai.run_game()