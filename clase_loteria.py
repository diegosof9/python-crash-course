from contextlib import nullcontext
from random import choice

class Loteria:

    def __init__(self):

        self.numeros_letras = (0,1,2,3,4,5,6,7,8,9,"a","b","c","d","e")

    def seleccionar_numeros(self):

        self.boleto_ganador = ""

        for i in range(4):

            self.boleto_ganador += str(choice(self.numeros_letras))

            # self.boleto_ganador += choice(self.numeros_letras)

        print(self.boleto_ganador)
    
    def encontrar_boleto_ganador(self, boleto_participante):

        contador_sorteos = 1

        while boleto_participante != self.boleto_ganador:

            contador_sorteos += 1

            self.seleccionar_numeros()
                    
        print(f"\nSe encontró el número ganador {boleto_participante} después de {contador_sorteos} sorteo(s), felicidades!!!\n")