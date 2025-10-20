class Agrupador:
    def agrupar(self, palabras):
        resultado = {}
        for p in palabras:
            l = len(p)
            resultado.setdefault(l, []).append(p)
        return resultado
