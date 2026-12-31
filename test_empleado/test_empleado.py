import unittest
from empleado import Empleado


class TestEmpleado(unittest.TestCase):


    def setUp(self):

        self.empleado_1 = Empleado('sofita', 'hernández', 5000)
        self.empleado_2 = Empleado('diego', 'hernández', 10000)
    

    def test_dar_aumento_predeterminado(self):

        self.empleado_1.dar_aumento()
        self.empleado_2.dar_aumento()

        self.assertEqual(self.empleado_1.mostrar_datos_empleado(), 'sofita hernández 10000')
        self.assertEqual(self.empleado_2.mostrar_datos_empleado(), 'diego hernández 15000')


    def test_dar_aumento_personalizado(self):

        self.empleado_1.dar_aumento(10000)

        self.assertEqual(self.empleado_1.mostrar_datos_empleado(), 'sofita hernández 15000')


if __name__ == '__main__':

    unittest.main()