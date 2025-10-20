
class Multiplicador:
    def generar_multiplos(self, base, cantidad):
        return [base * i for i in range(1, cantidad + 1)]
