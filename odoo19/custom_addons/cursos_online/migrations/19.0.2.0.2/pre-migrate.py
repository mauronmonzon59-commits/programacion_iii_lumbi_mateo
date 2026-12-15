def migrate(cr, version):
    renombres = {
        'cursos_online_curso': {
            'name': 'nombre',
            'description': 'descripcion',
            'instructor_id': 'docente_id',
            'duration_hours': 'duracion_horas',
            'currency_id': 'moneda_id',
            'price': 'precio',
            'level': 'nivel',
            'state': 'estado',
        },
        'cursos_online_instructor': {
            'name': 'nombre',
            'email': 'correo_electronico',
        },
        'cursos_online_estudiante': {
            'name': 'nombre',
            'email': 'correo_electronico',
        },
    }

    for tabla, columnas in renombres.items():
        for anterior, nuevo in columnas.items():
            cr.execute(
                f'ALTER TABLE "{tabla}" RENAME COLUMN "{anterior}" TO "{nuevo}"'
            )
