class Empleado:


    def __init__(self, nombre, apellido, salario_anual):

        self.nombre = nombre
        self.apellido = apellido
        self.salario_anual = salario_anual


    def dar_aumento(self, aumento = 5000):

        self.salario_anual += aumento


    def mostrar_datos_empleado(self):

        return f"{self.nombre} {self.apellido} {self.salario_anual}"


""" empleado_1 = Empleado('sofi', 'hernández', 10000)
empleado_1.dar_aumento(10000)
print(empleado_1.mostrar_datos_empleado()) """