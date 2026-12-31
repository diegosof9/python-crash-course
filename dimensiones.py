# Ejemplo de tupla 1
rectangulo_dimensiones = (250,50)

print(rectangulo_dimensiones)

print(rectangulo_dimensiones[0])
print(rectangulo_dimensiones[1])

# Ejemplo de tupla 2
mi_tupla = (9,)

print(mi_tupla)

for tupla in mi_tupla:

    print(tupla)

print("-----------------------------")

for dimension in rectangulo_dimensiones:

    print(dimension)

print("-----------------------------")

#Redefinir toda la tupla

print("Tupla redefinida")
rectangulo_dimensiones = (400,100)

for dimension in rectangulo_dimensiones:

    print(dimension)