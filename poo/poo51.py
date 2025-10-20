
class Rectangulo:
    def __init__(self, ancho):
        self._ancho = ancho

    @property
    def ancho(self):
        return self._ancho

    @ancho.setter
    def ancho(self, valor):
        if valor > 0:
            self._ancho = valor
