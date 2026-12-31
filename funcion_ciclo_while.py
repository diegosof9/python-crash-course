def crear_usuario(nombre_usuario, apellido_paterno_usuario):

    nombre_completo_usuario = f"{nombre_usuario} {apellido_paterno_usuario}"

    return nombre_completo_usuario.title()

bandera = True

while bandera:

    nombre = input("\nNombre: ")
    apellido_paterno = input("Apellido Paterno: ")

    usuario = crear_usuario(nombre, apellido_paterno)

    print()

    print(f"Bienvenido(a): {usuario}")

    consulta = input("\n¿Deseas crear otro usuario(a)?...inserta(si/no): ")

    while consulta.lower() != 'si' and consulta.lower() != 'no':

        print("\nError, ingresaste una opción no valida, por favor vuelve a intentarlo.")

        consulta = input("\n¿Deseas crear otro usuario(a)?...inserta(si/no): ")

    if consulta.lower() == 'no':

        bandera = False
    
print(f"\nSaliste de la aplicación...:(\n")