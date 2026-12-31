class EncuestaAnonima:


    def __init__(self, pregunta):

        self.pregunta = pregunta
        self.respuestas = []


    def mostrar_pregunta(self):

        print(self.pregunta)


    def almacenar_respuesta(self, nueva_respuesta):

        self.respuestas.append(nueva_respuesta)
    
    
    def mostrar_resultados(self):

        print("Resultados de la encuesta:")

        for respuesta in self.respuestas:

            print(f"- {respuesta.title()}")
        
        print()