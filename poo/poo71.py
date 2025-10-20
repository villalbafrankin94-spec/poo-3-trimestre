
class Frecuencia:
    def contar(self, lista):
        resultado = {}
        for item in lista:
            resultado[item] = resultado.get(item, 0) + 1
        return resultado
