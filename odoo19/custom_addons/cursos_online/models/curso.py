from odoo import api, fields, models
from odoo.exceptions import ValidationError


class CursoOnline(models.Model):
    _name = 'cursos_online.curso'
    _table = 'cursos_online_curso'
    _description = 'Curso online'
    _order = 'name'

    name = fields.Char(string='Nombre del curso', required=True)
    description = fields.Text(string='Descripción')
    instructor_id = fields.Many2one(
        'cursos_online.instructor',
        string='Instructor',
        required=True,
        ondelete='restrict',
    )
    duration_hours = fields.Float(
        string='Duración (horas)',
        required=True,
        default=1.0,
        digits=(16, 2),
    )
    currency_id = fields.Many2one(
        'res.currency',
        string='Moneda',
        required=True,
        default=lambda self: self.env.company.currency_id,
    )
    price = fields.Monetary(string='Precio', currency_field='currency_id', default=0.0)
    level = fields.Selection(
        [
            ('principiante', 'Principiante'),
            ('intermedio', 'Intermedio'),
            ('avanzado', 'Avanzado'),
        ],
        string='Nivel',
        required=True,
        default='principiante',
    )
    state = fields.Selection(
        [
            ('borrador', 'Borrador'),
            ('disponible', 'Disponible'),
            ('archivado', 'Archivado'),
        ],
        string='Estado',
        required=True,
        default='borrador',
    )
    student_ids = fields.Many2many(
        'cursos_online.estudiante',
        'cursos_online_curso_estudiante_rel',
        'curso_id',
        'estudiante_id',
        string='Estudiantes',
    )

    @api.constrains('duration_hours', 'price')
    def _check_positive_values(self):
        for curso in self:
            if curso.duration_hours <= 0:
                raise ValidationError('La duración debe ser mayor que cero.')
            if curso.price < 0:
                raise ValidationError('El precio no puede ser negativo.')
