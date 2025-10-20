
import string
class SinEspaciosSignos:
    def limpiar(self, lista):
        return ["".join(c for c in x if c not in string.punctuation and c != " ") for x in lista]
