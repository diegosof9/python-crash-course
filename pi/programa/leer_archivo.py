# ruta_archivo = '/Users/diegosof/Dropbox/Python/Python Crash Course/pi/archivos_texto/digitos_pi.txt'

ruta_archivo = '/Users/diegosof/Dropbox/Python/Python Crash Course/pi/archivos_texto/digitos_pi_millon.txt'

""" with open(ruta_archivo) as objeto_archivo:

    contenido_archivo = objeto_archivo.read()

print(contenido_archivo)

print()

with open(ruta_archivo) as objeto_archivo:

    for linea in objeto_archivo:

        print(linea.rstrip()) """

""" print("\nCrear una lista de las lineas contenidas dentro del archivo:")

with open(ruta_archivo) as objeto_archivo:

    lineas = objeto_archivo.readlines()

for linea in lineas:

    print(linea.rstrip())

print(f"Longitud lista: {len(lineas)}")

print("\nConcatenar las lineas contenidas dentro del archivo:")

pi_string = ''

for linea in lineas:

    pi_string += linea.rstrip()

print(pi_string)
print(f"Longitud cadena: {len(pi_string)}")

print("\nEliminar espacios en blanco del lado izquierdo de los digitos:")

pi_string = ''

for linea in lineas:

    pi_string += linea.strip()

print(pi_string)
print(f"Longitud cadena: {len(pi_string)}")

print("\nReemplazar el 5 por el 0:")

print(pi_string.replace('5','0'))

print("\nConvertir la cadena en flotante y dividirla entre ella misma:")

pi_entero = float(pi_string)

pi_division = pi_entero / pi_entero

print(pi_division) """

with open(ruta_archivo) as objeto_archivo:

    lineas = objeto_archivo.readlines()

pi_string = ''

for linea in lineas:

    pi_string += linea.strip()

print(pi_string[:52])
print(f"Longitud cadena: {len(pi_string[:52])}")

""" print(pi_string)
print(f"Longitud cadena: {len(pi_string)}") """

fecha_cumpleaños = input("Escribe tu fecha de cumpleaños con el formato ddmmaa: ")

if fecha_cumpleaños in pi_string:

    print("Tu fecha de cumpleaños aparece en el primer millon de digitos de pi")

else:

    print("Tu fecha de cumpleaños no aparece en el primer millon de digitos de pi")