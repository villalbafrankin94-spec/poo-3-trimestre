
class Figura:
    def area(self):
        raise NotImplementedError

class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado ** 2
