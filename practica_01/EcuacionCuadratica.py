import math

class EcuacionCuadratica:
    def __init__(self, a, b, c):
        self.__a = a
        self.__b = b
        self.__c = c

    def getDiscriminante(self):
        return self.__b ** 2 - 4 * self.__a * self.__c

    def getRaiz1(self):
        d = self.getDiscriminante()
        if d > 0:
            return (-self.__b + math.sqrt(d)) / (2 * self.__a)
        return 0

    def getRaiz2(self):
        d = self.getDiscriminante()
        if d > 0:
            return (-self.__b - math.sqrt(d)) / (2 * self.__a)
        return 0

# PROGRAMA PRUEBA
if __name__ == "__main__":
    entrada = input("Ingrese a, b, c: ")
    a, b, c = map(float, entrada.split())
    
    eq =EcuacionCuadratica(a, b, c)
    disc = eq.getDiscriminante()

    if disc > 0:
        r1 = eq.getRaiz1()
        r2 = eq.getRaiz2()
        print(f"La ecuación tiene dos raíces {r1:.6f} y {r2:.6f}")
    elif disc == 0:
        unica = -b / (2 * a)
        print(f"La ecuación tiene una raíz {int(unica)}")
    else:
        print("La ecuación no tiene raíces reales")