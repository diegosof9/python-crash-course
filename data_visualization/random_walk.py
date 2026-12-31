import matplotlib.pyplot as plt

from random import choice


""" A class to generate random walks. """
""" Una clase para generar paseos aleatorios. """
class RandomWalk:


    def __init__(self, num_points=1000):

        """ Initialize attributes of a walk. """
        """ Inicializar atributos de una caminata. """
        self.num_points = num_points

        # All walks start at (0, 0).
        # Todas las caminatas comienzan en (0, 0)
        self.x_values = [0]
        self.y_values = [0]

    
    def fill_walk(self):

        """ Calculate all the points in the walk. """
        """ Calcula todos los puntos del recorrido. """

        # Keep taking steps until the walk reaches the desired length.
        # Continúe dando pasos hasta que la caminata alcance la longitud deseada.
        while len(self.x_values) < self.num_points:

            # Decide which direction to go and how far to go in that direction.
            # Decide que dirección tomar y hasta dónde llegar en esa dirección.
            
            x_step = self.get_step()
           
            y_step = self.get_step()

            # Reject moves that go nowhere.
            # Rechaza movimientos que no llevan a ninguna parte.
            if x_step == 0 and y_step == 0:
                continue

            # Calculate the new position.
            # Calcule la nueva posición.
            x = self.x_values[-1] + x_step
            y = self.y_values[-1] + y_step

            self.x_values.append(x)
            self.y_values.append(y)


    def get_step(self):

        direction = choice([1, -1])
        distance = choice([0, 1, 2, 3, 4])

        return (direction * distance)
        

# if __name__ == '__main__':

#     obj = RandomWalk()
#     # print(len(obj.x_values))
#     # print(obj.x_values)
#     # print(obj.y_values)
#     obj.fill_walk()

#     plt.style.use('seaborn-v0_8-darkgrid')
#     fig, ax = plt.subplots()
#     ax.scatter(obj.x_values, obj.y_values, s=15)
#     plt.show()