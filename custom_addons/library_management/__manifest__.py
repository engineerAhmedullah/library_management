{
    'name': 'Library Management',
    'version': '19.0.1.0.0',
    'category': 'Education',
    'summary': 'Complete library management system with advanced ORM features',
    'description': """
        Library Management module demonstrating all Odoo ORM concepts:
        - Three model types: Model, TransientModel, AbstractModel
        - All field types with attributes
        - Computed and related fields
        - Full recordset API
        - ORM decorators: depends, constrains, onchange, model, model_create_multi, depends_context
        - SQL and Python constraints
        - Wizards and mixins
        - Full CRUD operations
    """,
    'author': 'Ahmedullah Maseed',
    'website': 'https://www.odoo.com',
    'depends': ['base', 'mail'],  # mail for optional tracking
    'data': [
        'security/ir.model.access.csv',
        'data/demo_data.xml',
        'views/library_book_views.xml',
        'views/library_category_views.xml',
        'views/library_tag_views.xml',
        'views/library_borrow_views.xml',
        'views/library_borrow_wizard_views.xml',

        'views/library_book_kanban_views.xml',
        'views/library_borrow_calendar_views.xml',
        'views/library_borrow_graph_views.xml',
        'views/library_borrow_pivot_views.xml',
        'views/library_book_inherit_views.xml',
        'views/library_dashboard_views.xml',  # optional
        'views/menu_views.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}