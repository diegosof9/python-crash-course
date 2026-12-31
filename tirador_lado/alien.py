import pygame
from pygame.sprite import Sprite


class Alien(Sprite):

    def __init__(self, ai_game):

        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        self.image = pygame.image.load('images/alien.bmp')
        self.rect = self.image.get_rect()
        # print(self.rect)

        self.screen_rect = self.screen.get_rect()
        # print("get_rect(): ", self.screen_rect)
        # print(self.screen_rect.top)

        self.rect.x = self.screen_rect.width - (self.rect.height * 2)
        self.rect.y = self.rect.width
        # print(self.rect.y)
        # print(self.rect.bottom)

        self.y = float(self.rect.y)


    def check_edges(self):

        if (self.rect.bottom >= self.screen_rect.bottom or self.rect.top <= self.screen_rect.top):

            return True
        
    
    def update(self):

        self.y += (self.settings.alien_speed * self.settings.fleet_direction)
        self.rect.y = self.y