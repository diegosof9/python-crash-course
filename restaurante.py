from main_restaurante import *

restaurante_1 = Restaurante('el asadero', 'cortes de carne')
restaurante_2 = Restaurante('boca del río', 'mariscos')
restaurante_3 = Restaurante('las gallinas', 'comida mexicana')
restaurante =  Restaurante('asadero cien', 'carnes')

print(restaurante_1.nombre_restaurante)
print(restaurante_1.tipo_comida)

restaurante_1.describe_restaurante()
restaurante_1.restaurante_abierto()

restaurante_2.describe_restaurante()

restaurante_3.describe_restaurante()

print()

print(f"Clientes atendidos: {restaurante.clientes_atendidos}")

restaurante.clientes_atendidos = 23

print(f"Clientes atendidos: {restaurante.clientes_atendidos}")

restaurante.establecer_clientes_atendidos(55)

print(f"Clientes atendidos: {restaurante.clientes_atendidos}")

restaurante.incrementar_clientes_atendidos(20)
restaurante.incrementar_clientes_atendidos(100)