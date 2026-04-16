from odoo import api, fields, models


class DtpDeliveryOrder(models.Model):
    _name = 'dtp.delivery.order'
    _description = 'Delivery Order'
    _order = 'scheduled_date desc, id desc'

    name = fields.Char(string='Delivery Reference', required=True, copy=False, default='New')
    partner_id = fields.Many2one('res.partner', string='Customer', required=True)
    phone = fields.Char(string='Phone')
    delivery_address = fields.Char(string='Delivery Address', required=True)
    scheduled_date = fields.Datetime(string='Scheduled Date', default=fields.Datetime.now, required=True)
    carrier_name = fields.Char(string='Carrier')
    delivery_person = fields.Char(string='Delivery Person')
    fee = fields.Float(string='Delivery Fee', default=0.0)
    line_ids = fields.One2many('dtp.delivery.order.line', 'order_id', string='Delivery Lines')
    amount_total = fields.Float(string='Total Amount', compute='_compute_amount_total', store=True)
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed'),
            ('in_transit', 'In Transit'),
            ('delivered', 'Delivered'),
            ('cancelled', 'Cancelled'),
        ],
        string='Status',
        default='draft',
        required=True,
    )
    note = fields.Text(string='Notes')

    @api.depends('line_ids.subtotal', 'fee')
    def _compute_amount_total(self):
        for record in self:
            record.amount_total = sum(record.line_ids.mapped('subtotal')) + record.fee

    def action_confirm(self):
        self.write({'state': 'confirmed'})

    def action_in_transit(self):
        self.write({'state': 'in_transit'})

    def action_delivered(self):
        self.write({'state': 'delivered'})

    def action_cancel(self):
        self.write({'state': 'cancelled'})

    def action_reset_draft(self):
        self.write({'state': 'draft'})


class DtpDeliveryOrderLine(models.Model):
    _name = 'dtp.delivery.order.line'
    _description = 'Delivery Order Line'

    order_id = fields.Many2one('dtp.delivery.order', string='Order', required=True, ondelete='cascade')
    product_id = fields.Many2one('product.product', string='Product', required=True)
    quantity = fields.Float(string='Quantity', default=1.0, required=True)
    unit_price = fields.Float(string='Unit Price', default=0.0)
    subtotal = fields.Float(string='Subtotal', compute='_compute_subtotal', store=True)

    @api.depends('quantity', 'unit_price')
    def _compute_subtotal(self):
        for line in self:
            line.subtotal = line.quantity * line.unit_price
