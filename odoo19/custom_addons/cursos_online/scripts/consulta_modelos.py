# Ejecutar desde la raiz odoo19-dev con el comando incluido en el PDF.
# El script muestra cada consulta y su resultado como una sesion de terminal.

def mostrar(comando, resultado):
    print(f'>>> {comando}')
    print(repr(resultado))


# Instancias de modelos y consultas iniciales
mostrar("Curso = env['cursos_online.curso']", env['cursos_online.curso'])
mostrar("Instructor = env['cursos_online.instructor']", env['cursos_online.instructor'])
mostrar("Estudiante = env['cursos_online.estudiante']", env['cursos_online.estudiante'])

Curso = env['cursos_online.curso']
Instructor = env['cursos_online.instructor']
Estudiante = env['cursos_online.estudiante']

cursos = Curso.search([])
instructores = Instructor.search([])
estudiantes = Estudiante.search([])

mostrar("cursos = Curso.search([])", cursos)
mostrar("cursos.ids", cursos.ids)
mostrar("cursos.mapped('name')", cursos.mapped('name'))
mostrar("cursos.mapped('instructor_id.name')", cursos.mapped('instructor_id.name'))
mostrar("cursos.mapped('student_ids.name')", cursos.mapped('student_ids.name'))
mostrar("len(cursos)", len(cursos))

# Filtrar un recordset en memoria
cursos_disponibles = cursos.filtered(lambda curso: curso.state == 'disponible')
mostrar(
    "cursos.filtered(lambda curso: curso.state == 'disponible')",
    cursos_disponibles,
)

# Relacion uno a muchos: un instructor puede tener varios cursos
if cursos:
    instructor = cursos[0].instructor_id
    mostrar("instructor = cursos[0].instructor_id", instructor)
    mostrar("instructor.course_ids", instructor.course_ids)
    mostrar(
        "Curso.search([('instructor_id', '=', instructor.id)])",
        Curso.search([('instructor_id', '=', instructor.id)]),
    )

# Relacion muchos a muchos: varios estudiantes pueden estar en varios cursos
if cursos:
    curso = cursos[0]
    mostrar("cursos[0].student_ids", curso.student_ids)
    mostrar(
        "Estudiante.search([('course_ids', 'in', cursos.ids)])",
        Estudiante.search([('course_ids', 'in', cursos.ids)]),
    )

# Recorrer registros y mostrar campos relacionados
print('>>> for curso in cursos: imprimir curso, instructor y estudiantes')
for curso in cursos:
    print('Curso:', curso.name)
    print('Instructor:', curso.instructor_id.name)
    print('Estudiantes:', ', '.join(curso.student_ids.mapped('name')))

# Operaciones de conjuntos entre recordsets
a = Curso.search([], limit=3)
b = Curso.search([], offset=1, limit=3)
mostrar("a = Curso.search([], limit=3)", a)
mostrar("b = Curso.search([], offset=1, limit=3)", b)
mostrar("a | b  # union", a | b)
mostrar("a & b  # interseccion", a & b)
mostrar("a - b  # diferencia", a - b)

# Usuario, grupo y contexto
mostrar("env.user.name", env.user.name)
mostrar("env.ref('base.group_user')", env.ref('base.group_user'))
mostrar("env.context", env.context)
mostrar("Curso.sudo().search_count([])", Curso.sudo().search_count([]))

# Dominios: igualdad, desigualdad y varias condiciones AND
mostrar(
    "Curso.search([('state', '=', 'disponible')])",
    Curso.search([('state', '=', 'disponible')]),
)
mostrar(
    "Curso.search([('state', '!=', 'archivado')])",
    Curso.search([('state', '!=', 'archivado')]),
)
mostrar(
    "Curso.search([('state', '=', 'disponible'), ('level', '=', 'principiante')])",
    Curso.search([
        ('state', '=', 'disponible'),
        ('level', '=', 'principiante'),
    ]),
)
if cursos:
    mostrar(
        "Curso.search([('name', '=', cursos[0].name)])",
        Curso.search([('name', '=', cursos[0].name)]),
    )

