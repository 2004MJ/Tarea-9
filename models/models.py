from odoo import models, fields

class TestModel(models.Model):
    _name = 'test.model'
    _description = 'Modelo de Prueba para Vistas'

    name = fields.Char(string="Nombre", required=True)
    
    # Campos de ejemplo que pide el PDF (Página 3 y 4)
    ex_field = fields.Char(string="Campo Ejemplo 1")
    ex_field_2 = fields.Integer(string="Campo Ejemplo 2")
    ex_field_3 = fields.Boolean(string="Campo Ejemplo 3 (Invisible)")
    description = fields.Text(string="Descripción")
