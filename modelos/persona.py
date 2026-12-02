# -*- coding: utf-8 -*-
"""
Clase base abstracta Persona.

Aplica dos pilares de la POO:

* ABSTRACCIÓN: representa a cualquier miembro de la comunidad universitaria
  sin ser Estudiante ni Docente, y no se puede instanciar.
* ENCAPSULAMIENTO: todos los atributos son privados (self.__nombre) y solo
  se modifican por medio de setters que validan el dato.
"""

from abc import ABC, abstractmethod


class Persona(ABC):
    """Clase abstracta con los datos comunes de estudiantes y docentes."""

    def __init__(self, identificacion, nombre, email):
        """Guarda la identificación, el nombre y el email ya validados."""
        self.set_identificacion(identificacion)
        self.set_nombre(nombre)
        self.set_email(email)

    def get_identificacion(self):
        """Devuelve la identificación de la persona."""
        return self.__identificacion

    def set_identificacion(self, valor):
        """Valida que la identificación no esté vacía."""
        texto = str(valor).strip()
        if texto == "":
            raise ValueError("La identificación no puede estar vacía")
        self.__identificacion = texto

    def get_id(self):
        """Alias de get_identificacion(), lo usan los repositorios."""
        return self.get_identificacion()

    def get_nombre(self):
        """Devuelve el nombre completo."""
        return self.__nombre

    def set_nombre(self, valor):
        """Valida que el nombre tenga al menos 3 caracteres."""
        texto = str(valor).strip()
        if len(texto) < 3:
            raise ValueError("El nombre debe tener al menos 3 caracteres")
        self.__nombre = texto

    def get_email(self):
        """Devuelve el correo electrónico."""
        return self.__email

    def set_email(self, valor):
        """Valida que el correo tenga la forma usuario@dominio."""
        texto = str(valor).strip()
        if "@" not in texto or texto.startswith("@") or texto.endswith("@"):
            raise ValueError("El email debe tener el formato usuario@dominio")
        self.__email = texto

    @abstractmethod
    def mostrar_info(self):
        """Cada subclase imprime su propia información (POLIMORFISMO)."""
        raise NotImplementedError("La subclase debe implementar mostrar_info()")
