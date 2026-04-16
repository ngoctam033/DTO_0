# -*- coding: utf-8 -*-
{
    'name': 'DTP Warehouse Management',
    'version': '1.0',
    'summary': 'Custom warehouse management for goods and stock tracking',
    'category': 'Inventory/Inventory',
    'depends': ['base', 'stock'],
    'data': [
        'security/ir.model.access.csv',
        'views/warehouse_item_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
