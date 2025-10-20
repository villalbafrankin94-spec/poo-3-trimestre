
class SinLetras:
    def limpiar(self, lista):
        return ["".join(c for c in x if not c.isalpha()) for x in lista]


