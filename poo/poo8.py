class A:
    def metodo_a(self):
        print("A")

class B:
    def metodo_b(self):
        print("B")

class C(A, B):
    pass
