# -*- coding: utf-8 -*-

# from odoo import models, fields, api

class Adoptante(models.Model):
    _name = 'refugioggj.Adoptante'
    _description = 'Adoptante'

    nombre = fields.Char(required=True, string="Nombre")
    apellidos = fields.Char(required=True,string="Apellidos")
    dni = fields.Char(required=True,string="DNI")
    telefono = fields.Char(required=True,string="Telefono")
    email = fields.Char(string="Email")
    fecha_alta = fields.Date(required=True,string="Fecha de alta")
    solicitud_ids = fields.One2many('refugioggj.Solicitudes',string="Solicitudes")

    nombre_completo = fields.Char(compute="compute_nombre_completo")
    total_solicitudes = fields.Integer(compute="compute_total_solicitudes")


    @api.depends('nombre','apellidos')
    def compute_nombre_completo(self):
        for adpotante in self:
            if adpotante.apellidos and adpotante.nombre:
                adoptante.nombre_completo = adoptante.nombre + ' ' + adpotante.apellidos
            else:
                adoptante.nombre_completo = ""


    @api.depends('solicitud_ids')
    def compute_total_solicitudes(self):
        for adoptante in self:
            if adoptante.solicitud_ids:
                adoptante.total_solicitudes = len(adoptante.solicitud_ids)



class Animal(models.Model):
    _name = 'refugioggj.Animal'
    _description = 'Animal'

    nombre = fields.Char(required=True,string="Nombre")
    especie = fields.Selection(
        selection=[
            ('perro', 'Perro'),
            ('gato', 'Gato'),
            ('otro', 'Otro')
        ],
        string='Especie',
        default='perro'
    )

    raza = fields.Char(string="Raza")
    sexo = fields.Selection(selection=[('m','Macho'), ('h','Hembra')], default='m')
    fecha_nacimiento = fields.Date()
    fecha_ingreso = fields.Date(required=True,string="Fecha de ingreso")
    imagen = fields.binary(string="Imagen")
    estado = fields.Selection(
        selection=[
            ('disp', 'Disponible'),
            ('proceso', 'En proceso de adopción'),
            ('adopt', 'Adoptado')
        ],
        string='Estado',
        default='disp'
    )
    solicitud_ids = fields.One2many('refugioggj.Solicitudes',string="Solicitudes")
    total_solicitudes = fields.Integer(compute="compute_total_solicitudes")

    @api.depends('solicitud_ids')
    def compute_total_solicitudes(self):
        for adoptante in self:
            if adoptante.solicitud_ids:
                adoptante.total_solicitudes = len(adoptante.solicitud_ids)



class Solicitudes(models.Model):
    _name = 'refugioggj.Solicitudes'
    _description = 'Solicitudes'

    referencia = fields.Char(string="Referencia",required=True)
    fecha_alta = fields.Date(string="Fecha de alta",required=True)
    adoptante_id = fields.Many2one('refugioggj.Adoptante',string="Adoptante")
    animal_id = fields.Many2one('refugioggj.Animal',string="Animal")
    estado = fields.Selection(
        selection=[
            ('pend', 'Peniente'),
            ('aprob', 'Aprobada'),
            ('rechaz', 'Rechaza')
        ],
        string='Estado',
        default='pend'
    )
    observaciones = fields.Text(string="Observaciones")