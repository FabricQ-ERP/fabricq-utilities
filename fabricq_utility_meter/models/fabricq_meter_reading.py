from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

# A reading is flagged as an anomaly when its consumption is more than this
# many times the average of the previous validated readings.
ANOMALY_FACTOR = 3.0
ANOMALY_HISTORY = 3


class FabricqMeterReading(models.Model):
    _name = "fabricq.meter.reading"
    _description = "Meter Reading"
    _order = "date desc, id desc"

    meter_id = fields.Many2one("fabricq.meter", required=True, ondelete="cascade", index=True)
    service_point_id = fields.Many2one(related="meter_id.service_point_id", store=True)
    uom_id = fields.Many2one(related="meter_id.uom_id")
    date = fields.Date(required=True, default=fields.Date.context_today)
    value = fields.Float(string="Register Value", required=True, digits=(16, 3))
    source = fields.Selection(
        [("manual", "Field reading"), ("remote", "Remote / smart meter"),
         ("customer", "Customer"), ("estimated", "Estimated")],
        default="manual", required=True,
    )
    state = fields.Selection(
        [("draft", "Draft"), ("validated", "Validated"), ("rejected", "Rejected")],
        default="draft", required=True, index=True,
    )
    previous_reading_id = fields.Many2one(
        "fabricq.meter.reading", compute="_compute_consumption", store=True,
        help="The latest validated reading of the same meter before this one.",
    )
    consumption = fields.Float(compute="_compute_consumption", store=True, digits=(16, 3))
    rollover = fields.Boolean(compute="_compute_consumption", store=True,
                              help="The register passed its maximum value and restarted from zero.")
    anomaly = fields.Boolean(compute="_compute_consumption", store=True,
                             help="Consumption is unusually high compared with recent history.")
    company_id = fields.Many2one(related="meter_id.company_id", store=True)
    note = fields.Char()

    def _get_previous(self):
        self.ensure_one()
        if not self.meter_id:
            return self.browse()
        domain = [
            ("meter_id", "=", self.meter_id.id),
            ("state", "=", "validated"),
            ("date", "<=", self.date),
        ]
        if self.id and isinstance(self.id, int):
            domain.append(("id", "!=", self.id))
        candidates = self.search(domain).filtered(
            lambda r: r.date < self.date or (self.id and isinstance(self.id, int) and r.id < self.id)
        )
        return candidates.sorted(lambda r: (r.date, r.id), reverse=True)[:1]

    @api.depends("meter_id", "date", "value", "meter_id.reading_ids.state", "meter_id.digits")
    def _compute_consumption(self):
        for reading in self:
            prev = reading._get_previous()
            reading.previous_reading_id = prev
            reading.rollover = False
            reading.anomaly = False
            if not prev:
                reading.consumption = 0.0
                continue
            delta = reading.value - prev.value
            if delta < 0 and reading.meter_id.digits:
                delta += 10 ** reading.meter_id.digits
                reading.rollover = True
            reading.consumption = delta
            history = self.search([
                ("meter_id", "=", reading.meter_id.id),
                ("state", "=", "validated"),
                ("date", "<", reading.date),
                ("previous_reading_id", "!=", False),
            ], order="date desc, id desc", limit=ANOMALY_HISTORY)
            if history:
                average = sum(history.mapped("consumption")) / len(history)
                reading.anomaly = average > 0 and delta > ANOMALY_FACTOR * average

    @api.constrains("value")
    def _check_value(self):
        for reading in self:
            if reading.value < 0:
                raise ValidationError(self.env._("A register value cannot be negative."))

    def action_validate(self):
        for reading in self:
            if reading.state != "draft":
                raise UserError(self.env._("Only draft readings can be validated."))
            if reading.meter_id.state != "installed":
                raise UserError(self.env._("Readings can only be validated for installed meters."))
            prev = reading._get_previous()
            if prev and reading.value < prev.value and not reading.meter_id.digits:
                raise UserError(self.env._(
                    "The reading %(value)s is lower than the previous reading %(prev)s and the meter "
                    "has no register digits set, so it cannot be a rollover.",
                    value=reading.value, prev=prev.value,
                ))
            reading.state = "validated"
        self.meter_id.reading_ids._compute_consumption()

    def action_reject(self):
        self.write({"state": "rejected"})
        self.meter_id.reading_ids._compute_consumption()

    def action_reset_draft(self):
        self.write({"state": "draft"})
        self.meter_id.reading_ids._compute_consumption()
