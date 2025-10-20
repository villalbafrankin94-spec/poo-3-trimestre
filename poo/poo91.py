
class Acumulador:
    def acumular(self, lista):
        resultado = []
        total = 0
        for x in lista:
            total += x
            resultado.append(total)
        return resultado
