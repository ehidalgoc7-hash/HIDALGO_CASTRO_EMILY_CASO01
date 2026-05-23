class Estudiante:
    def __init__(self, matricula: str, nombre: str):
        self._matricula = matricula
        self._nombre = nombre

    @property
    def matricula(self) -> str:
        return self._matricula

    @property
    def nombre(self) -> str:
        return self._nombre