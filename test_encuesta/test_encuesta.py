import unittest
from encuesta import EncuestaAnonima


class TestEncuestaAnonima(unittest.TestCase):


    """  def test_almacenar_respuesta_unica(self):

        pregunta = "¿Qué idioma aprendiste a hablar primero?"

        mi_encuesta = EncuestaAnonima(pregunta)

        mi_encuesta.almacenar_respuesta('Español')

        self.assertIn('Español', mi_encuesta.respuestas)


    def test_almacenar_tres_respuestas(self):

        pregunta = "¿Qué idioma aprendiste a hablar primero?"

        mi_encuesta = EncuestaAnonima(pregunta)

        respuestas = ['Español', 'Inglés', 'Italiano']

        for respuesta in respuestas:

            mi_encuesta.almacenar_respuesta(respuesta)

        for respuesta in respuestas:

            self.assertIn(respuesta, mi_encuesta.respuestas) """


    def setUp(self):

        pregunta = "¿Qué idioma aprendiste a hablar primero?"

        self.mi_encuesta = EncuestaAnonima(pregunta)

        self.respuestas = ['Español', 'Inglés', 'Francés']
    

    def test_almacenar_respuesta_unica(self):

        self.mi_encuesta.almacenar_respuesta(self.respuestas[0])
        
        self.assertIn(self.mi_encuesta.respuestas[0], self.mi_encuesta.respuestas)


    def test_almacenar_tres_respuestas(self):

        for respuesta in self.respuestas:

            self.mi_encuesta.almacenar_respuesta(respuesta)
        
        for respuesta in self.respuestas:

            self.assertIn(respuesta, self.mi_encuesta.respuestas)


if __name__ == '__main__':

    unittest.main()