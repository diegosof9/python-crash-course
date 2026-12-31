from encuesta import EncuestaAnonima


pregunta = "\n¿Qué idioma aprendiste a hablar primero?"

mi_encuesta = EncuestaAnonima(pregunta)

mi_encuesta.mostrar_pregunta()

print("Ingresa 'q' en cualquier momento para salir de la encuesta.\n")

while True:

    respuesta = input("Idioma: ").lower()

    if respuesta == 'q':

        break
    
    mi_encuesta.almacenar_respuesta(respuesta)

print("\nGracias a todos los que participaron en la encuesta!!.")
mi_encuesta.mostrar_resultados()