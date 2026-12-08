from odoo import fields, models


class Instructor(models.Model):
    _name = 'cursos_online.instructor'
    _description = 'Instructor de cursos online'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    email = fields.Char(string='Correo electrónico')
    course_ids = fields.One2many(
        'cursos_online.curso',
        'instructor_id',
        string='Cursos',
    )
