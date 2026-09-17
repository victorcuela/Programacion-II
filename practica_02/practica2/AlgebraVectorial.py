import math
class AlgebraVectorial:
    # Constructor
    def __init__(self, x=0, y=0, z=0):
        self.x = x
        self.y = y
        self.z = z
    # Getters
    def getX(self): return self.x
    def getY(self): return self.y
    def getZ(self): return self.z
    # Suma y resta
    def suma(self, v):
        return AlgebraVectorial(self.x+v.x, self.y+v.y, self.z+v.z)
    def resta(self, v):
        return AlgebraVectorial(self.x-v.x, self.y-v.y, self.z-v.z)
    # Productos
    def escalar(self, v):
        return self.x*v.x + self.y*v.y + self.z*v.z
    def vectorial(self, v):
        return AlgebraVectorial(
            self.y*v.z - self.z*v.y,
            self.z*v.x - self.x*v.z,
            self.x*v.y - self.y*v.x
        )
    # Módulo
    def mod(self):
        return math.hypot(self.x, self.y, self.z)
    # a)Perpendicular. Si el vector a es ortogonal o perpendicular a b: |a + b| = |a − b|
    def perp1(self, v):
        return abs(self.suma(v).mod() - self.resta(v).mod()) < 1e-9
    # b)Perpendicular. Si el vector a es mutuamente ortogonal a b: |a − b| = |b − a|
    def perp2(self, v):
        return abs(self.resta(v).mod() - v.resta(self).mod()) < 1e-9
    # c) Perpendicular. Si el vector a es ortogonal a b: a · b = 0
    def perp3(self, v):
        return abs(self.escalar(v)) < 1e-9
    # d) Perpendicular: |a+b|² = |a|² + |b|²
    def perp4(self, v):
        return abs(self.suma(v).mod()**2 - (self.mod()**2 + v.mod()**2)) < 1e-9
    # e) Paralela. Si el vector a es paralela a b: a = rb
    def para1(self, v):
        if v.mod() == 0: return True
        r = self.x/v.x if v.x else (self.y/v.y if v.y else self.z/v.z)
        return abs(self.x-r*v.x) < 1e-9 and abs(self.y-r*v.y) < 1e-9 and abs(self.z-r*v.z) < 1e-9
    # f) Paralela. Si el vector a es paralela a b: a × b = 0
    def para2(self, v):
        c = self.vectorial(v)
        return abs(c.x) < 1e-9 and abs(c.y) < 1e-9 and abs(c.z) < 1e-9
    # g) Proyección de a sobre b
    def proyeccion(self, v):
        k = self.escalar(v) / v.mod()**2
        return AlgebraVectorial(k*v.x, k*v.y, k*v.z)
    # h) Componente de a en b
    def componente(self, v):
        return self.escalar(v) / v.mod()
    def __str__(self):
        return f"({self.x}, {self.y}, {self.z})"
#PROGRAMA DE PRUEBA
a = AlgebraVectorial(1, 2, 3)
b = AlgebraVectorial(2, -1, 0)
print("a =", a)
print("b =", b)
print()
print("Perpendicular 1:", a.perp1(b))
print("Perpendicular 2:", a.perp2(b))
print("Perpendicular 3:", a.perp3(b))
print("Perpendicular 4:", a.perp4(b))
print()
print("Paralela 1:", a.para1(b))
print("Paralela 2:", a.para2(b))
print()
print("Proyección:", a.proyeccion(b))
print("Componente:", round(a.componente(b), 4))