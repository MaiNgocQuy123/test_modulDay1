from odoo import http
from odoo.http import request
import json

class EventAPI(http.Controller):

    # Lấy danh sách sự kiện
    @http.route('/api/events', type='json', auth='public', methods=['GET'], csrf=False)
    def get_events(self):
        events = request.env['event.ticket.event'].sudo().search([])
        return [
            {
                'id': e.id,
                'name': e.name,
                'description': e.description,
                'date': e.date,
                'location': e.location
            }
            for e in events
        ]

    # Lấy danh sách ticket theo sự kiện
    @http.route('/api/tickets/<int:event_id>', type='json', auth='public', methods=['GET'], csrf=False)
    def get_tickets(self, event_id):
        tickets = request.env['event.ticket'].sudo().search([('event_id', '=', event_id)])
        return [
            {
                'id': t.id,
                'customer_name': t.customer_name,
                'email': t.customer_email,
                'quantity': t.quantity,
                'price': t.price,
                'status': t.status,
            }
            for t in tickets
        ]

    # Tạo ticket
    @http.route('/api/tickets/create', type='json', auth='public', methods=['POST'], csrf=False)
    def create_ticket(self, **kwargs):
        required = ['event_id', 'customer_name']
        for field in required:
            if field not in kwargs:
                return {'error': f'Missing required field: {field}'}

        ticket = request.env['event.ticket'].sudo().create(kwargs)
        return {'success': True, 'ticket_id': ticket.id}

    # Cập nhật ticket
    @http.route('/api/tickets/update/<int:ticket_id>', type='json', auth='public', methods=['POST'], csrf=False)
    def update_ticket(self, ticket_id, **kwargs):
        ticket = request.env['event.ticket'].sudo().browse(ticket_id)
        if not ticket.exists():
            return {'error': 'Ticket not found'}

        ticket.write(kwargs)
        return {'success': True}

    # Xóa ticket
    @http.route('/api/tickets/delete/<int:ticket_id>', type='json', auth='public', methods=['DELETE'], csrf=False)
    def delete_ticket(self, ticket_id):
        ticket = request.env['event.ticket'].sudo().browse(ticket_id)
        if not ticket.exists():
            return {'error': 'Ticket not found'}

        ticket.unlink()
        return {'success': True}
