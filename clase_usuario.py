class Usuario:

    def __init__(self, nombre_usuario, apePat_usuario, apeMat_usuario, correo_usuario, pais, ciudad='papantla'):

        self.nombre_usuario = nombre_usuario
        self.apePat_usuario = apePat_usuario
        self.apeMat_usuario = apeMat_usuario
        self.correo_usuario = correo_usuario
        self.pais = pais
        self.ciudad = ciudad
        self.intentos_acceso = 0

    def informacion_usuario(self):

        marco_superior = f"{'*'*12}Datos del Usuario{'*'*12}"
        marco_inferior = '*'*len(marco_superior)

        # print(len(marco_superior))
        # print(len(marco_inferior))

        print()

        print(marco_superior)
        print(f"Nombre: {self.nombre_usuario.upper()}\
              \nApellido Paterno: {self.apePat_usuario.title()}\
              \nApellido Materno: {self.apeMat_usuario.title()}\
              \nCorreo: {self.correo_usuario}\
              \nPaís: {self.pais.title()}\
              \nCiudad: {self.ciudad.title()}")
        print(marco_inferior)

    def saluda_usuario(self):

        print(f"\nHola {self.nombre_usuario.title()}, bienvenido(a) a nuestra plataforma!!.")

    def incrementa_intento_accesos(self):

        self.intentos_acceso += 1

    def reinicia_intentos_acceso(self):

        self.intentos_acceso = 0