ruta_archivo_encuesta = '/Users/diegosof/Dropbox/Python/Python Crash Course/encuesta/encuesta_programación.txt'

contador = 1

with open(ruta_archivo_encuesta, 'a') as objeto_archivo:

    while contador <= 3:

        motivo_programacion = input('¿Por qué te gusta programar?: ')

        objeto_archivo.write(motivo_programacion.capitalize() + '\n')

        contador += 1