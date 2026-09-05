#  promedio modular
def promedio(numeros):
    suma = 0
    for num in numeros:
        suma = suma + num
    return suma / len(numeros)
# Función la desviación estándar
def desviacion(numeros):
    prom = promedio(numeros)
    suma_cuadrados = 0
    n = len(numeros)
    
    for num in numeros:
        resta = num - prom
        suma_cuadrados = suma_cuadrados + resta ** 2
    
    varianza = suma_cuadrados / (n - 1)
    return varianza ** 0.5

# Programa principal
print("Ingresa 10 números separados por espacio:")
entrada = input()
lista_texto = entrada.split()

numeros = []
for texto in lista_texto:
    numeros.append(float(texto))

prom = promedio(numeros)
desv = desviacion(numeros)

print(f"El promedio es {prom:.2f}")
print(f"La desviación estandar es {desv:.5f}")