# -*- coding: utf-8 -*-
"""
Clase Estudiante.

HERENCIA (R1): hereda de Persona y reutiliza nombre, identificación y email
llamando a super().__init__(). Aporta código, programa y promedio.
"""

from modelos.persona import Persona


class Estudiante(Persona):
    """Miembro de la comunidad universitaria que se matricula en cursos."""

    def __init__(self, identificacion, nombre, email, codigo, programa="No registrado"):
        """Crea el estudiante y valida sus propios atributos."""
        super().__init__(identificacion, nombre, email)
        self.__promedio = 0.0
        self.set_codigo(codigo)
        self.set_programa(programa)

    def get_codigo(self):
        """Devuelve el código estudiantil."""
        return self.__codigo

    def set_codigo(self, valor):
        """Valida que el código no esté vacío."""
        texto = str(valor).strip()
        if texto == "":
            raise ValueError("El código del estudiante no puede estar vacío")
        self.__codigo = texto

    def get_programa(self):
        """Devuelve el programa académico."""
        return self.__programa

    def set_programa(self, valor):
        """Valida que el programa no esté vacío."""
        texto = str(valor).strip()
        if texto == "":
            raise ValueError("El programa no puede estar vacío")
        self.__programa = texto

    def get_promedio(self):
        """Devuelve el último promedio calculado."""
        return self.__promedio

    def set_promedio(self, valor):
        """Valida y guarda un promedio entre 0.0 y 5.0."""
        numero = float(valor)
        if numero < 0.0 or numero > 5.0:
            raise ValueError("El promedio debe estar entre 0.0 y 5.0")
        self.__promedio = round(numero, 2)

    def calcular_promedio(self, matriculas=None):
        """Calcula el promedio del estudiante.

        Si recibe la lista de sus matrículas, promedia el promedio de cada
        matrícula que tenga notas y guarda el resultado. Si se llama sin
        argumentos, devuelve el último promedio calculado.
        """
        if matriculas is not None:
            suma = 0.0
            cantidad = 0
            for matricula in matriculas:
                if len(matricula.get_calificaciones()) == 0:
                    continue
                suma = suma + matricula.promedio()
                cantidad = cantidad + 1
            self.set_promedio(suma / cantidad if cantidad > 0 else 0.0)
        return self.__promedio

    def mostrar_info(self):
        """Devuelve la información del estudiante (POLIMORFISMO)."""
        return (f"Estudiante | ID: {self.get_identificacion()} | Nombre: {self.get_nombre()} | "
                f"Email: {self.get_email()} | Código: {self.__codigo} | "
                f"Programa: {self.__programa} | Promedio: {self.__promedio:.1f}")
