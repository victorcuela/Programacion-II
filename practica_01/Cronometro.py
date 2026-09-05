import time
import random
class Cronometro:
    def __init__(self):
        self._inicia = 0
        self._finaliza = 0

    def inicia(self):
        self._inicia = time.time()

    def detener(self):
        self._finaliza = time.time()

    def lapsoDeTiempo(self):
        return (self._finaliza - self._inicia) * 1000
#PROGRAMA PRINCIPAL
if __name__ == "__main__":
    
    # Generar números
    print("Generando números...")
    numeros = []
    for _ in range(10000):
        numeros.append(random.randint(1, 100000))

    # Iniciar cronómetro
    cronometro = Cronometro()
    print("Ordenando...")
    cronometro.inicia()

    # ORDENAMIENTO POR SELECCION
    n = len(numeros)
    for i in range(n):
        menor = i 
        for j in range(i + 1, n):
            if numeros[j] < numeros[menor]:
                menor = j
        # Intercambiar
        numeros[i], numeros[menor] = numeros[menor], numeros[i]

    # Detener 
    cronometro.detener()
    
    print(" Ordenamiento terminado")
    print(f"Cantidad de números: {len(numeros)}")
    print(f"Tiempo de ejecución: {cronometro.lapsoDeTiempo():.2f} milisegundos")