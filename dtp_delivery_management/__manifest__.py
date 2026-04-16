# -*- coding: utf-8 -*-
{
    'name': 'DTP Delivery Management',
    'version': '1.0',
    'summary': 'Custom delivery order and shipment tracking',
    'category': 'Inventory/Delivery',
    'depends': ['base', 'product'],
    'data': [
        'security/ir.model.access.csv',
        'views/delivery_order_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
