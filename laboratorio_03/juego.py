import random
class Juego:
    def __init__(self, vidas):
        # Inciso a) Añadir los atributos numeroDeVidas y record,ambos de tipo entero.
        self.numeroDeVidas = vidas
        self.record = 0
    # Inciso b) Añadir el método reiniciaPartida.
    def reiniciaPartida(self):
        self.numeroDeVidas = 3
    # Inciso c) Añadir el método actualizaRecord.
    def actualizaRecord(self):
        self.record += 1
        print("Record:", self.record)
    # Inciso d) Añadir el método quitaVida.
    def quitaVida(self):
        self.numeroDeVidas -= 1

        if self.numeroDeVidas > 0:
            return True
        else:
            return False
# CLASE JUEGOADIVINANUMERO
class JuegoAdivinaNumero(Juego):

    # Inciso a) Se deriva de la clase Juego.
    # Inciso b) Añadir el atributo numeroAdivinar de tipo entero.
    # Inciso c) Crear un constructor que recibe las vidas
    # y las pasa al constructor de la clase padre.
    def __init__(self, vidas):
        super().__init__(vidas)
        self.numeroAdivinar = 0
    # Inciso d) Agregar el método juega.
    def juega(self):
        # Inciso 1) Llamar al método reiniciaPartida heredado.
        self.reiniciaPartida()
        # Inciso 2) Generar un número aleatorio entre 0 y 10.
        self.numeroAdivinar = random.randint(0, 10)
        # Inciso 3) Pedir al usuario que adivine el número.
        print("Adivina un numero entre 0 y 10")
        while self.numeroDeVidas > 0:
            # Inciso 4) Leer un entero del teclado.
            numero = int(input("Ingresa un numero: "))

            # Inciso a) Si el número es igual, acertó.Actualizar el récord y salir del método.
            if numero == self.numeroAdivinar:
                print("Acertaste!!")
                self.actualizaRecord()
                return
            else:
                # Inciso b) Si es diferente, quitar una vida.
                quedanVidas = self.quitaVida()

                # Inciso c) Si devuelve True, todavía tiene vidas.Indicar si el número es mayor o menor.
                if quedanVidas:
                    if self.numeroAdivinar > numero:
                        print("El numero es mayor.")
                    else:
                        print("El numero es menor.")

                    print("Vidas restantes:", self.numeroDeVidas)
                    print("Intenta de nuevo.")

                # Inciso d) Si devuelve False, se quedó sin vidas.
                # Mostrar el número correcto y terminar el juego.
                else:
                    print("Se acabaron las vidas.")
                    print("El numero era:", self.numeroAdivinar)
# CLASE APLICACION
class Aplicacion:
    # Contiene el método main.
    # Crea un objeto y llama al método juega.
    @staticmethod
    def main():
        juego = JuegoAdivinaNumero(3)
        juego.juega()
# Ejecutar el programa.
Aplicacion.main()