-- ============================================================
-- Datos de ejemplo (OPCIONAL)
-- Sirven para tomar las capturas del trabajo escrito y para
-- probar el sistema sin digitar todo a mano.
-- Se pueden borrar después con database/limpiar_datos.sql
-- ============================================================

USE sga_universidad;

-- Docentes (R2 y R3)
INSERT IGNORE INTO docentes (id, nombre, email, especialidad, titulo) VALUES
('DOC001', 'Diana Carolina Romero', 'diana.romero@unilibre.edu.co', 'Programación', 'Magíster'),
('DOC002', 'Carlos Andrés Mejía', 'carlos.mejia@unilibre.edu.co', 'Bases de Datos', 'Especialista');

-- Estudiantes (R1)
INSERT IGNORE INTO estudiantes (id, nombre, email, codigo, programa) VALUES
('EST001', 'Ana María Ruiz', 'ana.ruiz@unilibre.edu.co', 'ING-SIS-2026-01', 'Ingeniería de Sistemas'),
('EST002', 'Samuel Giraldo Calvo', 'samuel.giraldo@unilibre.edu.co', 'ING-SIS-2026-02', 'Ingeniería de Sistemas'),
('EST003', 'Vanessa González', 'vanessa.gonzalez@unilibre.edu.co', 'ING-SIS-2026-03', 'Ingeniería de Sistemas');

-- Cursos (R3: asociación con el docente)
INSERT IGNORE INTO cursos (codigo, nombre, creditos, cupo_maximo, docente_id) VALUES
('IS-101', 'Programación I', 4, 30, 'DOC001'),
('IS-102', 'Bases de Datos', 3, 25, 'DOC002'),
('IS-103', 'Estructuras de Datos', 4, 20, NULL);

-- Matrículas (R4 y R6)
INSERT IGNORE INTO matriculas (estudiante_id, curso_codigo) VALUES
('EST001', 'IS-101'),
('EST002', 'IS-101'),
('EST002', 'IS-102');

-- Calificaciones (R5: composición, cuelgan de la matrícula)
INSERT INTO calificaciones (matricula_id, actividad, nota)
SELECT m.id, 'Parcial 1', 4.5 FROM matriculas m
WHERE m.estudiante_id = 'EST001' AND m.curso_codigo = 'IS-101'
  AND NOT EXISTS (SELECT 1 FROM calificaciones c
                  WHERE c.matricula_id = m.id AND c.actividad = 'Parcial 1');

INSERT INTO calificaciones (matricula_id, actividad, nota)
SELECT m.id, 'Parcial 2', 3.8 FROM matriculas m
WHERE m.estudiante_id = 'EST001' AND m.curso_codigo = 'IS-101'
  AND NOT EXISTS (SELECT 1 FROM calificaciones c
                  WHERE c.matricula_id = m.id AND c.actividad = 'Parcial 2');

INSERT INTO calificaciones (matricula_id, actividad, nota)
SELECT m.id, 'Parcial 1', 5.0 FROM matriculas m
WHERE m.estudiante_id = 'EST002' AND m.curso_codigo = 'IS-101'
  AND NOT EXISTS (SELECT 1 FROM calificaciones c
                  WHERE c.matricula_id = m.id AND c.actividad = 'Parcial 1');
