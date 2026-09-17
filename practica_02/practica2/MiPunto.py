import math
class MiPunto:
    #constructor sin valores (0, 0)
    def __init__(self):
        self.x = 0
        self.y = 0
    #constructor con valores 
    def crear_punto(self, x, y):
        self.x = x
        self.y = y
    #Metodos pra obtener los valores
    def getX(self):
        return self.x
    def getY(self):
        return self.y
    #Distancia de otro a otro punto
    def distancia_otro(self, otro_punto):
        dx = self.x - otro_punto.getX()
        dy = self.y - otro_punto.getY()
        return math.sqrt(dx**2 + dy**2)
    #Distancia de las cordenadas
    def distancia_valores(self, x, y):
            dx = self.x - x
            dy = self.y - y
            return math.sqrt(dx**2 + dy**2)
#Programa de Prueba
print("===PRUEBA DE LA CLASE MIPUNTO===")
#CREAR PUNTO (0, 0)
p1 = MiPunto()
print(f"Punto 1: ({p1.getX()}, {p1.getY()})")
#CREAR EL PUNTO (10, 30.5)
p2 = MiPunto()
p2.crear_punto(10, 30.5)
print(f"Punto 2: ({p2.getX()}, {p2.getY()})")
#CALCULAR LA DISTANCIA
dist = p1.distancia_otro(p2)
print(f"Distancia entre dos puntos:{dist:.4f}")
        

