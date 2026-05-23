from .estudiante import Estudiante
from .asignatura import Asignatura
from .nota import Nota

class RegistroNotas:
    def __init__(self):
        self._estudiantes = []
        self._asignaturas = []
        self._notas = []

    def agregar_estudiante(self, matricula: str, nombre: str):
        if not any(e.matricula == matricula for e in self._estudiantes):
            nuevo_estudiante = Estudiante(matricula, nombre)
            self._estudiantes.append(nuevo_estudiante)

    def agregar_asignatura(self, codigo: str, nombre: str):
        if not any(a.codigo == codigo for a in self._asignaturas):
            nueva_asignatura = Asignatura(codigo, nombre)
            self._asignaturas.append(nueva_asignatura)

    def registrar_nota(self, matricula: str, codigo_asignatura: str, calificacion: float):
        estudiante = next((e for e in self._estudiantes if e.matricula == matricula), None)
        asignatura = next((a for a in self._asignaturas if a.codigo == codigo_asignatura), None)

        if estudiante and asignatura:
            nueva_nota = Nota(estudiante, asignatura, calificacion)
            self._notas.append(nueva_nota)
        else:
            print(f"Error: No se pudo registrar la nota. Estudiante o Asignatura no encontrados.")

    def obtener_notas_estudiante(self, matricula: str) -> list:
        return [n for n in self._notas if n.estudiante.matricula == matricula]
    def promedio_estudiante(self, matricula: str) -> float:
        notas_est = self.obtener_notas_estudiante(matricula)
        if not notas_est:
            return 0.0
        
        total = sum(n.calificacion for n in notas_est)
        return round(total / len(notas_est), 2)