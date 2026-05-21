# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class GymSocio(models.Model):
    _name = 'gym.socio'
    _description = 'Socio del Gimnasio'

    name = fields.Char(string='Nombre Completo', required=True)
    dni = fields.Char(string='DNI/NIE', required=True)
    phone = fields.Char(string='Teléfono')
    email = fields.Char(string='Email')
    fecha_alta = fields.Date(string='Fecha de Alta', default=fields.Date.context_today)
    
    tipo_cuota = fields.Selection([
        ('mensual', 'Mensual Estándar (35€)'),
        ('premium', 'Premium Todo Incluido (50€)'),
        ('anual', 'Anual Ahorro (350€)')
    ], string='Tipo de Cuota', default='mensual', required=True)
    
    reserva_ids = fields.One2many('gym.reserva', 'socio_id', string='Reservas del Socio')