from odoo import fields, models


class Instructor(models.Model):
    _name = 'cursos_online.instructor'
    _description = 'Instructor de cursos online'
    _rec_name = 'nombre'
    _order = 'nombre'

    nombre = fields.Char(string='Nombre', required=True)
    correo_electronico = fields.Char(string='Correo electrónico')
    cursos_ids = fields.One2many(
        'cursos_online.curso',
        'docente_id',
        string='Cursos',
    )
