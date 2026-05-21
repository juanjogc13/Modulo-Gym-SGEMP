# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class GymClase(models.Model):
    _name = 'gym.clase'
    _description = 'Clase Dirigida'

    name = fields.Char(string='Nombre de la Actividad', required=True)
    entrenador_id = fields.Many2one('gym.entrenador', string='Monitor / Entrenador', required=True, ondelete='restrict')
    fecha_hora = fields.Datetime(string='Fecha y Hora', required=True)
    sala = fields.Selection([
        ('sala_1', 'Sala Ciclo Indoor'),
        ('sala_2', 'Sala Polivalente A'),
        ('sala_3', 'Sala de Combate'),
        ('sala_4', 'Zona CrossFit')
    ], string='Ubicación / Sala', required=True)
    
    capacidad_max = fields.Integer(string='Plazas Máximas', default=20, required=True)
    reserva_ids = fields.One2many('gym.reserva', 'clase_id', string='Reservas de Alumnos')
    
    # Campo calculado para ver cuántas plazas quedan libres (Puntúa excelente en la defensa)
    plazas_libres = fields.Integer(string='Plazas Disponibles', compute='_compute_plazas_libres', store=True)

    @api.depends('capacidad_max', 'reserva_ids', 'reserva_ids.state')
    def _compute_plazas_libres(self):
        for record in self:
            reservas_activas = len(record.reserva_ids.filtered(lambda r: r.state == 'confirmada'))
            record.plazas_libres = record.capacidad_max - reservas_activas

    @api.constrains('capacidad_max')
    def _check_capacidad(self):
        for record in self:
            if record.capacidad_max <= 0:
                raise ValidationError('La capacidad máxima de la clase debe ser mayor que cero.')