
class SoloVocales:
    def extraer(self, lista):
        return ["".join(c for c in x if c.lower() in "aeiou") for x in lista]
