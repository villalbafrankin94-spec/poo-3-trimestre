
class ContadorPalabras:
    def contar(self, texto):
        palabras = texto.lower().split()
        conteo = {}
        for p in palabras:
            conteo[p] = conteo.get(p, 0) + 1
        return conteo
