
class Truncador:
    def truncar(self, lista, longitud):
        return [x[:longitud] for x in lista]
