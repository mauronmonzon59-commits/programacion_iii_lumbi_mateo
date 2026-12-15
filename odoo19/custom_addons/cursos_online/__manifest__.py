{
    'name': 'Cursos Online',
    'version': '19.0.2.0.2',
    'category': 'Servicios',
    'summary': 'Modelos para gestionar cursos online',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/curso_views.xml',
        'views/relaciones_views.xml',
    ],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
