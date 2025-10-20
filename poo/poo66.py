
class FiltroTexto:
    def filtrar(self, lista, minimo):
        return [x for x in lista if len(x) >= minimo]
