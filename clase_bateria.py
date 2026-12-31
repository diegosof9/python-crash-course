class Bateria:

    def __init__(self, tamaño_bateria=0):

        self.tamaño_bateria = tamaño_bateria


    def describe_bateria(self):

        print(f"Este carro tiene una batería de {self.tamaño_bateria}-KWh.\n")


    def obtener_rango(self):

        if self.tamaño_bateria == 0:

            range = 0

        elif self.tamaño_bateria == 75:

            range = 260
        
        elif self.tamaño_bateria == 100:

            range = 315
        
        if range != 0:

            print(f"Este carro puede recorrer unos {range} kilómetros con una carga de {self.tamaño_bateria}.\n")
        
        else:

            print(f"Este carro no cuenta con carga en su bateria, por lo que su rango de kilómetros a recorrer es de {range}.\n")


    def actualizar_bateria(self):

        if self.tamaño_bateria == 0:

            self.tamaño_bateria += 100