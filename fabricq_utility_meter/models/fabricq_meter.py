from dateutil.relativedelta import relativedelta

from odoo import api, fields, models


class FabricqMeter(models.Model):
    _name = "fabricq.meter"
    _description = "Utility Meter"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "name"

    name = fields.Char(string="Serial Number", required=True, tracking=True)
    service_point_id = fields.Many2one("fabricq.service.point", string="Service Point", tracking=True, index=True)
    partner_id = fields.Many2one(related="service_point_id.partner_id", store=True)
    service_id = fields.Many2one("fabricq.utility.service", string="Service", required=True)
    uom_id = fields.Many2one(related="service_id.uom_id")
    meter_type = fields.Selection(
        [("mechanical", "Mechanical"), ("smart", "Smart / remote")],
        default="mechanical", required=True,
    )
    state = fields.Selection(
        [("stock", "In stock"), ("installed", "Installed"), ("removed", "Removed")],
        default="stock", required=True, tracking=True,
    )
    installed_date = fields.Date(tracking=True)
    removed_date = fields.Date(tracking=True)
    digits = fields.Integer(
        string="Register Digits", default=5,
        help="Number of whole-number digits on the register. Used to detect rollover "
             "(the counter passing its maximum and starting again from zero).",
    )
    verification_date = fields.Date(string="Last Verification", tracking=True)
    verification_interval_years = fields.Integer(string="Verification Interval (years)")
    next_verification_date = fields.Date(compute="_compute_next_verification_date", store=True)
    verification_due = fields.Boolean(compute="_compute_verification_due", search="_search_verification_due")
    reading_ids = fields.One2many("fabricq.meter.reading", "meter_id", string="Readings")
    last_reading_id = fields.Many2one("fabricq.meter.reading", string="Last Reading Record", compute="_compute_last_reading", store=True)
    last_reading_value = fields.Float(related="last_reading_id.value", string="Last Reading")
    last_reading_date = fields.Date(related="last_reading_id.date", string="Last Reading Date")
    reading_count = fields.Integer(compute="_compute_reading_count")
    company_id = fields.Many2one("res.company", required=True, default=lambda self: self.env.company)
    active = fields.Boolean(default=True)

    _name_company_uniq = models.Constraint(
        "UNIQUE (name, company_id)", "The meter serial number must be unique per company."
    )

    @api.depends("verification_date", "verification_interval_years")
    def _compute_next_verification_date(self):
        for meter in self:
            if meter.verification_date and meter.verification_interval_years:
                meter.next_verification_date = meter.verification_date + relativedelta(
                    years=meter.verification_interval_years
                )
            else:
                meter.next_verification_date = False

    def _compute_verification_due(self):
        today = fields.Date.context_today(self)
        for meter in self:
            meter.verification_due = bool(meter.next_verification_date and meter.next_verification_date <= today)

    def _search_verification_due(self, operator, value):
        if operator not in ("=", "!=") or not isinstance(value, bool):
            return NotImplemented
        today = fields.Date.context_today(self)
        due = [("next_verification_date", "<=", today)]
        if (operator == "=") == value:
            return due
        return ["|", ("next_verification_date", "=", False), ("next_verification_date", ">", today)]

    @api.depends("reading_ids.date", "reading_ids.state", "reading_ids.value")
    def _compute_last_reading(self):
        for meter in self:
            valid = meter.reading_ids.filtered(lambda r: r.state == "validated").sorted(
                lambda r: (r.date, r.id), reverse=True
            )
            meter.last_reading_id = valid[:1]

    def _compute_reading_count(self):
        for meter in self:
            meter.reading_count = len(meter.reading_ids)

    def action_install(self):
        for meter in self:
            meter.write({
                "state": "installed",
                "installed_date": meter.installed_date or fields.Date.context_today(self),
                "removed_date": False,
            })

    def action_remove(self):
        self.write({"state": "removed", "removed_date": fields.Date.context_today(self)})

    def action_view_readings(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Readings"),
            "res_model": "fabricq.meter.reading",
            "view_mode": "list,form",
            "domain": [("meter_id", "=", self.id)],
            "context": {"default_meter_id": self.id},
        }
