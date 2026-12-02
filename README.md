# SGA — Sistema de Gestión Académica

Proyecto Final Integrador de **Programación I** — Universidad Libre, Seccional Pereira.

Sistema de consola en Python 3 que registra **estudiantes, docentes, cursos, matrículas y
calificaciones**, con persistencia real en **MySQL** (XAMPP, base de datos `sga_universidad`)
y aplicando los cuatro pilares de la POO y las tres relaciones entre clases.

| Integrantes | Docente |
|---|---|
| Samuel Giraldo Calvo · Miguel Ángel Campos · Juan Manuel Díaz · Vanessa González | Diana Carolina Romero Cárdenas |

---

## 1. Estructura del repositorio

```
Proyecto final/
├── modelos/                 Modelo de dominio (no conoce SQL)
│   ├── persona.py           Clase abstracta (ABC)
│   ├── estudiante.py        Hereda de Persona (R1)
│   ├── docente.py           Hereda de Persona (R2)
│   ├── curso.py             Asociación con Docente (R3)
│   ├── matricula.py         Clase asociativa + composición (R4, R5, R6)
│   └── calificacion.py      Valida la nota entre 0.0 y 5.0
├── servicios/
│   ├── gestor_estudiantes.py    Agregación de estudiantes (R7)
│   ├── gestor_cursos.py         Administra cursos y matrículas (R8, R9)
│   ├── estudiante_repositorio.py
│   ├── docente_repositorio.py
│   ├── curso_repositorio.py
│   └── matricula_repositorio.py
├── database/
│   ├── conexion.py          obtener_conexion() centralizada
│   ├── sga_universidad.sql  Script de creación de la base de datos
│   ├── datos_ejemplo.sql    Datos opcionales para las capturas
│   └── limpiar_datos.sql    Deja las tablas vacías
├── pruebas/
│   └── test_sistema.py      14 pruebas con pytest
├── diagramas/
│   ├── diagrama_clases.png
│   └── SGA_Diagrama_UML_Cardinalidades.pdf
├── conftest.py              Deja importable el proyecto en pytest
├── main.py                  Menú de consola
└── README.md
```

## 2. Requisitos

- Python 3.10 o superior.
- XAMPP con **MySQL** encendido (y Apache, para entrar a phpMyAdmin).
- Paquetes de Python:

```bash
pip install mysql-connector-python pytest pylint
```

## 3. Puesta en marcha

1. Abrir el panel de control de **XAMPP** y encender **MySQL** y **Apache**.
2. Ir a <http://localhost/phpmyadmin> y ejecutar `database/sga_universidad.sql`
   (pestaña *Importar* → elegir el archivo → *Continuar*).
3. Opcional: ejecutar `database/datos_ejemplo.sql` para tener datos con los que probar
   y tomar las capturas del trabajo escrito.
4. Ejecutar el sistema:

```bash
python main.py
```

Si la conexión falla, el programa no se cae: muestra el aviso y recuerda revisar XAMPP.
La contraseña de MySQL se configura en `database/conexion.py` (`CONFIG_BD`); en XAMPP
el usuario es `root` y la contraseña viene vacía.

## 4. Menú del sistema

```
1. Estudiantes   → registrar, listar, buscar, eliminar
2. Cursos        → registrar docente, crear curso, asignar docente, listar
3. Matrículas    → matricular, registrar calificación, ver, eliminar
4. Reportes      → promedios por estudiante, cupos por curso, todas las matrículas
5. Salir
```

Todas las entradas se leen con `try/except`: escribir texto donde va un número no rompe el
programa, solo repite la pregunta.

## 5. Relaciones y cardinalidades implementadas

| ID | Relación | Tipo UML | Cardinalidad | Dónde está en el código |
|---|---|---|---|---|
| R1 | Estudiante → Persona | herencia | — | `class Estudiante(Persona)` + `super().__init__()` |
| R2 | Docente → Persona | herencia | — | `class Docente(Persona)` + `super().__init__()` |
| R3 | Docente — Curso | asociación | 0..1 ↔ 0..* | `Curso.__docente`, `Docente.__cursos`, `asignar_curso()` |
| R4 | Curso — Matricula | asociación | 1 ↔ 0..* | `Matricula.__curso` y la FK `curso_codigo` |
| R5 | Matricula — Calificacion | composición | 1 ↔ 1..* | `agregar_calificacion()` + `ON DELETE CASCADE` |
| R6 | Estudiante — Matricula | asociación | 1 ↔ 0..* | `Matricula.__estudiante` y la FK `estudiante_id` |
| R7 | GestorEstudiantes — Estudiante | agregación | 1 ↔ 0..* | `GestorEstudiantes.__estudiantes` |
| R8 | GestorCursos — Matricula | asociación | 1 ↔ 0..* | `GestorCursos.__matriculas` |
| R9 | GestorCursos — Curso | asociación | 1 ↔ 0..* | `GestorCursos.__cursos` |

## 6. Los cuatro pilares de la POO

- **Abstracción:** `Persona` es una clase abstracta (`ABC` + `@abstractmethod`), no se instancia.
- **Encapsulamiento:** todos los atributos son privados (`self.__nombre`) y solo se tocan con
  getters y setters que validan y lanzan `ValueError`.
- **Herencia:** `Estudiante` y `Docente` heredan de `Persona` y llaman a `super().__init__()`.
- **Polimorfismo:** `mostrar_info()` responde distinto en `Persona`, `Estudiante` y `Docente`.

## 7. Conexión entre código y UML

La clase `Persona` recibe `(identificacion, nombre, email)`, en el mismo orden que usan el
fragmento de código y el archivo de pruebas del enunciado; el resto de las clases sigue los
atributos, métodos y multiplicidades del diagrama de clases (`diagramas/`).

## 8. Pruebas y calidad

```bash
pytest pruebas/ -v      # 14 pruebas, todas deben pasar
pylint modelos/         # puntuación 10.00/10
```

Las pruebas cubren encapsulamiento (getters y `ValueError`), clase abstracta, validación de
notas, promedio de la matrícula, polimorfismo, herencia, asociación, agregación y matrícula
con cupo lleno. **No necesitan MySQL**: prueban el dominio puro.

## 9. Equivalencia con MySQL

| Clase | Tabla | Llave primaria | Llaves foráneas / restricciones |
|---|---|---|---|
| Estudiante | `estudiantes` | `id` VARCHAR(20) | — |
| Docente | `docentes` | `id` VARCHAR(20) | — |
| Curso | `cursos` | `codigo` VARCHAR(20) | `docente_id` → `docentes(id)` |
| Matricula | `matriculas` | `id` AUTO_INCREMENT | `estudiante_id` → `estudiantes(id)`, `curso_codigo` → `cursos(codigo)`, `UNIQUE uq_mat` |
| Calificacion | `calificaciones` | `id` AUTO_INCREMENT | `matricula_id` → `matriculas(id) ON DELETE CASCADE`, `CHECK (nota BETWEEN 0.0 AND 5.0)` |

## 10. Flujo diario de trabajo (Git)

```bash
git pull origin main
git add .
git commit -m "Descripción clara del cambio"
git push origin main
```
