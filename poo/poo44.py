class Filtro:
    def filtrar(self, diccionario, umbral):
        return {k: v for k, v in diccionario.items() if v > umbral}