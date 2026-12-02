# -*- coding: utf-8 -*-
"""
Clase Matricula.

Es la clase asociativa que resuelve el muchos a muchos entre Estudiante y
Curso (R4 y R6) y la que CONTIENE las calificaciones (COMPOSICIÓN R5).
"""

import datetime

from modelos.calificacion import Calificacion


class Matricula:
    """Vincula a un estudiante con un curso y guarda sus calificaciones."""

    def __init__(self, estudiante, curso):
        """Crea la matrícula.

        El curso puede llegar como objeto Curso o como su código en texto,
        tal como aparece en el ejemplo de pruebas del enunciado.
        """
        self.__id = 0
        self.__estudiante = estudiante
        self.__curso = curso
        self.__calificaciones = []
        self.__fecha = str(datetime.date.today())

    def get_id(self):
        """Devuelve el id de la matrícula (0 mientras no esté en MySQL)."""
        return self.__id

    def set_id(self, valor):
        """Guarda el id que devuelve MySQL al insertar la matrícula."""
        self.__id = int(valor)

    def get_estudiante(self):
        """Devuelve el estudiante matriculado (R6: 1 estudiante)."""
        return self.__estudiante

    def get_curso(self):
        """Devuelve el curso matriculado (R4: 1 curso)."""
        return self.__curso

    def get_codigo_curso(self):
        """Devuelve el código del curso, venga como objeto o como texto."""
        if isinstance(self.__curso, str):
            return self.__curso
        return self.__curso.get_codigo()

    def get_nombre_curso(self):
        """Devuelve el nombre del curso para mostrarlo en los reportes."""
        if isinstance(self.__curso, str):
            return self.__curso
        return self.__curso.get_nombre()

    def get_fecha(self):
        """Devuelve la fecha en que se creó la matrícula."""
        return self.__fecha

    def get_calificaciones(self):
        """Devuelve la lista de calificaciones de la matrícula."""
        return list(self.__calificaciones)

    def agregar_calificacion(self, actividad, nota):
        """Crea una calificación nueva y la guarda dentro de la matrícula.

        Aquí se ve la COMPOSICIÓN (R5): el objeto Calificacion se construye
        dentro de la matrícula y no existe por fuera de ella.
        """
        calificacion = Calificacion(actividad, nota)
        self.__calificaciones.append(calificacion)
        return calificacion

    def promedio(self):
        """Devuelve el promedio de las notas (0.0 si no hay calificaciones)."""
        if len(self.__calificaciones) == 0:
            return 0.0
        suma = 0.0
        for calificacion in self.__calificaciones:
            suma = suma + calificacion.get_nota()
        return round(suma / len(self.__calificaciones), 2)

    def mostrar_info(self):
        """Devuelve el resumen de la matrícula."""
        return (f"Matrícula #{self.__id} | Estudiante: {self.__estudiante.get_nombre()} "
                f"({self.__estudiante.get_identificacion()}) | Curso: {self.get_codigo_curso()} "
                f"- {self.get_nombre_curso()} | Notas: {len(self.__calificaciones)} | "
                f"Promedio: {self.promedio():.1f} | Fecha: {self.__fecha}")
