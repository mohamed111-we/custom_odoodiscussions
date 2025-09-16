{
    'name': 'Product Sales history',
    'description': """
       ** Button on sale order line to show product sale history.
    """,
    'author': 'Arafa',
    'depends': ['sale_management', 'accountant'],
    'data': [
        'views/sale_order_line_inherit.xml',
        'views/account_move_inherit.xml',
        'reports/report_sale_order_from_sale_custom.xml',
    ],
    'installable': True,
}