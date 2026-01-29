{
    'name': 'IP Visitor Tracking',
    'version': '1.0',
    'summary': 'Integración con la API de ipgeolocation.io',
    'description': 'Obtención de información de geolocalización de visitantes del sitio web en tiempo real.',
    'author': 'José David',
    'category': 'Website',
    'depends': ['base', 'website'],
    'data': [
        'security/ir.model.access.csv',
        'views/visitor_menu.xml',
        'views/visitor_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
    'icon': ['/ip_visitor_tracking/static/description/icon.png'],
}