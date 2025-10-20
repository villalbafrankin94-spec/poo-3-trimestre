
class Editor:
    def cambiar_nombre(self, persona, nuevo):
        persona.nombre = nuevo

class Persona:
    def __init__(self, nombre):
        self.nombre = nombre
