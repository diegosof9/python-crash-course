""" Una clase que se puede usar para representar un carro. """

class Carro:

    # Constructor, inicializa los atributos al momento de instanciar la clase.
    # El parámetro self hace referencia a esta misma clase, tanto el Constructor como los Métodos, deben llevarlo como primer parámetro.
    def __init__(self, marca, modelo, año):

        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.lectura_odometro = 10


    def obtener_nombre_descriptivo(self):

        carro_informacion_descriptiva = f"{self.marca.title()} {self.modelo.title()} {self.año}\n"

        return carro_informacion_descriptiva 
    

    def leer_odometro(self):

        print(f"Este carro tiene {self.lectura_odometro} kilómetros recorridos.\n")


    def actualiza_adometro(self, kilometraje):

        if kilometraje >= self.lectura_odometro:
            
            self.lectura_odometro = kilometraje

            self.leer_odometro()

        else:

            print("\nNo puedes retroceder un odometro.")


    def incrementa_odometro(self, kilometros):

        if kilometros > 0:

            print(f"\nSe incrementarán {kilometros} kilómetros al odómetro.")
            self.lectura_odometro += kilometros
        
        else:

            print("\nNo puedes incrementar valores negativos.")