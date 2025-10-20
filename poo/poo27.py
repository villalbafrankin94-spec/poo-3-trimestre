import json
class Datos:
    def __init__(self, nombre):
        self.nombre = nombre

    def a_json(self):
        return json.dumps({"nombre": self.nombre})