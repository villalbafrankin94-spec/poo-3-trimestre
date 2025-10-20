
class SinVocales:
    def limpiar(self, lista):
        return ["".join(c for c in x if c.lower() not in "aeiou") for x in lista]
