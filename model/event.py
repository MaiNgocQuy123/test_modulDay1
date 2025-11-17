from odoo import models, fields

class Event(models.Model):
    _name = 'event.ticket.event'
    _description = 'Event for selling tickets'

    name = fields.Char(required=True)
    description = fields.Text()
    date = fields.Datetime(string="Event Date")
    location = fields.Char()

    ticket_ids = fields.One2many('event.ticket', 'event_id', string="Tickets")
