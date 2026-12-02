# -*- coding: utf-8 -*-
"""
Clase Docente.

HERENCIA (R2): hereda de Persona. Agrega la especialidad, el título y la
lista de cursos que dicta (ASOCIACIÓN R3).
"""

from modelos.persona import Persona


class Docente(Persona):
    """Miembro de la comunidad universitaria que dicta cursos."""

    def __init__(self, identificacion, nombre, email, especialidad, titulo="No registrado"):
        """Crea el docente y valida sus propios atributos."""
        super().__init__(identificacion, nombre, email)
        self.__cursos = []
        self.set_especialidad(especialidad)
        self.set_titulo(titulo)

    def get_especialidad(self):
        """Devuelve la especialidad del docente."""
        return self.__especialidad

    def set_especialidad(self, valor):
        """Valida que la especialidad no esté vacía."""
        texto = str(valor).strip()
        if texto == "":
            raise ValueError("La especialidad no puede estar vacía")
        self.__especialidad = texto

    def get_titulo(self):
        """Devuelve el título académico del docente."""
        return self.__titulo

    def set_titulo(self, valor):
        """Valida que el título no esté vacío."""
        texto = str(valor).strip()
        if texto == "":
            raise ValueError("El título no puede estar vacío")
        self.__titulo = texto

    def asignar_curso(self, curso):
        """Agrega un curso a la lista y deja la relación en los dos sentidos.

        Materializa la asociación R3: 0..1 docente <--> 0..* cursos.
        """
        if curso not in self.__cursos:
            self.__cursos.append(curso)
        curso.asignar_docente(self)

    def get_cursos(self):
        """Devuelve la lista de cursos que dicta el docente."""
        return list(self.__cursos)

    def mostrar_info(self):
        """Devuelve la información del docente (POLIMORFISMO)."""
        return (f"Docente | ID: {self.get_identificacion()} | Nombre: {self.get_nombre()} | "
                f"Email: {self.get_email()} | Especialidad: {self.__especialidad} | "
                f"Título: {self.__titulo} | Cursos: {len(self.__cursos)}")
