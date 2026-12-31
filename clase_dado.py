from random import randint

class Dado:

    def __init__(self, lados=6):
        
        self.lados = lados

    def tirar_dado(self, no_lanzamientos):

        print(f"\n<<<<<<<Dado de {self.lados} lados>>>>>>>")

        for i in range(no_lanzamientos):
            
            for no, i in enumerate(range(10), start=1):
            
                print(f"tiro {no}: {randint(1,self.lados)}")

            # print()