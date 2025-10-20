
class Frecuencia:
    def contar(self, texto):
        f = {}
        for c in texto:
            f[c] = f.get(c, 0) + 1
        return f
