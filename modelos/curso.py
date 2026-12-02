# -*- coding: utf-8 -*-
"""
Clase Curso.

ASOCIACIÓN (R3): un curso tiene cero o un docente asignado y ese docente
puede dictar muchos cursos. Ninguno de los dos depende del ciclo de vida del
otro: si el docente desaparece, el curso sigue existiendo.
"""


class Curso:
    """Oferta académica con código, créditos, cupo y docente asignado."""

    def __init__(self, codigo, nombre, creditos=3, cupo_maximo=30):
        """Crea el curso con un docente opcional (R3: 0..1)."""
        self.__docente = None
        self.set_codigo(codigo)
        self.set_nombre(nombre)
        self.set_creditos(creditos)
        self.set_cupo_maximo(cupo_maximo)

    def get_codigo(self):
        """Devuelve el código del curso."""
        return self.__codigo

    def set_codigo(self, valor):
        """Valida que el código no esté vacío."""
        texto = str(valor).strip()
        if texto == "":
            raise ValueError("El código del curso no puede estar vacío")
        self.__codigo = texto

    def get_nombre(self):
        """Devuelve el nombre del curso."""
        return self.__nombre

    def set_nombre(self, valor):
        """Valida que el nombre del curso no esté vacío."""
        texto = str(valor).strip()
        if len(texto) < 3:
            raise ValueError("El nombre del curso debe tener al menos 3 caracteres")
        self.__nombre = texto

    def get_creditos(self):
        """Devuelve el número de créditos."""
        return self.__creditos

    def set_creditos(self, valor):
        """Valida que los créditos sean un entero entre 1 y 10."""
        numero = int(valor)
        if numero < 1 or numero > 10:
            raise ValueError("Los créditos deben estar entre 1 y 10")
        self.__creditos = numero

    def get_cupo_maximo(self):
        """Devuelve el cupo máximo del curso."""
        return self.__cupo_maximo

    def set_cupo_maximo(self, valor):
        """Valida que el cupo sea un entero mayor que cero."""
        numero = int(valor)
        if numero < 1:
            raise ValueError("El cupo máximo debe ser mayor que cero")
        self.__cupo_maximo = numero

    def asignar_docente(self, docente):
        """Asigna (o reemplaza) el docente del curso. Asociación R3."""
        self.__docente = docente

    def get_docente(self):
        """Devuelve el docente asignado o None si todavía no tiene."""
        return self.__docente

    def hay_cupo(self, matriculados=0):
        """Indica si el curso todavía admite matrículas."""
        return matriculados < self.__cupo_maximo

    def mostrar_info(self):
        """Devuelve la información del curso."""
        nombre_docente = "sin asignar"
        if self.__docente is not None:
            nombre_docente = self.__docente.get_nombre()
        return (f"Curso | Código: {self.__codigo} | Nombre: {self.__nombre} | "
                f"Créditos: {self.__creditos} | Cupo: {self.__cupo_maximo} | "
                f"Docente: {nombre_docente}")
