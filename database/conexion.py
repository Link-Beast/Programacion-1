# -*- coding: utf-8 -*-
"""
Conexión centralizada a MySQL (XAMPP).

Todas las clases repositorio llaman a obtener_conexion() y así la
configuración queda en un solo lugar.

XAMPP: el usuario es root y la contraseña viene vacía por defecto.
Si en tu equipo MySQL tiene contraseña, cámbiala en CONFIG_BD.

Antes de ejecutar main.py:
1. Abrir el panel de XAMPP y encender MySQL (y Apache para phpMyAdmin).
2. Entrar a http://localhost/phpmyadmin y ejecutar database/sga_universidad.sql.
"""

import mysql.connector
from mysql.connector import Error

CONFIG_BD = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "sga_universidad",
    "charset": "utf8mb4",
}


def obtener_conexion():
    """Abre una conexión nueva a la base de datos sga_universidad."""
    try:
        return mysql.connector.connect(**CONFIG_BD)
    except Error as error:
        raise ConnectionError(f"No se pudo conectar a MySQL: {error}") from error


def probar_conexion():
    """Devuelve True si la base de datos responde, False si no."""
    try:
        conexion = obtener_conexion()
    except ConnectionError:
        return False
    conexion.close()
    return True
