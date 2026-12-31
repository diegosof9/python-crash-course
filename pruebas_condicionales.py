""" coche = 'Audi'

print("¿El coche == 'Ibiza'?, predigo False")
print(coche == 'Ibiza')

print("El coche == 'Audi', predigo True")
print(coche == 'Audi') """

moto = 'Honda'
edad = 18
usuario_activo = True
ahorro_anual = 20000
equipo_favorito = 'Barsa'

print(moto == 'Honda')
print(edad >= 18)
print(usuario_activo == True)
print((ahorro_anual <= 15000) or (ahorro_anual >= 20000))
print(equipo_favorito.lower() == 'barsa')

print()

print(moto != 'Honda')
print(edad < 18)
print(usuario_activo == False)
print(ahorro_anual == 2000000)
print(equipo_favorito == 'América')

#/////////////////////////////////////////////////////////////////////////////////////////////////////

print()

#Test con cadenas de texto
cadena_texto_1 = 'sofi'
cadena_texto_2 = 'sofita'

print(cadena_texto_1 == cadena_texto_2)
print(cadena_texto_1 != cadena_texto_2)

#Test utilizando la función lower()
cadena_texto_3 = 'ALFIL'

print(cadena_texto_3.lower() == 'alfil')
print(cadena_texto_3.lower() != 'alfil')

print()

#Test utilizando comparaciones con números
numero_1 = 234
numero_2 = 32

print(numero_1 == numero_2)
print(numero_1 != numero_2)
print(numero_1 > 12 and numero_1 < 280)
print(numero_2 >= 32)
print(numero_2 <= 566)

print()

#Test utilizando las palabras reservadas "and" y "or"
print(numero_1 > 1353 or numero_2 < 13)
print(numero_1 < 1000 and numero_2 == 32)

print()

#Tests para saber si un elemento está o no dentro de una lista
lista_peliculas = ['rocky 4', 'terminator 2', 'el pianista', 'el rey león']

print('interstellar' in lista_peliculas)
print('el castillo vagabundo' not in lista_peliculas)