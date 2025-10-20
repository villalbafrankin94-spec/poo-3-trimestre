
class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre

class Gerente(Empleado):
    def __init__(self, nombre, departamento):
        super().__init__(nombre)
        self.departamento = departamento

