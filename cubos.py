cantidad_numeros = 0

for numero_cubo in range(1,11):

    cantidad_numeros += 1
    print("Iteración: " + str(cantidad_numeros))

    print(numero_cubo**3)
    
print(f"Cantidad de números analizados: {cantidad_numeros}")