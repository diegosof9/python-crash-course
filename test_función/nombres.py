from funcion_nombre import obtener_nombre_formateado

print("Ingresa 'q' en cualquier momento para salir.")

while True:

    nombre = input("\nPor favor ingresa tu nombre: ").lower()

    if nombre == 'q':

        break

    segundo_nombre = input("Por favor ingresa tu segundo nombre: ").lower()

    if segundo_nombre == 'q':

        break

    apellido = input("Por favor ingresa tu apellido: ").lower()

    if apellido == 'q':

        break
    
    nombre_formateado = obtener_nombre_formateado(nombre, apellido, segundo_nombre)
    print(f"\nNombre bien formateado: {nombre_formateado}")