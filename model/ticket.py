from odoo import models, fields

class Ticket(models.Model):
    _name = 'event.ticket'
    _description = 'Event Ticket'

    event_id = fields.Many2one('event.ticket.event', required=True)
    customer_name = fields.Char(required=True)
    customer_email = fields.Char()
    quantity = fields.Integer(default=1)
    price = fields.Float()
    status = fields.Selection([
        ('new', 'New'),
        ('paid', 'Paid'),
        ('cancel', 'Cancelled'),
    ], default='new')
