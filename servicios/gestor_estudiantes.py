# -*- coding: utf-8 -*-
"""
GestorEstudiantes.

AGREGACIÓN (R7, rombo hueco): el gestor agrupa estudiantes, pero los
estudiantes existen sin él. Si el gestor desaparece, ningún estudiante se
destruye; por eso la relación es débil.
"""


class GestorEstudiantes:
    """Administra la lista de estudiantes registrados en el sistema."""

    def __init__(self):
        """Crea el gestor con la lista vacía."""
        self.__estudiantes = []

    def registrar(self, estudiante):
        """Agrega un estudiante y evita identificaciones repetidas."""
        if self.buscar_por_id(estudiante.get_identificacion()) is not None:
            raise ValueError("Ya existe un estudiante con esa identificación")
        self.__estudiantes.append(estudiante)

    def buscar_por_id(self, id_estudiante):
        """Devuelve el estudiante con esa identificación o None."""
        for estudiante in self.__estudiantes:
            if estudiante.get_identificacion() == id_estudiante:
                return estudiante
        return None

    def listar(self):
        """Devuelve la lista de estudiantes registrados."""
        return list(self.__estudiantes)

    def eliminar(self, id_estudiante):
        """Retira al estudiante de la lista (no lo destruye).

        Devuelve True si lo encontró y lo retiró, False si no existía.
        """
        estudiante = self.buscar_por_id(id_estudiante)
        if estudiante is None:
            return False
        self.__estudiantes.remove(estudiante)
        return True
