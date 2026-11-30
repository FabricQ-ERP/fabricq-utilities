from odoo import fields, models


class FabricqServicePoint(models.Model):
    _name = "fabricq.service.point"
    _description = "Service Point"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "name"

    name = fields.Char(string="Reference", required=True, tracking=True)
    partner_id = fields.Many2one("res.partner", string="Customer", tracking=True)
    street = fields.Char()
    city = fields.Char()
    zip = fields.Char()
    cadastral_number = fields.Char(string="Cadastral Number")
    service_ids = fields.Many2many("fabricq.utility.service", string="Services")
    company_id = fields.Many2one("res.company", required=True, default=lambda self: self.env.company)
    active = fields.Boolean(default=True)
    note = fields.Html()

    _name_company_uniq = models.Constraint(
        "UNIQUE (name, company_id)", "The service point reference must be unique per company."
    )
