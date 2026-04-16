# -*- coding: utf-8 -*-
{
    'name': 'DTP School Management',
    'version': '1.0',
    'summary': 'School subjects and study supplies management',
    'category': 'Education',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/school_subject_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
