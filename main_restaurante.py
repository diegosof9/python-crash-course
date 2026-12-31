class Restaurante:

    def __init__(self, nombre_restaurante, tipo_comida):

        self.nombre_restaurante = nombre_restaurante
        self.tipo_comida = tipo_comida
        self.clientes_atendidos = 0


    def describe_restaurante(self):

        print(f"Nombre del restaurante: {self.nombre_restaurante.title()}\
                \nTipo comida: {self.tipo_comida.title()}")


    def restaurante_abierto(self):

        print(f"\nEl restaurante {self.nombre_restaurante.title()} está abierto.")


    def establecer_clientes_atendidos(self, clientes_atendidos):

        self.clientes_atendidos = clientes_atendidos


    def incrementar_clientes_atendidos(self, clientes_atendidos):

        self.clientes_atendidos += clientes_atendidos

        print(f"Clientes atendidos: {self.clientes_atendidos}")