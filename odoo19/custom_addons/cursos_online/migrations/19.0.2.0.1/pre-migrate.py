def migrate(cr, version):
    cr.execute("""
        UPDATE cursos_online_curso
           SET level = CASE level
               WHEN 'beginner' THEN 'principiante'
               WHEN 'intermediate' THEN 'intermedio'
               WHEN 'advanced' THEN 'avanzado'
               ELSE level
           END,
               state = CASE state
               WHEN 'draft' THEN 'borrador'
               WHEN 'available' THEN 'disponible'
               WHEN 'archived' THEN 'archivado'
               ELSE state
           END
         WHERE level IN ('beginner', 'intermediate', 'advanced')
            OR state IN ('draft', 'available', 'archived')
    """)