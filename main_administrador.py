import clase_administrador

administrador = clase_administrador.Administrador('diego armando',
                              'hernández',
                              'hernández',
                              'diegosof28512@gmail.com',
                              'francia',
                              'parís')

administrador.informacion_usuario()

administrador.saluda_usuario()

for i in range(10):
    
    administrador.incrementa_intento_accesos()

print("\nIntentos de acceso: " + str(administrador.intentos_acceso))

administrador.privilegios.lista_privilegios()