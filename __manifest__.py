{
    'name': 'Event Ticket System',
    'version': '1.0',
    'summary': 'Module bán vé sự kiện + API REST + CRUD',
    'author': 'linh',
    'category': 'Sales',
    'depends': ['base', 'web'],
    'data': [
        'views/event_views.xml',
        'views/ticket_views.xml',
    ],
    'installable': True,
    'application': True,
}
