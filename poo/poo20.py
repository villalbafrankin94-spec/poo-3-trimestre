class Usuario:
    def __init__(self, edad):
        if edad < 0:
            raise ValueError("Edad inválida")
        self.edad = edad
