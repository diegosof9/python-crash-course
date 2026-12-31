class Privilegios:

    def __init__(self, privilegios):

        self.privilegios = privilegios


    def lista_privilegios(self):

        print("\nPrivilegios de Administrador:\n")

        for privilegio in self.privilegios:

            print(f"- {privilegio}")
        
        print()