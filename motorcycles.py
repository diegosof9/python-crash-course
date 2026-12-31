motorcycles = ['honda', 'yamaha', 'suzuki']

print(motorcycles)

""" motorcycles[0] = 'ducati'

print(motorcycles) """

motorcycles.append('ducati')

print(motorcycles)

# Crear una lista vacía
motorcycles = []

print(motorcycles)

# Agregar elementos a una lista
motorcycles.append("italica")
motorcycles.append('honda')
motorcycles.append("harley-davidson")

print(motorcycles)

# Insertar un elemento en una lista, esto de acuerdo al índice indicado dentro de los parámetros del método insert()
motorcycles.insert(2, 'suzuki')

print(motorcycles)

# Eliminar un elemento de una lista
del motorcycles[3]

print(motorcycles)

del motorcycles[0]

print(motorcycles)


""" Método pop() ---> extraer, sacar """

motorcycles = ["honda", 'suzuki', 'yamaha', "suzuki", "italica"]
print(motorcycles)

motorcycles_pop = motorcycles.pop()
print(motorcycles_pop)
print(motorcycles)

""" last_owned = motorcycles.pop() 
print(f"Última motocicleta comprada: {last_owned.title()}")

print(motorcycles) """
""" 
first_owned = motorcycles.pop(0)
print(f"La primer motocicleta que compré fue una {first_owned.title()}.")

print(str(len(motorcycles)) , motorcycles) """

# Eliminar un elemento por valor
""" motorcycles.remove('suzuki')

print(motorcycles) """

too_expensive = 'suzuki'
motorcycles.remove(too_expensive)
print(motorcycles)

print(f"A {too_expensive.title()} is too expensive for me.")

# print(motorcycles[3])

print(motorcycles[-1])

del motorcycles[::]

print(motorcycles)

# print("1","2","3",sep="-")