import pygame
from pygame.sprite import Sprite


""" A class to represent a single alien in the fleet. """
""" Una clase para representar a un solo alienígena en la flota. """
class Alien(Sprite):

    
    def __init__(self, ai_game):

        """ Initialize the alien and set its starting position. """
        """ Inicialice el alienígena y establezca su posición inicial. """
        super().__init__() # Super hace referencia a la clase padre, en este caso inicializa el constructor de la clase Sprite.
        self.screen = ai_game.screen # Se asigna el valor de screen de la instancia de alien_invasion.
        self.settings = ai_game.settings # Se asigna el valor de settings de la instancia de alien_invasion.

        # Load the alien image and set its rect attribute.
        # Cargue la imagen alienígena y establezca su atributo rect.
        self.image = pygame.image.load('images/alien.bmp')
        self.rect = self.image.get_rect()
        # print(self.rect)

        """ Start each new alien near the top left of the screen. """
        """ Comienza cada nuevo alienígena cerca de la parte superior izquierda de la pantalla. """
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        """ Store the alien's exact horizontal position. """
        """ Almacena la posición horizontal exacta del alienígena. """
        self.x =  float(self.rect.x)


    def check_edges(self):

        """ Return True if alien is at edge of screen. """
        """ Devuelve True si el extraterrestre está en el borde de la pantalla. """
        screen_rect = self.screen.get_rect()

        if (self.rect.right >= screen_rect.right or self.rect.left <= 0):
            """   print("///////////////////////////////////")
            print(f"This is left side: ",self.rect.left)
            print(f"This is right side: ",self.rect.right)
            print("-----------------------------------")
            print(f"This is y: ",self.rect.y)
            print(f"This is x: ",self.rect.x)
            print("///////////////////////////////////") """
            return True
    
    
    def update(self):

        # Move the alien to the right.
        # Mueve al extraterrestre a la derecha.
        self.x += (self.settings.alien_speed * self.settings.fleet_direction)
        self.rect.x = self.x