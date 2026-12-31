from random import randint


class Die:


    """ A class representing a single die. """
    """ Una clase que representa un solo dado. """

    def __init__(self, num_sides=6):

        """ Assume a six-sided die. """
        """ Suponga un dado de seis lados. """
        self.num_sides = num_sides

    
    def roll(self):

        """ Return a random value between 1 and number of sides. """
        """ Devulve un valor aleatorio entre 1 y el número de lados. """
        return randint(1, self.num_sides)