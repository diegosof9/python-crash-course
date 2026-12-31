from clase_carro import Carro
from clase_bateria import Bateria

class CarroElectrico(Carro):

    def __init__(self, marca, modelo, año):

        #Inicializar atributos de la clase padre.
        super().__init__(marca, modelo, año)
        self.bateria = Bateria()

""" carro_electrico_1 = carro_electrico('tesla', 's', '2022')

print(carro_electrico_1.obtener_nombre_descriptivo()) """   