cantidad_usuarios = int(input("¿Cuántos usuarios deseas registrar?: "))

nombre_usuarios = []
contador = 1
mensaje = "Cantidad de usuarios registrados dentro de la BD_institucional"

while contador <= cantidad_usuarios:

    nombre_usuarios.append(input(f"Ingrese el nombre del usuario {contador}: "))
    contador += 1

contador_usuarios = 1
indice = 0

print("\n"*2)

print("*"*len(mensaje) + "\n" + mensaje + "\n" + "*"*len(mensaje))
# print(nombre_usuarios[::-1])

# for usuario in nombre_usuarios[::-1]:
    
for usuario in nombre_usuarios:

    """ if indice % 2 == 0 and indice != 0:
        print(f"Usuario en el índice[{indice}]: {usuario}")  """
    
    print(f"Usuario {contador_usuarios}: {usuario.title()}")
    contador_usuarios += 1
    # indice = indice + 1

print("*"*len(mensaje) + "\n" + f"Total de usuarios almacenados: {len(nombre_usuarios)}" + "\n"*2)

"""Verificación módulos"""
#print(0 % 2)