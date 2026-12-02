# -*- coding: utf-8 -*-
"""
MatriculaRepositorio (patrón repositorio).

Traduce objetos Matricula a filas de la tabla matriculas, guarda sus
calificaciones y reconstruye las relaciones R4 y R6 al leer.
"""

from database.conexion import obtener_conexion
from modelos.curso import Curso
from modelos.estudiante import Estudiante
from modelos.matricula import Matricula

SQL_MATRICULAS = """
    SELECT m.id, e.id, e.nombre, e.email, e.codigo, e.programa,
           c.codigo, c.nombre, c.creditos, c.cupo_maximo
    FROM matriculas m
    JOIN estudiantes e ON e.id = m.estudiante_id
    JOIN cursos c ON c.codigo = m.curso_codigo
"""


class MatriculaRepositorio:
    """Operaciones de persistencia sobre matriculas y calificaciones."""

    def guardar(self, matricula):
        """Inserta la matrícula y todas sus calificaciones."""
        sql = "INSERT INTO matriculas (estudiante_id, curso_codigo) VALUES (%s, %s)"
        datos = (matricula.get_estudiante().get_identificacion(),
                 matricula.get_codigo_curso())
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, datos)
                matricula.set_id(cursor.lastrowid)
            conexion.commit()

    def guardar_calificacion(self, matricula, calificacion):
        """Inserta una calificación asociada a la matrícula (composición R5)."""
        sql = "INSERT INTO calificaciones (matricula_id, actividad, nota) VALUES (%s, %s, %s)"
        datos = (matricula.get_id(), calificacion.get_actividad(), calificacion.get_nota())
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, datos)
            conexion.commit()

    def listar_todos(self):
        """Devuelve todas las matrículas con estudiante, curso y notas."""
        lista = []
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(SQL_MATRICULAS + " ORDER BY m.id")
                filas = cursor.fetchall()
                cursor.execute("SELECT matricula_id, actividad, nota "
                               "FROM calificaciones ORDER BY id")
                notas = cursor.fetchall()
        for fila in filas:
            matricula = self.__armar_matricula(fila)
            self.__cargar_notas(matricula, notas)
            lista.append(matricula)
        return lista

    def listar_por_estudiante(self, id_estudiante):
        """Devuelve las matrículas de un estudiante."""
        lista = []
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(SQL_MATRICULAS + " WHERE m.estudiante_id = %s ORDER BY m.id",
                               (id_estudiante,))
                filas = cursor.fetchall()
                cursor.execute("SELECT matricula_id, actividad, nota "
                               "FROM calificaciones ORDER BY id")
                notas = cursor.fetchall()
        for fila in filas:
            matricula = self.__armar_matricula(fila)
            self.__cargar_notas(matricula, notas)
            lista.append(matricula)
        return lista

    def eliminar(self, id_matricula):
        """Borra la matrícula; MySQL borra en cascada sus calificaciones."""
        sql = "DELETE FROM matriculas WHERE id = %s"
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, (id_matricula,))
                eliminadas = cursor.rowcount
            conexion.commit()
        return eliminadas > 0

    def eliminar_por_estudiante(self, id_estudiante):
        """Borra todas las matrículas de un estudiante (antes de borrarlo)."""
        sql = "DELETE FROM matriculas WHERE estudiante_id = %s"
        with obtener_conexion() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute(sql, (id_estudiante,))
                eliminadas = cursor.rowcount
            conexion.commit()
        return eliminadas

    def __armar_matricula(self, fila):
        """Convierte una fila del JOIN en un objeto Matricula completo."""
        estudiante = Estudiante(fila[1], fila[2], fila[3], fila[4], fila[5])
        curso = Curso(fila[6], fila[7], fila[8], fila[9])
        matricula = Matricula(estudiante, curso)
        matricula.set_id(fila[0])
        return matricula

    def __cargar_notas(self, matricula, notas):
        """Copia a la matrícula las calificaciones que le pertenecen."""
        for nota in notas:
            if nota[0] == matricula.get_id():
                matricula.agregar_calificacion(nota[1], float(nota[2]))
