import unittest
from funcion_nombre import obtener_nombre_formateado

class TestNombreFormateado(unittest.TestCase):

    # Prueba nombre - apellido
    def test_nombre_apellido(self):

        nombre_formateado = obtener_nombre_formateado('sofía', 'hernández')
        self.assertEqual(nombre_formateado, 'Sofía Hernández')

    # Prueba nombre - segundo nombre - apellido
    def test_nombre_segundo_apellido(self):

        nombre_formateado = obtener_nombre_formateado('diego', 'hernández', 'armando')
        self.assertEqual(nombre_formateado, 'Diego Armando Hernández')


if __name__ == '__main__':

    unittest.main()