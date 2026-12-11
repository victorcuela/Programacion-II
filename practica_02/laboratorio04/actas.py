from datetime import date
from abc import ABC, abstractmethod
# INTERFAZ CALIFICABLE
class Calificable(ABC):

    @abstractmethod
    def calcular_nota(self):
        pass
# CLASE PERSONA
class Persona:
    def __init__(self, nombre, ci):
        self.nombre = nombre
        self.ci = ci

    def get_nombre(self):
        return self.nombre

    def __str__(self):
        return f"Nombre: {self.nombre} | CI: {self.ci}"
# CLASE DOCENTE
class Docente(Persona):

    def __init__(self, nombre, ci, especialidad):
        super().__init__(nombre, ci)
        self.especialidad = especialidad

    def dictar(self, materia):
        materia.docente = self

    def generar_acta(self, materia):
        return Acta(materia)

    def __str__(self):
        return f"Docente: {self.nombre} | Especialidad: {self.especialidad}"
# CLASE ESTUDIANTE
class Estudiante(Persona):

    def __init__(self, nombre, ci, registro):
        super().__init__(nombre, ci)
        self.registro = registro

    def inscribirse(self, materia):
        inscripcion = Inscripcion(self, materia)
        materia.agregar_inscripcion(inscripcion)
        return inscripcion
    def __str__(self):
        return f"Estudiante: {self.nombre} | Registro: {self.registro}"
# CLASE UNIVERSIDAD
class Universidad:

    def __init__(self, nombre):
        self.nombre = nombre
        self.carreras = []

    def crear_carrera(self, nombre):
        carrera = Carrera(nombre)
        self.carreras.append(carrera)
        return carrer
# CLASE CARRERA
class Carrera:

    def __init__(self, nombre):
        self.nombre = nombre
        self.docentes = []

    def agregar_docente(self, docente):
        self.docentes.append(docente)
# CLASE MATERIA
class Materia:
    def __init__(self, codigo, creditos):
        self.codigo = codigo
        self.creditos = creditos
        self.docente = None
        self.horarios = []
        self.inscripciones = []
    def agregar_horario(self, fecha, aula):
        horario = Horario(fecha, aula)
        self.horarios.append(horario)
    def agregar_inscripcion(self, inscripcion):
        self.inscripciones.append(inscripcion)
    def get_codigo(self):
        return self.codigo
    def get_inscripciones(self):
        return self.inscripciones
# CLASE HORARIO
class Horario:
    def __init__(self, fecha, aula):
        self.fecha = fecha
        self.aula = aula
# CLASE INSCRIPCION
class Inscripcion(Calificable):

    def __init__(self, estudiante, materia):
        self.estudiante = estudiante
        self.materia = materia
        self.nota = 0.0

    def get_estudiante(self):
        return self.estudiante

    def registrar_nota(self, nota):
        if 0 <= nota <= 100:
            self.nota = float(nota)
        else:
            print("Nota inválida")

    def calcular_nota(self):
        return float(self.nota)


# CLASE ACTA
class Acta:

    def __init__(self, materia):
        self.fecha = date.today()

        contenido = []

        contenido.append(
            f"ACTA {materia.get_codigo()} - {self.fecha}"
        )

        for i in materia.get_inscripciones():
            contenido.append(
                f"{i.get_estudiante().get_nombre()}: "
                f"{i.calcular_nota():.1f}"
            )

        self.contenido = "\n".join(contenido)

    def __str__(self):
        return self.contenido


# CLASE PRINCIPAL
class SistemaAcademico:

    @staticmethod
    def main():

        # COMPOSICIÓN
        umsa = Universidad("UMSA")
        informatica = umsa.crear_carrera("Informática")

        # AGREGACIÓN
        docente = Docente(
            "Ana Alba",
            "1234567",
            "Ingeniería de Software"
        )
        informatica.agregar_docente(docente)
        # ASOCIACIÓN
        poo = Materia("INF-121", 6)
        docente.dictar(poo)

        # COMPOSICIÓN: HORARIOS
        poo.agregar_horario(
            date(2026, 7, 2), "Aula 101"
        )
        poo.agregar_horario(
            date(2026, 7, 9), "Aula 101"
        )
        # ESTUDIANTES E INSCRIPCIONES
        e1 = Estudiante(
            "Carlos Flores", "7654321", "E-001"
        )
        e2 = Estudiante(
            "Maria Salas", "7654322", "E-002"
        )
        i1 = e1.inscribirse(poo)
        i2 = e2.inscribirse(poo)

        i1.registrar_nota(85.0)
        i2.registrar_nota(92.0)

        # HERENCIA Y POLIMORFISMO
        personas = [docente, e1, e2]
        print("===== PERSONAS =====")
        for p in personas:
            print(p)
        # INTERFAZ CALIFICABLE
        c = i1
        print("\n===== NOTA =====")

        print(
            f"Nota de {e1.get_nombre()}: "
            f"{c.calcular_nota():.1f}"
        )
        # DEPENDENCIA: GENERAR ACTA
        acta = docente.generar_acta(poo)

        print("\n===== ACTA =====")

        print(acta)
# EJECUTAR PROGRAMA
if __name__ == "__main__":
    SistemaAcademico.main()
