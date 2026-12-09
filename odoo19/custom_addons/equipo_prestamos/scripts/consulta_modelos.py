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



