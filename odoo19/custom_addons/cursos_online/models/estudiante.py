from odoo import fields, models


class Estudiante(models.Model):
    _name = 'cursos_online.estudiante'
    _description = 'Estudiante de cursos online'
    _rec_name = 'nombre'
    _order = 'nombre'

    nombre = fields.Char(string='Nombre', required=True)
    correo_electronico = fields.Char(string='Correo electrónico')
    cursos_ids = fields.Many2many(
        'cursos_online.curso',
        'cursos_online_curso_estudiante_rel',
        'estudiante_id',
        'curso_id',
        string='Cursos',
    )
