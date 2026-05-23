from .estudiante import Estudiante
from .asignatura import Asignatura

class Nota:
    def __init__(self, estudiante: Estudiante, asignatura: Asignatura, calificacion: float):
        self._estudiante = estudiante
        self._asignatura = asignatura
        self._calificacion = calificacion

    @property
    def estudiante(self) -> Estudiante:
        return self._estudiante

    @property
    def asignatura(self) -> Asignatura:
        return self._asignatura

    @property
    def calificacion(self) -> float:
        return self._calificacion