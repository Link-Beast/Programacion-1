# -*- coding: utf-8 -*-
"""
Pruebas unitarias del SGA (pytest).

Cubren los cuatro pilares de la POO, las tres relaciones y las validaciones.
No necesitan MySQL: prueban solo el modelo de dominio y los gestores.

Ejecutar desde la carpeta del proyecto:
    pytest pruebas/ -v
"""

import os
import sys

import pytest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RAIZ not in sys.path:
    sys.path.insert(0, RAIZ)

from modelos.calificacion import Calificacion   # noqa: E402
from modelos.curso import Curso                 # noqa: E402
from modelos.docente import Docente             # noqa: E402
from modelos.estudiante import Estudiante       # noqa: E402
from modelos.matricula import Matricula         # noqa: E402
from modelos.persona import Persona             # noqa: E402
from servicios.gestor_cursos import GestorCursos            # noqa: E402
from servicios.gestor_estudiantes import GestorEstudiantes  # noqa: E402


def crear_estudiante():
    """Devuelve un estudiante válido reutilizable en varias pruebas."""
    return Estudiante("EST001", "Ana Ruiz", "ana@correo.com", "ING-SIS-01")


def crear_docente():
    """Devuelve un docente válido reutilizable en varias pruebas."""
    return Docente("DOC001", "Dr. Lopez", "lopez@correo.com", "POO")


# ----------------------------------------------------------------------
# 1. Encapsulamiento y abstracción
# ----------------------------------------------------------------------
def test_estudiante_valido():
    """El getter devuelve el nombre y el atributo privado queda encapsulado."""
    estudiante = crear_estudiante()
    assert estudiante.get_nombre() == "Ana Ruiz"
    assert estudiante.get_email() == "ana@correo.com"


def test_persona_es_abstracta():
    """Persona no se puede instanciar: es la clase base (abstracción)."""
    with pytest.raises(TypeError):
        Persona("123", "Persona Generica", "generica@correo.com")  # pylint: disable=abstract-class-instantiated


def test_nombre_vacio_lanza_error():
    """El setter del nombre valida que no llegue vacío."""
    with pytest.raises(ValueError):
        Estudiante("EST002", "Al", "al@correo.com", "ING-SIS-02")


def test_email_invalido_lanza_error():
    """El setter del email exige el formato usuario@dominio."""
    with pytest.raises(ValueError):
        Estudiante("EST003", "Luis Pena", "correo-sin-arroba", "ING-SIS-03")


# ----------------------------------------------------------------------
# 2. Validación de calificaciones (composición)
# ----------------------------------------------------------------------
def test_calificacion_invalida():
    """Una nota mayor a 5.0 debe lanzar ValueError."""
    with pytest.raises(ValueError):
        Calificacion("Parcial", 6.0)


def test_calificacion_valida():
    """Una nota dentro del rango se guarda correctamente."""
    calificacion = Calificacion("Parcial", 4.5)
    assert calificacion.get_nota() == 4.5
    with pytest.raises(ValueError):
        calificacion.set_nota(-1.0)


# ----------------------------------------------------------------------
# 3. Composición y promedio
# ----------------------------------------------------------------------
def test_promedio_correcto():
    """La matrícula promedia sus propias calificaciones (composición R5)."""
    estudiante = crear_estudiante()
    matricula = Matricula(estudiante, "IS-101")
    matricula.agregar_calificacion("Parcial", 4.0)
    matricula.agregar_calificacion("Final", 5.0)
    assert matricula.promedio() == 4.5
    assert len(matricula.get_calificaciones()) == 2


def test_calificaciones_son_internas():
    """Las calificaciones viven dentro y no se manipulan por fuera (R5)."""
    matricula = Matricula(crear_estudiante(), Curso("IS-102", "Estructuras", 4, 25))
    matricula.agregar_calificacion("Quiz", 3.0)
    lista_externa = matricula.get_calificaciones()
    lista_externa.clear()
    assert len(matricula.get_calificaciones()) == 1
    assert matricula.promedio() == 3.0


# ----------------------------------------------------------------------
# 4. Herencia y polimorfismo
# ----------------------------------------------------------------------
def test_mostrar_info_polimorfismo():
    """El mismo método responde distinto en Estudiante y en Docente."""
    estudiante = crear_estudiante()
    docente = crear_docente()
    assert estudiante.mostrar_info() != docente.mostrar_info()
    assert "Estudiante" in estudiante.mostrar_info()
    assert "Docente" in docente.mostrar_info()


def test_estudiante_hereda_de_persona():
    """Estudiante y Docente son Persona (herencia con super().__init__())."""
    assert isinstance(crear_estudiante(), Persona)
    assert isinstance(crear_docente(), Persona)


# ----------------------------------------------------------------------
# 5. Asociación, agregación y cardinalidades
# ----------------------------------------------------------------------
def test_asociacion_curso_docente():
    """Curso y Docente quedan asociados en los dos sentidos (R3)."""
    docente = crear_docente()
    curso = Curso("IS-101", "Programacion I", 4, 30)
    assert curso.get_docente() is None
    docente.asignar_curso(curso)
    assert curso.get_docente() is docente
    assert curso in docente.get_cursos()
    assert curso.hay_cupo(0) is True


def test_agregacion_gestor_estudiantes():
    """El gestor agrupa estudiantes y no los destruye al eliminarlos (R7)."""
    gestor = GestorEstudiantes()
    estudiante = crear_estudiante()
    gestor.registrar(estudiante)
    assert gestor.buscar_por_id("EST001") is estudiante
    assert len(gestor.listar()) == 1
    assert gestor.eliminar("EST001") is True
    assert len(gestor.listar()) == 0
    assert estudiante.get_nombre() == "Ana Ruiz"


def test_gestor_rechaza_estudiante_repetido():
    """No se puede registrar dos veces la misma identificación."""
    gestor = GestorEstudiantes()
    gestor.registrar(crear_estudiante())
    with pytest.raises(ValueError):
        gestor.registrar(crear_estudiante())


def test_gestor_cursos_matricula_y_reporte():
    """El gestor crea la matrícula, respeta el cupo y arma el reporte (R8)."""
    gestor = GestorCursos()
    curso = Curso("IS-101", "Programacion I", 4, 1)
    gestor.crear_curso(curso)
    estudiante = crear_estudiante()
    matricula = gestor.matricular(estudiante, curso)
    assert matricula.get_codigo_curso() == "IS-101"
    assert gestor.contar_matriculas("IS-101") == 1
    assert len(gestor.reporte_matriculas()) == 1
    with pytest.raises(ValueError):
        gestor.matricular(crear_estudiante(), curso)
