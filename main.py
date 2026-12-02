# -*- coding: utf-8 -*-
"""
SGA — Sistema de Gestión Académica.

Proyecto Final Integrador — Programación I
Universidad Libre — Seccional Pereira
Integrantes: Samuel Giraldo Calvo, Miguel Ángel Campos,
             Juan Manuel Díaz y Vanessa González.

El programa funciona como menú de consola, guarda todo en MySQL
(base de datos sga_universidad, servida por XAMPP) y usa el patrón
repositorio para que las clases de dominio no conozcan SQL.
"""

from mysql.connector import Error as ErrorBD

from database.conexion import probar_conexion
from modelos.curso import Curso
from modelos.docente import Docente
from modelos.estudiante import Estudiante
from modelos.matricula import Matricula
from servicios.curso_repositorio import CursoRepositorio
from servicios.docente_repositorio import DocenteRepositorio
from servicios.estudiante_repositorio import EstudianteRepositorio
from servicios.gestor_cursos import GestorCursos
from servicios.gestor_estudiantes import GestorEstudiantes
from servicios.matricula_repositorio import MatriculaRepositorio

GESTOR_ESTUDIANTES = GestorEstudiantes()
GESTOR_CURSOS = GestorCursos()
REPO_ESTUDIANTES = EstudianteRepositorio()
REPO_DOCENTES = DocenteRepositorio()
REPO_CURSOS = CursoRepositorio()
REPO_MATRICULAS = MatriculaRepositorio()


# ----------------------------------------------------------------------
# Utilidades de entrada y salida
# ----------------------------------------------------------------------
def mostrar_encabezado(titulo):
    """Imprime un encabezado corto para separar las pantallas."""
    print()
    print("-" * 70)
    print(titulo)
    print("-" * 70)


def leer_texto(mensaje):
    """Pide un texto obligatorio y no deja continuar con la línea vacía."""
    while True:
        valor = input(mensaje).strip()
        if valor != "":
            return valor
        print("  El dato no puede quedar vacío.")


def leer_entero(mensaje):
    """Pide un número entero y repite la pregunta si el usuario se equivoca."""
    while True:
        try:
            return int(input(mensaje).strip())
        except ValueError:
            print("  Debe escribir un número entero.")


def leer_decimal(mensaje):
    """Pide un número decimal; acepta coma o punto como separador."""
    while True:
        try:
            return float(input(mensaje).strip().replace(",", "."))
        except ValueError:
            print("  Debe escribir un número, por ejemplo 4.5")


# ----------------------------------------------------------------------
# Carga inicial desde MySQL
# ----------------------------------------------------------------------
def cargar_catalogo():
    """Trae de MySQL los estudiantes y cursos y los carga en los gestores."""
    for estudiante in REPO_ESTUDIANTES.listar_todos():
        try:
            GESTOR_ESTUDIANTES.registrar(estudiante)
        except ValueError:
            continue
    for curso in REPO_CURSOS.listar_todos():
        try:
            GESTOR_CURSOS.crear_curso(curso)
        except ValueError:
            continue


def cargar_matriculas():
    """Trae de MySQL las matrículas con sus calificaciones (R4, R5 y R6)."""
    for matricula in REPO_MATRICULAS.listar_todos():
        identificacion = matricula.get_estudiante().get_identificacion()
        estudiante = GESTOR_ESTUDIANTES.buscar_por_id(identificacion)
        if estudiante is None:
            continue
        nueva = Matricula(estudiante, matricula.get_curso())
        nueva.set_id(matricula.get_id())
        for calificacion in matricula.get_calificaciones():
            nueva.agregar_calificacion(calificacion.get_actividad(),
                                       calificacion.get_nota())
        GESTOR_CURSOS.registrar_matricula(nueva)


