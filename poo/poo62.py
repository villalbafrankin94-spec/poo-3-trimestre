
import string
class Limpiador:
    def limpiar(self, texto):
        return texto.translate(str.maketrans("", "", string.punctuation))
