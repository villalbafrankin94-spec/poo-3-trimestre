
class Tiempo:
    def convertir(self, segundos):
        h = segundos // 3600
        m = (segundos % 3600) // 60
        s = segundos % 60
        return f"{h:02}:{m:02}:{s:02}"
