import sys
import pygame
from settings import Settings
from raindrop import RainDrop


class RainDrops:


    def __init__(self):

        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        
        pygame.display.set_caption("RainDrops")

        self.rains = pygame.sprite.Group()

        self._create_raindrop_grid()

    
    def run_game(self):

        while(True):

            self._check_events()
            self.rains.update()
            # self._update_raindrops()
            self._update_screen()

    
    def _check_events(self):
        
        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                sys.exit()

            elif event.type == pygame.KEYDOWN:

                self._check_keydowns_events(event)
                
    
    def _check_keydowns_events(self, event):

        if event.key == pygame.K_q:

            sys.exit()
        
        """    elif event.key == pygame.K_RIGHT:

            self._create_other_grid() """


    def _update_raindrops(self):

        self._check_edge_grid()

        self.rains.update()
    

    def _create_raindrop_grid(self):

        raindrop = RainDrop(self)
        raindrop_width, raindrop_height = raindrop.rect.size
        available_space_x = self.settings.screen_width -  raindrop_width
        number_raindrop_x = available_space_x // (2 * raindrop_width)

        available_space_y = self.settings.screen_height
        number_rows = available_space_y // (2 * raindrop_height)

        for row_number in range(number_rows):

            for raindrop_number in range(number_raindrop_x):

                self._create_raindrop(raindrop_number, row_number)


    def _create_raindrop(self, raindrop_number, row_number):

        raindrop = RainDrop(self)
        raindrop_width, raindrop_height = raindrop.rect.size
        raindrop.rect.x = raindrop_width + 2 * raindrop_width * raindrop_number
        
        raindrop.y = 2 * raindrop.rect.height * row_number
        raindrop.rect.y = raindrop.y

        self.rains.add(raindrop)


    def _check_edge_grid(self):

        for rain in self.rains.sprites():

            if rain._check_edge_bottom_screen():

                self._create_other_grid()
                break


    def _create_other_grid(self):

        # self._create_raindrop_grid()
        self._create_other_row_raindrop()


    def _create_other_row_raindrop(self):

        raindrop = RainDrop(self)
        raindrop_width, raindrop_height = raindrop.rect.size
        available_space_x = self.settings.screen_width -  raindrop_width
        number_raindrop_x = available_space_x // (2 * raindrop_width)

        for rain in range(number_raindrop_x):

            raindrop = RainDrop(self)
            raindrop.rect.x = raindrop_width + 2 * raindrop_width * number_raindrop_x
            self.rains.add(raindrop)


    def _update_screen(self):

        self.screen.fill(self.settings.bg_color)

        self.rains.draw(self.screen)

        pygame.display.flip()


if __name__ == '__main__':

    rd = RainDrops()
    rd.run_game()