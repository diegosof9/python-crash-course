from main_restaurante import *

class PuestoHelados(Restaurante):

    def __init__(self, nombre_restaurante, tipo_comida, sabores):

        super().__init__(nombre_restaurante, tipo_comida)
        self.sabores = sabores


    def mostrar_sabores(self):

        print("\n*****SABORES DE HELADOS DISPONIBLES*****\n")

        for no, sabor in enumerate(self.sabores, start=1):

            print(f"{no}) {sabor.title()}")


    def test_tupla(self, mensaje_bienvenida, *lista_sabores):
        
        print(mensaje_bienvenida)

        for sabor in lista_sabores:
            
            print(f"{sabor}")


sabores_helados = ['chocolate', 'fresa', 'vainilla']

helado = PuestoHelados('la michoacana','helados',sabores_helados)

helado.describe_restaurante()

helado.mostrar_sabores()

helado.clientes_atendidos = 15

print(f"Clientes atendidos en la heladería: {helado.clientes_atendidos}")

print()

helado.test_tupla('Hola TEST_TUPLA:', 'chocolate', 'fresa')