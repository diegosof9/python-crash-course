import sys
import pygame
from pygame.sprite import Sprite

class RainDrop(Sprite):


    def __init__(self, rd_grid):

        super().__init__()
        self.screen = rd_grid.screen
        self.settings = rd_grid.settings

        self.image = pygame.image.load('images/raindrop.bmp')
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.y = float(self.rect.y)


    def _check_edge_bottom_screen(self):
          
          screen_rect = self.screen.get_rect()

          if self.rect.top == (screen_rect.bottom + self.rect.height):

            # print(f"Hola {self.rect.y}")

            return True
            # sys.exit()

    
    def update(self):

        self.y += self.settings.raindrop_speed
        self.rect.y = self.y

        """ if self.rect.top == 876:
            
            print(self.rect.height)

            sys.exit() """

        """ if self.rect.y == 876:

            print(f"Hola {self.rect.y}")

            sys.exit() """