def datos_iniciales():
    """Ejecuta la carga completa y avisa cuántos registros quedaron en memoria."""
    try:
        cargar_catalogo()
        cargar_matriculas()
    except (ConnectionError, ErrorBD) as error:
        print(f"  Aviso: no se pudieron cargar los datos ({error})")
        return
    print(f"  Datos cargados: {len(GESTOR_ESTUDIANTES.listar())} estudiantes, "
          f"{len(GESTOR_CURSOS.listar_cursos())} cursos y "
          f"{len(GESTOR_CURSOS.listar_matriculas())} matrículas.")


# ----------------------------------------------------------------------
# Módulo de estudiantes
# ----------------------------------------------------------------------
def registrar_estudiante():
    """Pide los datos, valida con la clase y guarda en MySQL."""
    mostrar_encabezado("REGISTRAR ESTUDIANTE")
    identificacion = leer_texto("Identificación: ")
    nombre = leer_texto("Nombre completo: ")
    email = leer_texto("Email: ")
    codigo = leer_texto("Código estudiantil: ")
    programa = leer_texto("Programa: ")
    try:
        estudiante = Estudiante(identificacion, nombre, email, codigo, programa)
        REPO_ESTUDIANTES.guardar(estudiante)
    except ValueError as error:
        print(f"  Error de validación: {error}")
        return
    except (ConnectionError, ErrorBD) as error:
        print(f"  Error al guardar en MySQL: {error}")
        return
    GESTOR_ESTUDIANTES.registrar(estudiante)
    print("  Estudiante guardado correctamente.")


def listar_estudiantes():
    """Muestra los estudiantes que están cargados en el gestor (R7)."""
    mostrar_encabezado("LISTADO DE ESTUDIANTES")
    estudiantes = GESTOR_ESTUDIANTES.listar()
    if len(estudiantes) == 0:
        print("  No hay estudiantes registrados.")
        return
    for estudiante in estudiantes:
        print(f"  {estudiante.mostrar_info()}")


def buscar_estudiante():
    """Busca un estudiante por identificación dentro del gestor."""
    mostrar_encabezado("BUSCAR ESTUDIANTE")
    identificacion = leer_texto("Identificación a buscar: ")
    estudiante = GESTOR_ESTUDIANTES.buscar_por_id(identificacion)
    if estudiante is None:
        print("  No se encontró un estudiante con esa identificación.")
        return
    print(f"  {estudiante.mostrar_info()}")


def eliminar_estudiante():
    """Borra primero sus matrículas y después el estudiante."""
    mostrar_encabezado("ELIMINAR ESTUDIANTE")
    identificacion = leer_texto("Identificación a eliminar: ")
    if GESTOR_ESTUDIANTES.buscar_por_id(identificacion) is None:
        print("  No se encontró un estudiante con esa identificación.")
        return
    try:
        REPO_MATRICULAS.eliminar_por_estudiante(identificacion)
        REPO_ESTUDIANTES.eliminar(identificacion)
    except (ConnectionError, ErrorBD) as error:
        print(f"  Error en MySQL: {error}")
        return
    GESTOR_CURSOS.eliminar_matriculas_estudiante(identificacion)
    GESTOR_ESTUDIANTES.eliminar(identificacion)
    print("  Estudiante eliminado.")


def menu_estudiantes():
    """Submenú del módulo de estudiantes."""
    while True:
        mostrar_encabezado("MÓDULO ESTUDIANTES")
        print("1. Registrar estudiante")
        print("2. Listar estudiantes")
        print("3. Buscar estudiante")
        print("4. Eliminar estudiante")
        print("5. Volver al menú principal")
        opcion = leer_entero("Opción: ")
        if opcion == 1:
            registrar_estudiante()
        elif opcion == 2:
            listar_estudiantes()
        elif opcion == 3:
            buscar_estudiante()
        elif opcion == 4:
            eliminar_estudiante()
        elif opcion == 5:
            break
        else:
            print("  Opción no válida.")


