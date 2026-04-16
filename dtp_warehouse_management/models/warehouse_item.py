from odoo import api, fields, models


class DtpWarehouseItem(models.Model):
    _name = 'dtp.warehouse.item'
    _description = 'Warehouse Item'
    _order = 'name'

    name = fields.Char(string='Item Name', required=True)
    product_code = fields.Char(string='Item Code', required=True, copy=False)
    product_id = fields.Many2one('product.product', string='Linked Product')
    category = fields.Char(string='Category')
    warehouse_location = fields.Char(string='Location', required=True)
    manager_id = fields.Many2one('res.users', string='Warehouse Manager', default=lambda self: self.env.user)
    available_qty = fields.Float(string='Available Quantity', default=0.0)
    minimum_qty = fields.Float(string='Minimum Quantity', default=0.0)
    stock_status = fields.Selection(
        [
            ('available', 'Available'),
            ('low', 'Low Stock'),
            ('out', 'Out of Stock'),
        ],
        string='Stock Status',
        compute='_compute_stock_status',
        store=True,
    )
    note = fields.Text(string='Notes')
    active = fields.Boolean(default=True)

    _sql_constraints = [
        ('product_code_unique', 'unique(product_code)', 'Item code must be unique.'),
    ]

    @api.depends('available_qty', 'minimum_qty')
    def _compute_stock_status(self):
        for record in self:
            if record.available_qty <= 0:
                record.stock_status = 'out'
            elif record.available_qty <= record.minimum_qty:
                record.stock_status = 'low'
            else:
                record.stock_status = 'available'
