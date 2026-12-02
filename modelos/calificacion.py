# -*- coding: utf-8 -*-
"""
Clase Calificacion.

COMPOSICIÓN (R5): la calificación nace dentro de la matrícula y desaparece
con ella. En MySQL se refuerza con ON DELETE CASCADE.
"""


class Calificacion:
    """Nota de una actividad de una matrícula. Valida el rango 0.0 a 5.0."""

    def __init__(self, actividad, nota):
        """Guarda la actividad y valida la nota por medio del setter."""
        self.set_actividad(actividad)
        self.set_nota(nota)

    def get_actividad(self):
        """Devuelve el nombre de la actividad."""
        return self.__actividad

    def set_actividad(self, valor):
        """Valida que la actividad no esté vacía."""
        texto = str(valor).strip()
        if texto == "":
            raise ValueError("La actividad no puede estar vacía")
        self.__actividad = texto

    def get_nota(self):
        """Devuelve la nota."""
        return self.__nota

    def set_nota(self, valor):
        """Valida que la nota esté entre 0.0 y 5.0 (si no, lanza ValueError)."""
        numero = float(valor)
        if numero < 0.0 or numero > 5.0:
            raise ValueError("La nota debe estar entre 0.0 y 5.0")
        self.__nota = round(numero, 1)

    def mostrar_info(self):
        """Devuelve la actividad y su nota."""
        return f"Calificación | Actividad: {self.__actividad} | Nota: {self.__nota:.1f}"