# ----------------------------------------------------------------------
# Módulo de cursos (incluye docentes)
# ----------------------------------------------------------------------
def registrar_docente():
    """Registra un docente en MySQL para poder asignarle cursos (R3)."""
    mostrar_encabezado("REGISTRAR DOCENTE")
    identificacion = leer_texto("Identificación: ")
    nombre = leer_texto("Nombre completo: ")
    email = leer_texto("Email: ")
    especialidad = leer_texto("Especialidad: ")
    titulo = leer_texto("Título: ")
    try:
        docente = Docente(identificacion, nombre, email, especialidad, titulo)
        REPO_DOCENTES.guardar(docente)
    except ValueError as error:
        print(f"  Error de validación: {error}")
        return
    except (ConnectionError, ErrorBD) as error:
        print(f"  Error al guardar en MySQL: {error}")
        return
    print("  Docente guardado correctamente.")


def crear_curso():
    """Pide los datos del curso, valida y guarda en MySQL."""
    mostrar_encabezado("CREAR CURSO")
    codigo = leer_texto("Código del curso: ")
    nombre = leer_texto("Nombre del curso: ")
    creditos = leer_entero("Créditos: ")
    cupo = leer_entero("Cupo máximo: ")
    try:
        curso = Curso(codigo, nombre, creditos, cupo)
        REPO_CURSOS.guardar(curso)
    except ValueError as error:
        print(f"  Error de validación: {error}")
        return
    except (ConnectionError, ErrorBD) as error:
        print(f"  Error al guardar en MySQL: {error}")
        return
    GESTOR_CURSOS.crear_curso(curso)
    print("  Curso creado correctamente.")


def asignar_docente():
    """Asigna un docente a un curso ya guardado (asociación R3)."""
    mostrar_encabezado("ASIGNAR DOCENTE A UN CURSO")
    codigo = leer_texto("Código del curso: ")
    curso = GESTOR_CURSOS.buscar_curso(codigo)
    if curso is None:
        print("  No se encontró un curso con ese código.")
        return
    identificacion = leer_texto("Identificación del docente: ")
    try:
        docente = REPO_DOCENTES.buscar_por_id(identificacion)
        if docente is None:
            print("  No se encontró un docente con esa identificación.")
            return
        docente.asignar_curso(curso)
        REPO_CURSOS.actualizar_docente(curso)
    except (ConnectionError, ErrorBD) as error:
        print(f"  Error en MySQL: {error}")
        return
    print(f"  Docente {docente.get_nombre()} asignado al curso {curso.get_codigo()}.")


def listar_cursos():
    """Muestra el catálogo de cursos cargado en el gestor (R9)."""
    mostrar_encabezado("CATÁLOGO DE CURSOS")
    cursos = GESTOR_CURSOS.listar_cursos()
    if len(cursos) == 0:
        print("  No hay cursos registrados.")
        return
    for curso in cursos:
        print(f"  {curso.mostrar_info()}")


def menu_cursos():
    """Submenú del módulo de cursos y docentes."""
    while True:
        mostrar_encabezado("MÓDULO CURSOS")
        print("1. Registrar docente")
        print("2. Crear curso")
        print("3. Asignar docente a un curso")
        print("4. Listar cursos")
        print("5. Volver al menú principal")
        opcion = leer_entero("Opción: ")
        if opcion == 1:
            registrar_docente()
        elif opcion == 2:
            crear_curso()
        elif opcion == 3:
            asignar_docente()
        elif opcion == 4:
            listar_cursos()
        elif opcion == 5:
            break
        else:
            print("  Opción no válida.")


