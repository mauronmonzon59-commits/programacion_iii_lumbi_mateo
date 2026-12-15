from odoo import api, fields, models
from odoo.exceptions import ValidationError


class CursoOnline(models.Model):
    _name = 'cursos_online.curso'
    _table = 'cursos_online_curso'
    _description = 'Curso online'
    _rec_name = 'nombre'
    _order = 'nombre'

    nombre = fields.Char(string='Nombre del curso', required=True)
    descripcion = fields.Text(string='Descripción')
    docente_id = fields.Many2one(
        'cursos_online.instructor',
        string='Instructor',
        required=True,
        ondelete='restrict',
    )
    duracion_horas = fields.Float(
        string='Duración (horas)',
        required=True,
        default=1.0,
        digits=(16, 2),
    )
    moneda_id = fields.Many2one(
        'res.currency',
        string='Moneda',
        required=True,
        default=lambda self: self.env.company.currency_id,
    )
    precio = fields.Monetary(string='Precio', currency_field='moneda_id', default=0.0)
    nivel = fields.Selection(
        [
            ('principiante', 'Principiante'),
            ('intermedio', 'Intermedio'),
            ('avanzado', 'Avanzado'),
        ],
        string='Nivel',
        required=True,
        default='principiante',
    )
    estado = fields.Selection(
        [
            ('borrador', 'Borrador'),
            ('disponible', 'Disponible'),
            ('archivado', 'Archivado'),
        ],
        string='Estado',
        required=True,
        default='borrador',
    )
    estudiantes_ids = fields.Many2many(
        'cursos_online.estudiante',
        'cursos_online_curso_estudiante_rel',
        'curso_id',
        'estudiante_id',
        string='Estudiantes',
    )

    @api.constrains('duracion_horas', 'precio')
    def _verificar_valores_positivos(self):
        for curso in self:
            if curso.duracion_horas <= 0:
                raise ValidationError('La duración debe ser mayor que cero.')
            if curso.precio < 0:
                raise ValidationError('El precio no puede ser negativo.')
