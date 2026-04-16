from odoo import fields, models


class SchoolSubject(models.Model):
    _name = 'school.subject'
    _description = 'School Subject'
    _order = 'name'

    name = fields.Char(string='Subject Name', required=True)
    code = fields.Char(string='Subject Code', required=True)
    teacher_name = fields.Char(string='Teacher')
    credit_hours = fields.Integer(string='Credit Hours', default=1)
    room = fields.Char(string='Classroom')
    description = fields.Text(string='Description')
    supply_ids = fields.One2many('school.subject.supply', 'subject_id', string='Supplies')

    _sql_constraints = [
        ('subject_code_unique', 'unique(code)', 'Subject code must be unique.'),
    ]


class SchoolSubjectSupply(models.Model):
    _name = 'school.subject.supply'
    _description = 'Subject Supply'
    _order = 'subject_id, name'

    name = fields.Char(string='Supply Name', required=True)
    subject_id = fields.Many2one('school.subject', string='Subject', required=True, ondelete='cascade')
    quantity = fields.Float(string='Quantity', default=1.0)
    unit = fields.Char(string='Unit', default='pcs')
    mandatory = fields.Boolean(string='Mandatory', default=True)
    note = fields.Text(string='Notes')