# ----------------------------------------------------------------------
# Módulo de matrículas
# ----------------------------------------------------------------------
def matricular_estudiante():
    """Crea la matrícula en memoria (R4/R6) y la guarda en MySQL."""
    mostrar_encabezado("MATRICULAR ESTUDIANTE")
    identificacion = leer_texto("Identificación del estudiante: ")
    estudiante = GESTOR_ESTUDIANTES.buscar_por_id(identificacion)
    if estudiante is None:
        print("  No se encontró un estudiante con esa identificación.")
        return
    codigo = leer_texto("Código del curso: ")
    curso = GESTOR_CURSOS.buscar_curso(codigo)
    if curso is None:
        print("  No se encontró un curso con ese código.")
        return
    try:
        matricula = GESTOR_CURSOS.matricular(estudiante, curso)
        REPO_MATRICULAS.guardar(matricula)
    except ValueError as error:
        print(f"  No se pudo matricular: {error}")
        return
    except (ConnectionError, ErrorBD) as error:
        print(f"  Error al guardar en MySQL: {error}")
        return
    print(f"  Matrícula #{matricula.get_id()} creada correctamente.")


def agregar_calificacion():
    """Agrega una nota a una matrícula existente (composición R5)."""
    mostrar_encabezado("REGISTRAR CALIFICACIÓN")
    identificacion = leer_texto("Identificación del estudiante: ")
    codigo = leer_texto("Código del curso: ")
    matricula = GESTOR_CURSOS.buscar_matricula(identificacion, codigo)
    if matricula is None:
        print("  No existe una matrícula con esos datos.")
        return
    actividad = leer_texto("Actividad (por ejemplo Parcial): ")
    nota = leer_decimal("Nota entre 0.0 y 5.0: ")
    try:
        calificacion = matricula.agregar_calificacion(actividad, nota)
        REPO_MATRICULAS.guardar_calificacion(matricula, calificacion)
    except ValueError as error:
        print(f"  Error de validación: {error}")
        return
    except (ConnectionError, ErrorBD) as error:
        print(f"  Error al guardar en MySQL: {error}")
        return
    print(f"  Nota guardada. Promedio de la matrícula: {matricula.promedio():.1f}")


def ver_matriculas_estudiante():
    """Muestra las matrículas y notas de un estudiante."""
    mostrar_encabezado("MATRÍCULAS DEL ESTUDIANTE")
    identificacion = leer_texto("Identificación del estudiante: ")
    matriculas = GESTOR_CURSOS.listar_matriculas_estudiante(identificacion)
    if len(matriculas) == 0:
        print("  El estudiante no tiene matrículas.")
        return
    for matricula in matriculas:
        print(f"  {matricula.mostrar_info()}")


def eliminar_matricula():
    """Elimina una matrícula; sus calificaciones se van en cascada (R5)."""
    mostrar_encabezado("ELIMINAR MATRÍCULA")
    identificacion = leer_texto("Identificación del estudiante: ")
    codigo = leer_texto("Código del curso: ")
    matricula = GESTOR_CURSOS.buscar_matricula(identificacion, codigo)
    if matricula is None:
        print("  No existe una matrícula con esos datos.")
        return
    try:
        REPO_MATRICULAS.eliminar(matricula.get_id())
    except (ConnectionError, ErrorBD) as error:
        print(f"  Error en MySQL: {error}")
        return
    GESTOR_CURSOS.eliminar_matricula(identificacion, codigo)
    print("  Matrícula eliminada junto con sus calificaciones.")


def menu_matriculas():
    """Submenú del módulo de matrículas y calificaciones."""
    while True:
        mostrar_encabezado("MÓDULO MATRÍCULAS")
        print("1. Matricular estudiante en un curso")
        print("2. Registrar calificación")
        print("3. Ver matrículas de un estudiante")
        print("4. Eliminar matrícula")
        print("5. Volver al menú principal")
        opcion = leer_entero("Opción: ")
        if opcion == 1:
            matricular_estudiante()
        elif opcion == 2:
            agregar_calificacion()
        elif opcion == 3:
            ver_matriculas_estudiante()
        elif opcion == 4:
            eliminar_matricula()
        elif opcion == 5:
            break
        else:
            print("  Opción no válida.")


