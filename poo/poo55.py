
class Fabrica:
    def crear_usuario(self, nombre):
        return Usuario(nombre)

class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
