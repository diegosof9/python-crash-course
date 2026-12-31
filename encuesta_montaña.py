respuestas = {}
bandera_encuenta = True
mensaje_final_encuesta = "<<<<<Resultados de la Encuesta>>>>>"

while bandera_encuenta:

    nombre_encuestado = input("\n¿Cuál es tu nombre?: ")
    respuesta_encuesta = input("¿Cuál es tu cena favorita?: ")

    respuestas[nombre_encuestado] = respuesta_encuesta

    seguir_encuesta = input("\n¿Quieres seguir con la encuesta? (si/no): ")

    if seguir_encuesta == 'no':

        bandera_encuenta = False
    
print(f"\n{mensaje_final_encuesta}")

for nombre, respuesta in respuestas.items():

    print(f"A {nombre} le gusta cenar {respuesta}")

print('-' * 35)

#print(len(mensaje_final_encuesta))