# ----------------------------------------------------------------------
# Módulo de reportes
# ----------------------------------------------------------------------
def reporte_promedios():
    """Muestra cada estudiante con su número de matrículas y su promedio."""
    mostrar_encabezado("REPORTE: PROMEDIOS POR ESTUDIANTE")
    estudiantes = GESTOR_ESTUDIANTES.listar()
    if len(estudiantes) == 0:
        print("  No hay estudiantes registrados.")
        return
    for estudiante in estudiantes:
        matriculas = GESTOR_CURSOS.listar_matriculas_estudiante(
            estudiante.get_identificacion())
        promedio = estudiante.calcular_promedio(matriculas)
        print(f"  {estudiante.get_identificacion():<10} {estudiante.get_nombre():<25} "
              f"matrículas: {len(matriculas)}  promedio: {promedio:.1f}")


def reporte_cupos():
    """Muestra los cursos con su ocupación y si todavía tienen cupo."""
    mostrar_encabezado("REPORTE: CUPOS POR CURSO")
    cursos = GESTOR_CURSOS.listar_cursos()
    if len(cursos) == 0:
        print("  No hay cursos registrados.")
        return
    for curso in cursos:
        matriculados = GESTOR_CURSOS.contar_matriculas(curso.get_codigo())
        estado = "con cupo" if curso.hay_cupo(matriculados) else "SIN CUPO"
        print(f"  {curso.get_codigo():<10} {curso.get_nombre():<30} "
              f"{matriculados}/{curso.get_cupo_maximo()}  {estado}")


def reporte_matriculas():
    """Muestra el resumen de todas las matrículas (R8)."""
    mostrar_encabezado("REPORTE: MATRÍCULAS")
    lineas = GESTOR_CURSOS.reporte_matriculas()
    if len(lineas) == 0:
        print("  No hay matrículas registradas.")
        return
    for linea in lineas:
        print(f"  {linea}")


def menu_reportes():
    """Submenú del módulo de reportes."""
    while True:
        mostrar_encabezado("MÓDULO REPORTES")
        print("1. Promedios por estudiante")
        print("2. Cupos por curso")
        print("3. Todas las matrículas")
        print("4. Volver al menú principal")
        opcion = leer_entero("Opción: ")
        if opcion == 1:
            reporte_promedios()
        elif opcion == 2:
            reporte_cupos()
        elif opcion == 3:
            reporte_matriculas()
        elif opcion == 4:
            break
        else:
            print("  Opción no válida.")


# ----------------------------------------------------------------------
# Menú principal
# ----------------------------------------------------------------------
def menu_principal():
    """Bucle principal del sistema con las cinco opciones del enunciado."""
    while True:
        print()
        print("=" * 70)
        print("   SGA - SISTEMA DE GESTIÓN ACADÉMICA")
        print("=" * 70)
        print("1. Estudiantes")
        print("2. Cursos")
        print("3. Matrículas")
        print("4. Reportes")
        print("5. Salir")
        opcion = leer_entero("Opción: ")
        if opcion == 1:
            menu_estudiantes()
        elif opcion == 2:
            menu_cursos()
        elif opcion == 3:
            menu_matriculas()
        elif opcion == 4:
            menu_reportes()
        elif opcion == 5:
            print("  Gracias por usar el SGA.")
            break
        else:
            print("  Opción no válida.")


def main():
    """Verifica la conexión, carga los datos y abre el menú."""
    print("=" * 70)
    print("   SGA - SISTEMA DE GESTIÓN ACADÉMICA")
    print("   Universidad Libre - Programación I")
    print("=" * 70)
    if not probar_conexion():
        print("  No fue posible conectar con MySQL.")
        print("  1. Abra el panel de XAMPP y encienda MySQL y Apache.")
        print("  2. En http://localhost/phpmyadmin ejecute database/sga_universidad.sql")
        return
    datos_iniciales()
    menu_principal()


if __name__ == "__main__":
    main()
