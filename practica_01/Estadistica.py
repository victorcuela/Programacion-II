#P.O.O
import math
class Estadistica:
    def __init__(self, numeros):
        self.numeros = numeros
    
    def promedio(self):
        suma = 0
        for n in self.numeros:
            suma = suma + n
        return suma / len(self.numeros)
    
    def desviacion(self):
        prom = self.promedio()
        suma = 0
        contador = len(self.numeros)
        
        for n in self.numeros:
            suma = suma + (n - prom) ** 2
        
        return math.sqrt(suma / (contador - 1))

# Programa principal 
print("Ingresa 10 números separados por espacio:")
datos = input().split()

numeros = []
for d in datos:
    numeros.append(float(d))

est = Estadistica(numeros)

print(f"El promedio es {est.promedio():.2f}")
print(f"La desviación estandar es {est.desviacion():.5f}")