# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class GymReserva(models.Model):
    _name = 'gym.reserva'
    _description = 'Reserva de Clase'

    name = fields.Char(string='Código de Reserva', required=True, copy=False, default='Nueva Reserva')
    socio_id = fields.Many2one('gym.socio', string='Socio', required=True, ondelete='cascade')
    clase_id = fields.Many2one('gym.clase', string='Clase Dirigida', required=True, ondelete='cascade')
    
    # Campos relacionados automáticos
    entrenador_id = fields.Many2one(related='clase_id.entrenador_id', string='Monitor', store=True, readonly=True)
    fecha_clase = fields.Datetime(related='clase_id.fecha_hora', string='Fecha de la Clase', store=True, readonly=True)
    
    state = fields.Selection([
        ('borrador', 'Borrador'),
        ('confirmada', 'Confirmada'),
        ('asistida', 'Asistido'),
        ('cancelada', 'Cancelada')
    ], string='Estado', default='borrador', required=True)

    # Lógica de los botones para cambiar de estado
    def action_confirmar(self):
        for record in self:
            if record.clase_id.plazas_libres <= 0:
                raise ValidationError('¡No se puede confirmar! No quedan plazas libres en esta clase.')
            record.state = 'confirmada'

    def action_asistir(self):
        for record in self:
            record.state = 'asistida'

    def action_cancelar(self):
        for record in self:
            record.state = 'cancelada'

    # Secuencias automáticas simples para el nombre
    @api.model
    def create(self, vals):
        if vals.get('name', 'Nueva Reserva') == 'Nueva Reserva':
            vals['name'] = self.env['ir.sequence'].next_by_code('gym.reserva') or 'RES-0000'
        return super(GymReserva, self).create(vals)