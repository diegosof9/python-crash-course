import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):

    """ A class to manage bullets fired from the ship. """
    """ Una clase para manejar las balas disparadas desde la nave. """

    def __init__(self, ai_game):

        """ Create a bullet object at the ship's current position. """
        """ Crea un objeto de bala en la posición actual de la nave. """
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color

        self.bullets = pygame.sprite.Group()

        # Create a bullet rect at (0, 0) and then set correct position.
        # Cree un rectángulo de bala en (0, 0) y luego estableza la posición correcta.
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width, self.settings.bullet_height)
        self.rect.midtop = ai_game.ship.rect.midtop

        """ Store the bullet's position as a decimal value. """
        """ Almacene la posición de la balas como un valor decimal. """
        self.y = float(self.rect.y)

        self.space_bar = False

    def update(self):

        """ Move the bullet up the screen. """
        """ Mueve la bala hacia arriba en la pantalla. """

        # Update the decimal position of the bullet.
        # Actualizar la posición decimal de la bala.
        self.y -= self.settings.bullet_speed

        # Update the rect position.
        # Actualice la posición rect.
        self.rect.y = self.y

    def draw_bullet(self):

        """ Draw the bullet to the screen. """
        """ Dibuja la bala en la pantalla. """
        pygame.draw.rect(self.screen, self.color, self.rect)


    def fire_bullet(self, ai_game):

        if self.space_bar:

            """ Create a new bullet and add it to the bullets group. """
            """ Cree una nueva bala y agréguela al grupo de balas. """
            new_bullet = Bullet(ai_game)
            self.bullets.add(new_bullet)