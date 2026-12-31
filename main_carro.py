from clase_carro import Carro#importar la clase carro

carro_1 = Carro('kia', 'rio', 2022)#instanciar la clase carro y almacenarla en una variable

print(carro_1.obtener_nombre_descriptivo())#imprimir la información del carro utilizando un método de la clase

carro_1.leer_odometro()#leer el odómetro

""" Modificar el valor de un atributo directamente """
carro_1.lectura_odometro = 20

carro_1.leer_odometro()#leer el odómetro

carro_1.actualiza_adometro(20)#actualizar y leer el odómetro
# carro_1.leer_odometro()

carro_1.incrementa_odometro(10)

carro_1.leer_odometro()

carro_1.incrementa_odometro(100)

carro_1.leer_odometro()

# carro_1.actualiza_adometro(36)