# Orden, limite y desplazamiento
cursos_ordenados = Curso.search([], order='name desc', limit=4, offset=0)
mostrar(
    "Curso.search([], order='name desc', limit=4, offset=0)",
    cursos_ordenados,
)
mostrar("cursos_ordenados.mapped('name')", cursos_ordenados.mapped('name'))

print('>>> for curso in cursos_ordenados: imprimir nombre, instructor y precio')
for curso in cursos_ordenados:
    print('Curso:', curso.name)
    print('Instructor:', curso.instructor_id.name)
    print('Precio:', curso.price, curso.currency_id.name)

# Contar registros
mostrar("Curso.search_count([])", Curso.search_count([]))
mostrar(
    "Curso.search_count([('state', '=', 'disponible')])",
    Curso.search_count([('state', '=', 'disponible')]),
)
mostrar("Instructor.search_count([])", Instructor.search_count([]))
mostrar("Estudiante.search_count([])", Estudiante.search_count([]))

# Dominios de inclusion y exclusion
mostrar(
    "Curso.search([('state', 'in', ['disponible', 'borrador'])])",
    Curso.search([('state', 'in', ['disponible', 'borrador'])]),
)
mostrar(
    "Curso.search([('state', 'not in', ['archivado'])])",
    Curso.search([('state', 'not in', ['archivado'])]),
)

# Busquedas de texto: like distingue mayusculas; ilike no
for operador, texto in (
    ('like', 'curso'),
    ('like', 'CURSO'),
    ('not like', 'CURSO'),
    ('ilike', 'curso'),
    ('not ilike', 'curso'),
):
    dominio = [('name', operador, texto)]
    mostrar(
        f"Curso.search_count([('name', '{operador}', '{texto}')])",
        Curso.search_count(dominio),
    )

# Comparaciones numericas
for operador, valor in (('>=', 1), ('>', 0), ('<=', 10), ('<', 1000000)):
    dominio = [('id', operador, valor)]
    mostrar(
        f"Curso.search_count([('id', '{operador}', {valor})])",
        Curso.search_count(dominio),
    )

# Operador OR: cursos disponibles o de nivel avanzado
dominio_or = [
    '|',
    ('state', '=', 'disponible'),
    ('level', '=', 'avanzado'),
]
mostrar(
    "Curso.search(['|', ('state', '=', 'disponible'), ('level', '=', 'avanzado')])",
    Curso.search(dominio_or),
)

# OR combinado con AND
dominio_and_or = [
    ('state', '!=', 'archivado'),
    '|',
    ('state', '=', 'disponible'),
    ('level', '=', 'avanzado'),
]
mostrar(
    "Curso.search([('state', '!=', 'archivado'), '|', "
    "('state', '=', 'disponible'), ('level', '=', 'avanzado')])",
    Curso.search(dominio_and_or),
)

# Construir dominios dinamicamente y buscar cursos
def dominio_cursos(nivel=None, solo_disponibles=False):
    dominio = []
    if nivel:
        dominio.append(('level', '=', nivel))
    if solo_disponibles:
        dominio.append(('state', '=', 'disponible'))
    return dominio


dominio = dominio_cursos(nivel='principiante', solo_disponibles=True)
mostrar(
    "dominio_cursos(nivel='principiante', solo_disponibles=True)",
    dominio,
)
mostrar(
    "Curso.search(dominio)",
    Curso.search(dominio),
)

# Este script solo lee datos, por lo que no tiene escrituras pendientes.
# En otros ejercicios, rollback descarta cualquier escritura no confirmada.
mostrar("env.cr.rollback()", env.cr.rollback())
mostrar("env.invalidate_all()", env.invalidate_all())
