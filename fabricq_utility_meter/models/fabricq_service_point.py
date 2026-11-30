from odoo import fields, models


class FabricqServicePoint(models.Model):
    _inherit = "fabricq.service.point"

    meter_ids = fields.One2many("fabricq.meter", "service_point_id", string="Meters")
    meter_count = fields.Integer(compute="_compute_meter_count")

    def _compute_meter_count(self):
        for point in self:
            point.meter_count = len(point.meter_ids)
