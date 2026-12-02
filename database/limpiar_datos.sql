-- ============================================================
-- Limpieza de datos (OPCIONAL)
-- Borra el contenido de las tablas respetando el orden de las
-- llaves foráneas. La estructura (tablas) se conserva.
-- Ejecutar en phpMyAdmin solo si se quiere dejar la base vacía.
-- ============================================================

USE sga_universidad;

DELETE FROM calificaciones;
DELETE FROM matriculas;
DELETE FROM cursos;
DELETE FROM estudiantes;
DELETE FROM docentes;
