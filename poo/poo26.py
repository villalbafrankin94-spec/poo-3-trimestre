
class Configuracion:
    def __init__(self, tema, idioma):
        self.tema = tema
        self.idioma = idioma

    def como_dict(self):
        return {"tema": self.tema, "idioma": self.idioma}
