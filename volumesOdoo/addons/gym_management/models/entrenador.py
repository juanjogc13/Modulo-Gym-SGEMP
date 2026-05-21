# -*- coding: utf-8 -*-
from odoo import models, fields

class GymEntrenador(models.Model):
    _name = 'gym.entrenador'
    _description = 'Entrenador / Monitor'

    name = fields.Char(string='Nombre del Instructor', required=True)
    especialidad = fields.Selection([
        ('musculacion', 'Musculación y Fitness'),
        ('cardio', 'Coreografías y Cardio'),
        ('cuerpo_mente', 'Cuerpo y Mente (Yoga/Pilates)'),
        ('combate', 'Deportes de Contacto')
    ], string='Especialidad Principal', required=True)
    
    clase_ids = fields.One2many('gym.clase', 'entrenador_id', string='Clases que Imparte')