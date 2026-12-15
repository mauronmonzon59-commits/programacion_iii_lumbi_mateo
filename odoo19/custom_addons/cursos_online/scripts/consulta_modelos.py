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
mostrar("cursos.mapped('nombre')", cursos.mapped('nombre'))
mostrar("cursos.mapped('docente_id.nombre')", cursos.mapped('docente_id.nombre'))
mostrar("cursos.mapped('estudiantes_ids.nombre')", cursos.mapped('estudiantes_ids.nombre'))
mostrar("len(cursos)", len(cursos))

# Filtrar un recordset en memoria
cursos_disponibles = cursos.filtered(lambda curso: curso.estado == 'disponible')
mostrar(
    "cursos.filtered(lambda curso: curso.estado == 'disponible')",
    cursos_disponibles,
)

# Relacion uno a muchos: un instructor puede tener varios cursos
if cursos:
    instructor = cursos[0].docente_id
    mostrar("instructor = cursos[0].docente_id", instructor)
    mostrar("instructor.cursos_ids", instructor.cursos_ids)
    mostrar(
        "Curso.search([('docente_id', '=', instructor.id)])",
        Curso.search([('docente_id', '=', instructor.id)]),
    )

# Relacion muchos a muchos: varios estudiantes pueden estar en varios cursos
if cursos:
    curso = cursos[0]
    mostrar("cursos[0].estudiantes_ids", curso.estudiantes_ids)
    mostrar(
        "Estudiante.search([('cursos_ids', 'in', cursos.ids)])",
        Estudiante.search([('cursos_ids', 'in', cursos.ids)]),
    )

# Recorrer registros y mostrar campos relacionados
print('>>> for curso in cursos: imprimir curso, instructor y estudiantes')
for curso in cursos:
    print('Curso:', curso.nombre)
    print('Instructor:', curso.docente_id.nombre)
    print('Estudiantes:', ', '.join(curso.estudiantes_ids.mapped('nombre')))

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
    "Curso.search([('estado', '=', 'disponible')])",
    Curso.search([('estado', '=', 'disponible')]),
)
mostrar(
    "Curso.search([('estado', '!=', 'archivado')])",
    Curso.search([('estado', '!=', 'archivado')]),
)
mostrar(
    "Curso.search([('estado', '=', 'disponible'), ('nivel', '=', 'principiante')])",
    Curso.search([
        ('estado', '=', 'disponible'),
        ('nivel', '=', 'principiante'),
    ]),
)
if cursos:
    mostrar(
        "Curso.search([('nombre', '=', cursos[0].nombre)])",
        Curso.search([('nombre', '=', cursos[0].nombre)]),
    )

# Orden, limite y desplazamiento
cursos_ordenados = Curso.search([], order='nombre desc', limit=4, offset=0)
mostrar(
    "Curso.search([], order='nombre desc', limit=4, offset=0)",
    cursos_ordenados,
)
mostrar("cursos_ordenados.mapped('nombre')", cursos_ordenados.mapped('nombre'))

print('>>> for curso in cursos_ordenados: imprimir nombre, instructor y precio')
for curso in cursos_ordenados:
    print('Curso:', curso.nombre)
    print('Instructor:', curso.docente_id.nombre)
    print('Precio:', curso.precio, curso.moneda_id.name)

# Contar registros
mostrar("Curso.search_count([])", Curso.search_count([]))
mostrar(
    "Curso.search_count([('estado', '=', 'disponible')])",
    Curso.search_count([('estado', '=', 'disponible')]),
)
mostrar("Instructor.search_count([])", Instructor.search_count([]))
mostrar("Estudiante.search_count([])", Estudiante.search_count([]))

# Dominios de inclusion y exclusion
mostrar(
    "Curso.search([('estado', 'in', ['disponible', 'borrador'])])",
    Curso.search([('estado', 'in', ['disponible', 'borrador'])]),
)
mostrar(
    "Curso.search([('estado', 'not in', ['archivado'])])",
    Curso.search([('estado', 'not in', ['archivado'])]),
)

# Busquedas de texto: like distingue mayusculas; ilike no
for operador, texto in (
    ('like', 'curso'),
    ('like', 'CURSO'),
    ('not like', 'CURSO'),
    ('ilike', 'curso'),
    ('not ilike', 'curso'),
):
    dominio = [('nombre', operador, texto)]
    mostrar(
        f"Curso.search_count([('nombre', '{operador}', '{texto}')])",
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
    ('estado', '=', 'disponible'),
    ('nivel', '=', 'avanzado'),
]
mostrar(
    "Curso.search(['|', ('estado', '=', 'disponible'), ('nivel', '=', 'avanzado')])",
    Curso.search(dominio_or),
)

# OR combinado con AND
dominio_and_or = [
    ('estado', '!=', 'archivado'),
    '|',
    ('estado', '=', 'disponible'),
    ('nivel', '=', 'avanzado'),
]
mostrar(
    "Curso.search([('estado', '!=', 'archivado'), '|', "
    "('estado', '=', 'disponible'), ('nivel', '=', 'avanzado')])",
    Curso.search(dominio_and_or),
)

# Construir dominios dinamicamente y buscar cursos
def dominio_cursos(nivel=None, solo_disponibles=False):
    dominio = []
    if nivel:
        dominio.append(('nivel', '=', nivel))
    if solo_disponibles:
        dominio.append(('estado', '=', 'disponible'))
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
