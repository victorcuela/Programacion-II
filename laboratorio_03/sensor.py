# Clase Sensor
class Sensor:
    def __init__(self, id, tipo="Generico"):
        # Atributos de la clase Sensor
        self.tipo = tipo
        self.id = id
        self.encendido = False
    def activar(self):
        self.encendido = True
        print(self.tipo, "encendido")
    def desactivar(self):
        self.encendido = False
        print(self.tipo, "apagado")
# Clase Camara
class Camara(Sensor):
    def __init__(self, id, resolucion):
        # Constructor de Sensor
        super().__init__(id, "Camara")
        self.resolucion = resolucion
# Clase SensorLuzLaser
class SensorLuzLaser(Sensor):
    def __init__(self, id, alcance):
        # Constructor de Sensor
        super().__init__(id, "Luz Laser")
        self.alcance = alcance
# Clase VehiculoAutonomo
# Hereda de Camara y SensorLuzLaser
class VehiculoAutonomo(Camara, SensorLuzLaser):
    def __init__(self, id, resolucion, alcance):
        # Inicializar los atributos del sensor
        Sensor.__init__(self, id, "Vehiculo Autonomo")
        # Atributos heredados de las dos clases
        self.resolucion = resolucion
        self.alcance = alcance
# Programa principal
def main():
    # Crear un vehiculo autonomo
    vehiculo = VehiculoAutonomo(1, "4K", 100)

    print("Tipo:", vehiculo.tipo)
    print("ID:", vehiculo.id)
    print("Resolucion:", vehiculo.resolucion)
    print("Alcance:", vehiculo.alcance)
    print("Encendido:", vehiculo.encendido)
    # Activar y desactivar el sensor
    vehiculo.activar()
    vehiculo.desactivar()
main()