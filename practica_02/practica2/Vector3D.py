import math
class VectorD3:
    def __init__(self, a1=0, a2=0, a3=0):
        self.a1 = a1
        self.a2 = a2
        self.a3 = a3
    # a)Suma de dos vectores a y b: c = a + b = (a1 + b1, a2 + b2, a3 + b3)
    def __add__(self, otro):
        return VectorD3(
            self.a1 + otro.a1,
            self.a2 + otro.a2,
            self.a3 + otro.a3,
        )
    # b)Multiplicaci´on de un escalar r por un vector a: b = ra = (r ∗ a1, r ∗ a2, r ∗ a3)

    def __mul__(self, r):
        return VectorD3(
            r * self.a1,
            r * self.a2,
            r * self.a3
        )
    # c) Longitud / módulo |a|
    def modulo(self):
        return math.sqrt(self.a1**2 + self.a2**2 + self.a3**2)
    # d) Vector normal / unitario
    def normalizar(self):
        lon = self.modulo()
        return VectorD3(
            self.a1 / lon,
            self.a2 / lon,
            self.a3 / lon
        )
    # e) Producto escalar de a y b: a · b = a1b1 + a2b2 + a3b3
    def producto_escalar(self, otro):
        return (self.a1 * otro.a1 +
                self.a2 * otro.a2 +
                self.a3 * otro.a3)
    # f)) Producto vectorial de a y b: a × b = (a2b3 − a3b2, a3b1 − a1b3, a1b2 − a2b1)
    def producto_vectorial(self, otro):
        return VectorD3(
            self.a2*otro.a3 - self.a3*otro.a2,
            self.a3*otro.a1 - self.a1*otro.a3,
            self.a1*otro.a2 - self.a2*otro.a1
        )
    def __str__(self):
        return f"({self.a1}, {self.a2}, {self.a3})"
# PRUEBA
a = VectorD3(1, 2, 3)
b = VectorD3(4, 5, 6)

print("a =", a)
print("b =", b)
print()
print("===SUMA DE VECTORES===")
print("a + b =", a + b)
print("===MULTIPLICACION DE UN ESCALAR===")
print("3 * a =", a * 3)
print("===LONGITUD DE UN VECTOR===")
print("|a| =", round(a.modulo(), 4))
print("===NORMAL DE UN VECTOR===")
print("a normalizado =", a.normalizar())
print("===PRODUCTO ESCALAR DE A Y B===")
print("a · b =", a.producto_escalar(b))
print("===PRODUCTO  VECTORIAL DE A Y B===")
print("a × b =", a.producto_vectorial(b))