# Instancia de modelo
Etiqueta = env['equipo.prestamos.etiqueta']

# recuperar datos de la base de datos
etiquetas = Etiqueta.search([])

# imprimir ids
etiquetas
etiquetas.ids

# ver lista de un campo específico
etiquetas.mapped('name')

#tamaño de arreglo de modelo 

len ( arreglo)
len (etiquetas)

# filtrar datos de base de datos
equipos.filtered(lambda e: e.estado == 'disponible')

# ordernar por un campo

# borrar caché de shell
env.cr.rollback()
env.invalidate_all()  # luego volver a montar los modelos y consultar en base de datos


#teoria de conjuntos 
a = Equipo.browse([1,2,3])
b = Equipo.browse([2,3,4])
a | b  # unión 
a & b  # intersección
a - b  # diferencia


# recorrer un recordset

for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo' + prestamo.equipo_id.name)

for equipo in equipos:
    print("Nombre del equipo: " + equipo.name)
    if (equipo.marca_id):
        print("marca: " + equipo.marca_id.name) 
        
# recorrer un recordset

for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo'+prestamo.equipo_id.name)

Equipo=env['equipo.prestamos.equipos']
equipos=Equipo.search([])
for equipo in equipos:
    print("Nombre del equipo: "+equipo.name)
    if (equipo.marca_id):
        print("marca: "+equipo.marca_id.name)
   
# contexto de usuario     
env.user.name


# Consulta de grupos de Usuarios
env.ref('base.group_user')


# Consulta de contexto

env.context
{'lang': 'en_US', 'tz': 'Europe/Brussels', 'uid': 1}


# sudo - privilegios elevados

env['equipo.prestamos.prestamo'].sudo().search_count([])


#consultas

Equipo.search([('estado', '=', 'disponible')])
Equipo.search([('estado', '=', 'disponible'), ('name', '=', 'nueva laptop')])

equipos = Equipo.search([], order='name desc', limit=4, offset=0)
equipos.mapped('name')
['SILLA EJECUTIVA', 'NUEVA LAPTOP', 'MONITOR LG 32 PULGADAS', 'MONITOR 24"']

for equipo in equipos:
    print("Equipo nombre", equipo.name)
    print("Equipo codigo", equipo.codigo)

Equipo nombre SILLA EJECUTIVA
Equipo codigo SILLA1
Equipo nombre NUEVA LAPTOP
Equipo codigo abc1
Equipo nombre MONITOR LG 32 PULGADAS
Equipo codigo LG01
Equipo nombre MONITOR 24"
Equipo codigo MON24

for equipo in Equipo.search([], order='name desc', limit=4, offset=0):
    print("nombre equipo :", equipo.name)

nombre equipo : SILLA EJECUTIVA
nombre equipo : NUEVA LAPTOP
nombre equipo : MONITOR LG 32 PULGADAS
nombre equipo : MONITOR 24"

Equipo.search_count([])
Equipo.search_count([('estado', '=', 'disponible')])

# Dominios del rango
Equipo.search([('estado', '=', 'disponible')])
Equipo.search([('estado', '!=', 'disponible')])
Equipo.search([('estado', 'in' ['disponible','mantenimiento'])])

equipos = Equipo.search([('estado', '!=', 'disponible')])
equipos
equipo.prestamos.equipo(1,)

Equipo.search([('estado', 'in', ['disponible', 'mantenimiento'])])
equipo.prestamos.equipo(1, 2, 3, 4, 5, 6, 7)

equipos = Equipo.search([('estado', 'in', ['disponible', 'mantenimiento'])])
equipos
equipo.prestamos.equipo(1, 2, 3, 4, 5, 6, 7)

equipos = Equipo.search_count([('estado', 'in', ['disponible', 'mantenimiento'])])
equipos
7

equipos = Equipo.search_count([('estado', 'not in', ['disponible', 'mantenimiento'])])
equipos
7

equipos = Equipo.search_count([('name', 'like', 'moni')])
equipos
0

equipos = Equipo.search_count([('name', 'like', 'MONI')])
equipos
2

equipos = Equipo.search_count([('name', 'not like', 'MONI')])
equipos
2

equipos = Equipo.search_count([('name', 'ilike', 'moni')])
equipos
2

equipos = Equipo.search_count([('name', 'not ilike', 'moni')])
equipos
2

equipos = Equipo.search_count([('id', '>=', 3)])
equipos = Equipo.search_count([('id', '>', 3)])
equipos = Equipo.search_count([('id', '<=', 3)])
equipos = Equipo.search_count([('id', '<', 3)])
equipos = Equipo.search_count(['|', ('id', '<', 3)])

Equipo.search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'proyector')])
equipos = Equipo.search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'proyector')])
equipos
equipo.prestamos.equipo(1, 2, 3, 4, 5, 6, 7)

equipos = Equipo.search([('estado', '=', 'disponible'), '|', ('estado', '=', 'disponible'), ('categoria', '=', 'proyector')])

Equipo.search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'impresora')])
Equipo.search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'nueva laptop')])


def dominio_equipos(self, categoria=None, solo_disponibles=False):
    filtro = ()
    if categoria:
        filtro.append(('categoria', '=', categoria))
    if solo_disponibles:
        filtro.append(('estado', '=', 'disponible'))
    return self.env['equipo.prestamos.equipo'].search[filtro]

# Agrupar préstamos activos por persona que recibe y mes del préstamo
contador = env['equipo.prestamos.prestamo']._read_group(
    domain=[('estado', '!=', 'devuelto')],
    groupby=['persona_recibe', 'fecha_prestamo:month'],
    aggregates=['id:count'],
)
contador




Prestamo._read_group(domain=[], groupby=[], aggregates=['dias_atraso:sum'])
Prestamo._read_group(domain=[], groupby=[], aggregates=['dias_atraso:avg'])
Prestamo._read_group(domain=[], groupby=[], aggregates=['dias_atraso:main','dias_atraso:max',])
