import sys


import pygame


class EmptyScreen:


    def __init__(self):

        pygame.init()

        self.screen = pygame.display.set_mode((1200, 800))

        pygame.display.set_caption("Test Pantalla")

    
    def run_game(self):

        while True:

            self._check_events()
            self._update_screen()
    

    def _check_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                sys.exit()
            
            elif event.type == pygame.KEYDOWN:

                self._check_keydowns_events(event)


    def _check_keydowns_events(self, event):

        print(event)

        if event.key == pygame.K_q:

            sys.exit()

    
    def _update_screen(self):

        """ Update images on screen, and flip to the new screen. """
        """ Actualizar imágenes en la pantalla y pasar a la nueva pantalla. """
        # Redraw the screen during each pass through the loop.
        # Redibujar la pantalla durante cada paso a través del bucle.
        self.screen.fill((230,230,230))

        # Make the most recently drawn screen visible.
        # Hacer visible la pantalla dibujada más recientemente.
        pygame.display.flip()


if __name__ == '__main__':

    # Make a game instance, and run the game.
    # Cree una instancia de juego, y ejecute el juego.
    ai = EmptyScreen()
    ai.run_game()