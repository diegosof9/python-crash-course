info_encuesta = {}
bandera_vacaciones = True
pregunta_nombre = "\n¿Cuál es tu nombre?: "
pregunta_encuesta = "¿A que lugar te gustaría ir de vacaciones?: "
encuestado_numero = 0

while bandera_vacaciones:

    nombre_encuestado = input(pregunta_nombre)
    lugar_vacaciones = input(pregunta_encuesta)

    info_encuesta[nombre_encuestado] = lugar_vacaciones

    seguir_encuesta = input("\n¿Deseas seguir con la encuesta?: ")

    if seguir_encuesta.lower() == 'no':

        bandera_vacaciones = False

print("\n-----Resultados de la encuesta-----")

for nombre, respuesta in info_encuesta.items():

    encuestado_numero += 1
    print(f"\nNombre: {nombre.title()}")
    print(f"Lugar vacaciones: {respuesta.title()}")
    print(f"No.Encuestado(a): {encuestado_numero}")

print("\n" + 36 * "-")