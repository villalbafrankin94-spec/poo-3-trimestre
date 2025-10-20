
class A:
    def metodo(self):
        return "A"

class B:
    def metodo(self):
        return "B"

class C(A, B):
    def metodo_completo(self):
        return A.metodo(self) + B.metodo(self)
