class Lista:
    def __init__(self, datos):
        self.datos = datos

    def __getitem__(self, index):
        return self.datos[index]
