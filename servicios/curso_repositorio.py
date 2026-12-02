# -*- coding: utf-8 -*-
"""
CursoRepositorio (patrón repositorio).

Traduce objetos Curso a filas de la tabla cursos y reconstruye la asociación
R3 con el docente cuando la columna docente_id no está vacía.
"""

from database.conexion import obtener_conexion
from modelos.curso import Curso
from servicios.docente_repositorio import DocenteRepositorio

CAMPOS = "codigo, nombre, creditos, cupo_maximo, docente_id"


class CursoRepositorio:
    """Operaciones CRUD sobre la tabla cursos."""

    def __init__(self):
        """Prepara el repositorio del docente para armar la asociación R3."""
        self.__docentes = DocenteRepositorio()

    def guardar(self, curso):
        """Inserta un curso nuevo en MySQL."""
        docente = curso.get_docente()
        docente_id = None
        if docente is not None:
            docente_id = docente.get_identificacion()
        sql = f"INSERT INTO cursos ({CAMPOS}) VALUES (%s, %s, %s, %s, %s)"
        datos = (curso.get_codigo(), curso.get_nombre(), curso.get_creditos(),
                 curso.get_cupo_maximo(), docente_id)
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, datos)
            conexion.commit()

    def actualizar_docente(self, curso):
        """Actualiza la llave foránea docente_id de un curso ya guardado."""
        docente = curso.get_docente()
        docente_id = None
        if docente is not None:
            docente_id = docente.get_identificacion()
        sql = "UPDATE cursos SET docente_id = %s WHERE codigo = %s"
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, (docente_id, curso.get_codigo()))
            conexion.commit()

    def buscar_por_codigo(self, codigo):
        """Devuelve el curso con ese código (con su docente) o None."""
        sql = f"SELECT {CAMPOS} FROM cursos WHERE codigo = %s"
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, (codigo,))
                fila = cursor.fetchone()
        if fila is None:
            return None
        return self.__armar_curso(fila)

    def listar_todos(self):
        """Devuelve todos los cursos ordenados por código."""
        sql = f"SELECT {CAMPOS} FROM cursos ORDER BY codigo"
        lista = []
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql)
                filas = cursor.fetchall()
        for fila in filas:
            lista.append(self.__armar_curso(fila))
        return lista

    def eliminar(self, codigo):
        """Borra el curso. Devuelve True si lo encontró."""
        sql = "DELETE FROM cursos WHERE codigo = %s"
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, (codigo,))
                eliminadas = cursor.rowcount
            conexion.commit()
        return eliminadas > 0

    def __armar_curso(self, fila):
        """Convierte una fila de MySQL en un objeto Curso con su docente."""
        curso = Curso(fila[0], fila[1], fila[2], fila[3])
        if fila[4] is not None:
            docente = self.__docentes.buscar_por_id(fila[4])
            if docente is not None:
                curso.asignar_docente(docente)
        return curso
