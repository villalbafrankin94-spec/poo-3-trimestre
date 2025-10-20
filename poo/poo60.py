
class Agrupador:
    def agrupar(self, lista):
        resultado = {"int": [], "str": []}
        for x in lista:
            if isinstance(x, int):
                resultado["int"].append(x)
            elif isinstance(x, str):
                resultado["str"].append(x)
        return resultado
