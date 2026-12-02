# -*- coding: utf-8 -*-
"""
DocenteRepositorio (patrón repositorio).

Traduce objetos Docente a filas de la tabla docentes. Es necesario para que
la llave foránea cursos.docente_id (asociación R3) tenga a quién apuntar.
"""

from database.conexion import obtener_conexion
from modelos.docente import Docente

CAMPOS = "id, nombre, email, especialidad, titulo"


class DocenteRepositorio:
    """Operaciones CRUD sobre la tabla docentes."""

    def guardar(self, docente):
        """Inserta un docente nuevo en MySQL."""
        sql = f"INSERT INTO docentes ({CAMPOS}) VALUES (%s, %s, %s, %s, %s)"
        datos = (docente.get_identificacion(), docente.get_nombre(),
                 docente.get_email(), docente.get_especialidad(),
                 docente.get_titulo())
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, datos)
            conexion.commit()

    def buscar_por_id(self, id_docente):
        """Devuelve el docente con esa identificación o None."""
        sql = f"SELECT {CAMPOS} FROM docentes WHERE id = %s"
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, (id_docente,))
                fila = cursor.fetchone()
        if fila is None:
            return None
        return Docente(fila[0], fila[1], fila[2], fila[3], fila[4])

    def listar_todos(self):
        """Devuelve todos los docentes ordenados por nombre."""
        sql = f"SELECT {CAMPOS} FROM docentes ORDER BY nombre"
        lista = []
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql)
                filas = cursor.fetchall()
        for fila in filas:
            lista.append(Docente(fila[0], fila[1], fila[2], fila[3], fila[4]))
        return lista

    def eliminar(self, id_docente):
        """Borra el docente. Devuelve True si lo encontró."""
        sql = "DELETE FROM docentes WHERE id = %s"
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, (id_docente,))
                eliminadas = cursor.rowcount
            conexion.commit()
        return eliminadas > 0
