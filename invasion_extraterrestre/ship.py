import pygame

from pygame.sprite import Sprite


""" A class to manage the ship. """
""" Una clase para manejar la nave. """
class Ship(Sprite):


    def __init__(self, ai_game):

        """ Initialize the ship and set its starting position. """
        """ Inicializar la nave y establecer su posición inicial. """
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        """ Load the ship images and get its rect. """
        """ Carge las imágenes de la nave y obtenga su rect. """
        self.image = pygame.image.load('images/ship.bmp')
        self.rect = self.image.get_rect()

        # print(self.rect)

        """ Start each new ship at the bottom center of the screen. """
        """ Comience cada nueva nave en la parte inferior central de la pantalla. """
        self.rect.midbottom  = self.screen_rect.midbottom
        # print(self.rect)
        
        # Store a decimal value for the ship's horizontal position.
        # Almacene un valor decimal para la posición horizontal de la nave.
        self.x = float(self.rect.x)

        # print(f"rect: {self.rect}")
        # print(self.x)
                
        # Movement flag.
        # Bandera de movimiento.
        self.moving_right = False
        self.moving_left = False

        # print(self.screen_rect.right)
        # print(self.screen_rect.left)

        # print(f"Total Naves Espaciales: {self.settings.ship_limit}")
    
    
    def update(self):

        """ Update the ship's position based on the movement flag. """
        """ Actualiza la posición de la nave en función de la bandera de movimiento. """

        # Update the ship's x value, not rect.
        # Actualice el valor x de la nave, no rect.
        if self.moving_right and (self.rect.right < self.screen_rect.right):

            # self.rect.x += 1.5
            self.x += self.settings.ship_speed
            # print(self.x)
            # print(self.rect.right)
        
        if self.moving_left and self.rect.left > 0:
            
            # self.rect.x -= 1.5
            self.x -= self.settings.ship_speed
            # print(self.x)

        # Update rect object from self.x.
        # Actualizar objeto rect desde self.x.
        self.rect.x = self.x

    
    def blitme(self):

        """ Draw the ship at its current location. """
        """ Dibuja la nave en su ubicación actual. """
        self.screen.blit(self.image, self.rect)

    
    def center_ship(self):

        """ Center the ship on the screen. """
        """ Centra la nave en la pantalla. """
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)