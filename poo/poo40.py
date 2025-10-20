class Acronomo:
    def generar(self, frase):
        return "".join(p[0].upper() for p in frase.split())