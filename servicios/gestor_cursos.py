# -*- coding: utf-8 -*-
"""
GestorCursos.

Administra el catálogo de cursos (R9 «administra»), crea las matrículas
(R8 «gestiona») y valida el cupo antes de matricular.
"""

from modelos.matricula import Matricula


class GestorCursos:
    """Administra cursos y matrículas del sistema."""

    def __init__(self):
        """Crea el gestor con las dos listas vacías."""
        self.__cursos = []
        self.__matriculas = []

    def crear_curso(self, curso):
        """Agrega un curso y evita códigos repetidos."""
        if self.buscar_curso(curso.get_codigo()) is not None:
            raise ValueError("Ya existe un curso con ese código")
        self.__cursos.append(curso)

    def buscar_curso(self, codigo):
        """Devuelve el curso con ese código o None."""
        for curso in self.__cursos:
            if curso.get_codigo() == codigo:
                return curso
        return None

    def listar_cursos(self):
        """Devuelve la lista de cursos del catálogo."""
        return list(self.__cursos)

    def contar_matriculas(self, codigo_curso):
        """Cuenta cuántas matrículas tiene un curso."""
        total = 0
        for matricula in self.__matriculas:
            if matricula.get_codigo_curso() == codigo_curso:
                total = total + 1
        return total

    def buscar_matricula(self, id_estudiante, codigo_curso):
        """Devuelve la matrícula del estudiante en ese curso o None."""
        for matricula in self.__matriculas:
            mismo_estudiante = matricula.get_estudiante().get_identificacion() == id_estudiante
            mismo_curso = matricula.get_codigo_curso() == codigo_curso
            if mismo_estudiante and mismo_curso:
                return matricula
        return None

    def matricular(self, estudiante, curso):
        """Matricula al estudiante en el curso y devuelve la matrícula.

        Valida que no esté matriculado dos veces y que quede cupo (R4/R6).
        """
        if self.buscar_matricula(estudiante.get_identificacion(), curso.get_codigo()):
            raise ValueError("El estudiante ya está matriculado en ese curso")
        if not curso.hay_cupo(self.contar_matriculas(curso.get_codigo())):
            raise ValueError("El curso no tiene cupo disponible")
        matricula = Matricula(estudiante, curso)
        self.__matriculas.append(matricula)
        return matricula

    def listar_matriculas(self):
        """Devuelve todas las matrículas."""
        return list(self.__matriculas)

    def listar_matriculas_estudiante(self, id_estudiante):
        """Devuelve las matrículas de un estudiante."""
        lista = []
        for matricula in self.__matriculas:
            if matricula.get_estudiante().get_identificacion() == id_estudiante:
                lista.append(matricula)
        return lista

    def registrar_matricula(self, matricula):
        """Agrega una matrícula que ya existe en MySQL (carga inicial)."""
        self.__matriculas.append(matricula)

    def eliminar_matricula(self, id_estudiante, codigo_curso):
        """Quita una matrícula de la lista. Devuelve True si la encontró."""
        matricula = self.buscar_matricula(id_estudiante, codigo_curso)
        if matricula is None:
            return False
        self.__matriculas.remove(matricula)
        return True

    def eliminar_matriculas_estudiante(self, id_estudiante):
        """Quita de la lista todas las matrículas de un estudiante."""
        for matricula in self.listar_matriculas_estudiante(id_estudiante):
            self.__matriculas.remove(matricula)

    def reporte_matriculas(self):
        """Devuelve un resumen en texto de cada matrícula."""
        reporte = []
        for matricula in self.__matriculas:
            reporte.append(matricula.mostrar_info())
        return reporte
