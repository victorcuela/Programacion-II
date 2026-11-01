import random
class Juego:
    def __init__(self, vidas):
        # Inciso a) Atributos de tipo entero
        self.numeroDeVidas = vidas
        self.record = 0
    # Inciso b) Reiniciar la partida
    def reiniciaPartida(self):
        self.numeroDeVidas = 3
    # Inciso c) Actualizar el record
    def actualizaRecord(self):
        self.record += 1
        print("Record:", self.record)
    # Inciso d) Quitar una vida
    def quitaVida(self):
        self.numeroDeVidas -= 1
        return self.numeroDeVidas > 0
# Clase JuegoAdivinaNumero
class JuegoAdivinaNumero(Juego):
    def __init__(self, vidas):
        #  Llamamos al constructor padre
        super().__init__(vidas)
        self.numeroAdivinar = 0
    #  inciso a)Validar que el numero este entre 0 y 10
    def validaNumero(self, numero):
        return 0 <= numero <= 10
    def juega(self):
        # Reiniciar la partida
        self.reiniciaPartida()
        # Generar un numero para adivinar
        self.numeroAdivinar = random.randint(0, 10)
        while not self.validaNumero(self.numeroAdivinar):
            self.numeroAdivinar = random.randint(0, 10)
        print("\nAdivina un numero entre 0 y 10")

        while self.numeroDeVidas > 0:
            numero = int(input("Ingresa un numero: "))
            # b)validar el numero ingresado
            if not self.validaNumero(numero):
                print("El numero debe estar entre 0 y 10.")
                continue
            if numero == self.numeroAdivinar:
                print("Acertaste!!")
                self.actualizaRecord()
                return
            quedanVidas = self.quitaVida()
            if quedanVidas:
                if self.numeroAdivinar > numero:
                    print("El numero es mayor.")
                else:
                    print("El numero es menor.")

                print("Vidas restantes:", self.numeroDeVidas)
            else:
                print("Se acabaron las vidas.")
                print("El numero era:", self.numeroAdivinar)
# Clase JuegoAdivinaPar
class JuegoAdivinaPar(JuegoAdivinaNumero):
    # Inciso a) Hereda de JuegoAdivinaNumero
    # Inciso b) Validar numeros pares entre 0 y 10
    def validaNumero(self, numero):
        if 0 <= numero <= 10 and numero % 2 == 0:
            return True

        if 0 <= numero <= 10:
            print("Error: debes ingresar un numero par.")

        return False
# Clase JuegoAdivinaImpar
class JuegoAdivinaImpar(JuegoAdivinaNumero):

    # Inciso a) Hereda de JuegoAdivinaNumero
    # Inciso b) Validar numeros impares entre 0 y 10
    def validaNumero(self, numero):
        if 0 <= numero <= 10 and numero % 2 != 0:
            return True

        if 0 <= numero <= 10:
            print("Error: debes ingresar un numero impar.")

        return False
# Clase Aplicacion
class Aplicacion:
    # Inciso a) Crear las tres instancias con 3 vidas
    @staticmethod
    def main():
        juego1 = JuegoAdivinaNumero(3)
        juego2 = JuegoAdivinaPar(3)
        juego3 = JuegoAdivinaImpar(3)
        # Inciso b) Llamar al metodo juega de cada instancia
        print("\n--- Juego normal ---")
        juego1.juega()
        print("\n--- Juego de numeros pares ---")
        juego2.juega()
        print("\n--- Juego de numeros impares ---")
        juego3.juega()
Aplicacion.main()