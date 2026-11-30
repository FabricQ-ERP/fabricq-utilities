from odoo import fields, models


class FabricqUtilityService(models.Model):
    _name = "fabricq.utility.service"
    _description = "Utility Service"
    _order = "sequence, name"

    name = fields.Char(required=True, translate=True)
    code = fields.Char(required=True)
    sequence = fields.Integer(default=10)
    uom_id = fields.Many2one("uom.uom", string="Unit of Measure", required=True)
    active = fields.Boolean(default=True)

    _code_uniq = models.Constraint("UNIQUE (code)", "The service code must be unique.")
