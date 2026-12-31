class Perro:

    def __init__(self, nombre, edad):

        self.nombre = nombre
        self.edad = edad
    
    def sentarse(self):

        print(f"{self.nombre.title()} está sentado(a).")

    def darse_vuelta(self):

        print(f"{self.nombre.title()} se dió la vuelta.")