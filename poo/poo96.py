
class SinNumeros:
    def limpiar(self, lista):
        return ["".join(c for c in x if not c.isdigit()) for x in lista]
