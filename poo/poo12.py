class Punto:
    def __init__(self, x):
        self.x = x

    def __eq__(self, otro):
        return self.x == otro.x
