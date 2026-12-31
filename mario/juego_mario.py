import sys


import pygame


class Mario:

    def __init__(self):

        pygame.init()

        self.screen = pygame.display.set_mode((1200,800))
        pygame.display.set_caption("Mario Bros")

        self.screen_rect = self.screen.get_rect()
        
        self.image = pygame.image.load('images/mario.bmp') 
        self.rect = self.image.get_rect()

        self.rect.midbottom =  self.screen_rect.midbottom
    
    
    def run_game(self):

        while True:

            for event in pygame.event.get():

                if event.type == pygame.QUIT:

                    sys.exit()
        
            self.screen.fill((255, 255, 255))

            self.blitme()

            pygame.display.flip()
    

    def blitme(self):

        self.screen.blit(self.image, self.rect)


if __name__ == '__main__':

    m = Mario()
    m.run_game()