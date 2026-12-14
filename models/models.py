# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import date
class Adoptante(models.Model):
    _name = 'refugioggj.adoptante'
    _description = 'Adoptante'
    _rec_name = 'nombre'
    nombre = fields.Char(required=True, string="Nombre")
    apellidos = fields.Char(required=True,string="Apellidos")
    dni = fields.Char(required=True,string="DNI")
    telefono = fields.Char(required=True,string="Telefono")
    email = fields.Char(string="Email")
    fecha_alta = fields.Date(required=True,string="Fecha de alta")
    solicitud_ids = fields.One2many(
        'refugioggj.solicitudes',
        'adoptante_id',
        string="Solicitudes realizadas"
    )

    nombre_completo = fields.Char(compute="compute_nombre_completo")
    total_solicitudes = fields.Integer(compute="compute_total_solicitudes")


    @api.depends('nombre','apellidos')
    def compute_nombre_completo(self):
        for adoptante in self:
            if adoptante.apellidos and adoptante.nombre:
                adoptante.nombre_completo = adoptante.nombre + ' ' + adoptante.apellidos
            else:
                adoptante.nombre_completo = ""


    @api.depends('solicitud_ids')
    def compute_total_solicitudes(self):
        for adoptante in self:
                adoptante.total_solicitudes = len(adoptante.solicitud_ids)


class Animal(models.Model):
    _name = 'refugioggj.animal'
    _description = 'Animal'
    _rec_name = 'nombre'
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
    imagen = fields.Binary(string="Imagen")
    estado = fields.Selection(
        selection=[
            ('disp', 'Disponible'),
            ('proceso', 'En proceso de adopción'),
            ('adopt', 'Adoptado')
        ],
        string='Estado',
        default='disp'
    )
    solicitud_ids = fields.One2many(
        'refugioggj.solicitudes',
        'animal_id',
        string="Solicitudes de adopción"
    )
    total_solicitudes = fields.Integer(compute="compute_total_solicitudes")

    @api.depends('solicitud_ids')
    def compute_total_solicitudes(self):
        for adoptante in self:
                adoptante.total_solicitudes = len(adoptante.solicitud_ids)


    @api.constrains('nombre')
    def check_nombre(self):
        for animal in self:
            for letra in animal.nombre :
                if letra.isdigit():
                    raise ValueError("El nombre no puede contener numeros")


    @api.constrains('fecha_nacimiento')
    def check_fecha_nacimiento(self):
        for animal in self:
            if animal.fecha_nacimiento > date.today():
                raise ValueError("La fecha de nacimiento no puede ser posterior a hoy")


class Solicitudes(models.Model):
    _name = 'refugioggj.solicitudes'
    _description = 'Solicitudes'

    referencia = fields.Char(string="Referencia",required=True)
    fecha_solicitud = fields.Date(string="Fecha de solicitud",required=True)
    adoptante_id = fields.Many2one(
        'refugioggj.adoptante',
        string="Adoptante",
        required=True
    )

    animal_id = fields.Many2one(
        'refugioggj.animal',
        string="Animal",
        required=True
    )
    estado = fields.Selection(
        selection=[
            ('pend', 'Pendiente'),
            ('aprob', 'Aprobada'),
            ('rechaz', 'Rechaza')
        ],
        string='Estado',
        default='pend'
    )
    observaciones = fields.Text(string="Observaciones")