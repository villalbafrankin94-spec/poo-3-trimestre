class Analizador:
    def contar_vocales(self, texto):
        return sum(1 for c in texto if c.lower() in "aeiou")
