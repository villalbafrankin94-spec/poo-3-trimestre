
class Alternador:
    def alternar(self, lista):
        resultado = []
        for palabra in lista:
            nueva = ""
            for i, c in enumerate(palabra):
                nueva += c.upper() if i % 2 == 0 else c.lower()
            resultado.append(nueva)
        return resultado
