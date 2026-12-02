# -*- coding: utf-8 -*-
"""
EstudianteRepositorio (patrón repositorio).

La clase de dominio Estudiante no conoce SQL: toda la traducción entre el
objeto y la tabla estudiantes vive aquí.
"""

from database.conexion import obtener_conexion
from modelos.estudiante import Estudiante

CAMPOS = "id, nombre, email, codigo, programa"


class EstudianteRepositorio:
    """Operaciones CRUD sobre la tabla estudiantes."""

    def guardar(self, estudiante):
        """Inserta un estudiante nuevo en MySQL."""
        sql = f"INSERT INTO estudiantes ({CAMPOS}) VALUES (%s, %s, %s, %s, %s)"
        datos = (estudiante.get_identificacion(), estudiante.get_nombre(),
                 estudiante.get_email(), estudiante.get_codigo(),
                 estudiante.get_programa())
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, datos)
            conexion.commit()

    def buscar_por_id(self, id_estudiante):
        """Devuelve el estudiante con esa identificación o None."""
        sql = f"SELECT {CAMPOS} FROM estudiantes WHERE id = %s"
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, (id_estudiante,))
                fila = cursor.fetchone()
        if fila is None:
            return None
        return Estudiante(fila[0], fila[1], fila[2], fila[3], fila[4])

    def listar_todos(self):
        """Devuelve todos los estudiantes ordenados por nombre."""
        sql = f"SELECT {CAMPOS} FROM estudiantes ORDER BY nombre"
        lista = []
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql)
                filas = cursor.fetchall()
        for fila in filas:
            lista.append(Estudiante(fila[0], fila[1], fila[2], fila[3], fila[4]))
        return lista

    def eliminar(self, id_estudiante):
        """Borra el estudiante. Devuelve True si lo encontró."""
        sql = "DELETE FROM estudiantes WHERE id = %s"
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, (id_estudiante,))
                eliminadas = cursor.rowcount
            conexion.commit()
        return eliminadas > 0
