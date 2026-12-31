import sys
import pygame
from settings import Settings
from raindrop import Raindrop


class SteadyRain:


    def __init__(self):

        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Steady Rain")

        self.rains = pygame.sprite.Group()
        self._create_drops()
    
    
    def run_game(self):

        while True:

            self._check_events()
            self._update_raindrops()
            self._update_screen()

    
    def _check_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                sys.exit()

            elif event.type == pygame.KEYDOWN:

                self._check_keydown_events(event)

    
    def _check_keydown_events(self, event):

        if event.key == pygame.K_q:

            sys.exit()

    
    def _create_drops(self):

        drop = Raindrop(self)
        drop_widht, drop_height = drop.rect.size
        available_space_x = self.settings.screen_width - drop_widht

        self.number_drops_x = available_space_x // (2 * drop_widht)

        available_space_y = self.settings.screen_height
        number_rows = available_space_y // (2 * drop_height)

        for row_number in range(number_rows):

            self._create_row(row_number)

        
    def _create_row(self, row_number):

        for drop_number in range(self.number_drops_x):

            self._create_drop(drop_number, row_number)

    
    def _create_drop(self, drop_number, row_number):

        drop = Raindrop(self)
        drop_width, drop_height = drop.rect.size
        drop.rect.x = drop_width + 2 * drop_width * drop_number
        drop.y = 2 * drop.rect.height * row_number
        drop.rect.y = drop.y
        self.rains.add(drop)

    
    def _update_raindrops(self):

        self.rains.update()

        make_new_drops = False
        for drop in self.rains.copy():

            if drop.check_dissapeared():

                self.rains.remove(drop)
                make_new_drops = True
        
        if make_new_drops:

            self._create_row(0)

    
    def _update_screen(self):

        self.screen.fill(self.settings.bg_color)

        self.rains.draw(self.screen)

        pygame.display.flip()

    
if __name__ == '__main__':

    rd_game = SteadyRain()
    rd_game.run_game()