import unittest
from funcion_ciudad import ciudad_país_formateado

class TestCiudadFormateada(unittest.TestCase):

    def test_ciudad_pais(self):

        ubicacion_completa = ciudad_país_formateado('xalapa', 'méxico')
        self.assertEqual(ubicacion_completa, 'Xalapa, México')
    
    def test_ciudad_pais_poblacion(self):

        ubicacion_completa = ciudad_país_formateado('papantla', 'méxico', 180000)
        self.assertEqual(ubicacion_completa, 'Papantla, México - Población 180000')


if __name__ == '__main__':

    unittest.main()