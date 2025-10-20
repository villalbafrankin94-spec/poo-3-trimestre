
class Porcentaje:
    def calcular(self, lista):
        total = sum(lista)
        return [round((x / total) * 100, 2) for x in lista]
