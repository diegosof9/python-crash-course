from clase_carro_electrico import CarroElectrico as CE
# from clase_carro import Carro
import clase_carro

carro_electrico_1 = CE('tesla', 'modelo s', 2022)
carro_electrico_2 = CE('tesla', 'modelo s', 2022)
carro_gasolina_1 = clase_carro.Carro('kia', 'forte', 2023)

""" print(carro_electrico_1.obtener_nombre_descriptivo())

carro_electrico_1.leer_odometro()

carro_electrico_1.bateria.describe_bateria()

print(carro_electrico_1.bateria.tamaño_bateria)

carro_electrico_1.bateria.obtener_rango() """

print(carro_electrico_2.obtener_nombre_descriptivo())

carro_electrico_2.leer_odometro()

carro_electrico_2.bateria.describe_bateria()

carro_electrico_2.bateria.obtener_rango()

carro_electrico_2.bateria.actualizar_bateria()

carro_electrico_2.bateria.obtener_rango()

print(carro_gasolina_1.obtener_nombre_descriptivo())