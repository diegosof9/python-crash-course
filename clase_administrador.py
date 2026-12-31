from clase_usuario import Usuario
from clase_privilegios import Privilegios

class Administrador(Usuario):

    def __init__(self, nombre_usuario, apePat_usuario, apeMat_usuario, correo_usuario, pais, ciudad='xalapa'):
        
        lista_privilegios = ['puede agregar una publicación',
                     'puede eliminar una publicación',
                     'puede restringir un usuario']
        
        super().__init__(nombre_usuario, apePat_usuario, apeMat_usuario, correo_usuario, pais, ciudad)
        self.privilegios = Privilegios(lista_privilegios)


    """    def lista_privilegios(self):

        print("\nPrivilegios de Administrador:\n")

        for privilegio in self.privilegios:

            print(f"- {privilegio}")
        
        print() """