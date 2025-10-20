
class SoloConsonantes:
    def extraer(self, lista):
        return ["".join(c for c in x if c.lower() not in "aeiou" and c.isalpha()) for x in lista]
