
class LogMixin:
    def log(self, mensaje):
        print(f"[LOG] {mensaje}")

class Servicio(LogMixin):
    def ejecutar(self):
        self.log("Ejecutando servicio")
