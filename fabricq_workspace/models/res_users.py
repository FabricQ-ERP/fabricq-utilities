from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import AccessError


class ResUsers(models.Model):
    _inherit = "res.users"

    @api.model
    def fabricq_workspace_data(self):
        """Sections of live counts for the current user's roles. Counts run with the user's own
        access rights, so a user only sees what they are allowed to open."""
        env = self.env
        user = env.user
        today = fields.Date.context_today(self)
        now = fields.Datetime.now()
        d = fields.Date.to_string
        dt = fields.Datetime.to_string

        def has(xmlid):
            return bool(env.ref(xmlid, raise_if_not_found=False)) and user.has_group(xmlid)

        def tile(label, model, domain, attention=False, name=None):
            if model not in env:
                return None
            try:
                count = env[model].search_count(domain)
            except AccessError:
                return None
            return {
                "label": label,
                "count": count,
                "attention": attention,
                "action": {"name": name or label, "res_model": model, "domain": domain},
            }

        def section(title, tiles):
            tiles = [t for t in tiles if t]
            return {"title": title, "tiles": tiles} if tiles else None

        sections = [section("Mans darbs", [
            tile("Manas aktivitātes šodien", "mail.activity",
                 [("user_id", "=", user.id), ("date_deadline", "<=", d(today))], attention=True),
            tile("Gaida manu apstiprinājumu", "approval.request",
                 [("approver_ids.user_id", "=", user.id), ("approver_ids.status", "=", "pending"),
                  ("request_status", "=", "pending")], attention=True),
            tile("Mani atvērtie uzdevumi", "project.task",
                 [("user_ids", "in", user.id), ("state", "not in", ["1_done", "1_canceled"])]),
        ])]

        if has("account.group_account_invoice") or has("account.group_account_readonly"):
            unpaid = [("move_type", "=", "out_invoice"), ("state", "=", "posted"),
                      ("payment_state", "in", ["not_paid", "partial"])]
            sections.append(section("Finanses", [
                tile("Neapmaksāti klientu rēķini", "account.move", unpaid),
                tile("Kavēti klientu rēķini", "account.move", unpaid + [("invoice_date_due", "<", d(today))], attention=True),
                tile("Piegādātāju rēķini melnrakstā", "account.move", [("move_type", "=", "in_invoice"), ("state", "=", "draft")]),
                tile("Bankas darījumi saskaņošanai", "account.bank.statement.line", [("is_reconciled", "=", False)], attention=True),
            ]))

        if has("helpdesk.group_helpdesk_user") or has("fabricq_utility_base.group_fabricq_utility_user"):
            open_t = [("stage_id.fold", "=", False)]
            sections.append(section("Klientu apkalpošana", [
                tile("Atvērtie pieteikumi", "helpdesk.ticket", open_t),
                tile("Pieteikumi bez atbildīgā", "helpdesk.ticket", open_t + [("user_id", "=", False)], attention=True),
                tile("Kavēts reakcijas laiks", "helpdesk.ticket", open_t + [("sla_fail", "=", True)], attention=True),
                tile("Rādījumi ar novirzēm", "fabricq.meter.reading", [("anomaly", "=", True), ("state", "=", "draft")], attention=True),
                tile("Rādījumi apstiprināšanai", "fabricq.meter.reading", [("state", "=", "draft")]),
            ]))

        if has("maintenance.group_equipment_manager"):
            open_r = [("close_date", "=", False)]
            sections.append(section("Apkope un tīkls", [
                tile("Atvērtie apkopes pieprasījumi", "maintenance.request", open_r),
                tile("Avārijas un bojājumi", "maintenance.request", open_r + [("maintenance_type", "=", "corrective")], attention=True),
                tile("Plānotā apkope 7 dienās", "maintenance.request",
                     open_r + [("maintenance_type", "=", "preventive"), ("schedule_date", "<=", dt(now + timedelta(days=7)))]),
                tile("Iekārtas un objekti", "maintenance.equipment", []),
            ]))

        if has("purchase.group_purchase_user"):
            sections.append(section("Iepirkumi un krājumi", [
                tile("Cenu pieprasījumi", "purchase.order", [("state", "in", ["draft", "sent"])]),
                tile("Pasūtījumi apstiprināšanai", "purchase.order", [("state", "=", "to approve")], attention=True),
                tile("Kavētas piegādes", "stock.picking",
                     [("picking_type_code", "=", "incoming"), ("state", "in", ["confirmed", "waiting", "assigned"]),
                      ("scheduled_date", "<", dt(now))], attention=True),
                tile("Iekšējie pieprasījumi", "approval.request", [("request_status", "=", "pending")]),
            ]))

        if has("hr.group_hr_user"):
            sections.append(section("Personāls", [
                tile("Prombūtnes apstiprināšanai", "hr.leave", [("state", "in", ["confirm", "validate1"])], attention=True),
                tile("Darbinieki", "hr.employee", []),
                tile("Kandidāti atlasē", "hr.applicant", [("application_status", "=", "ongoing")]),
                tile("Līgumi beidzas 60 dienās", "hr.version",
                     [("date_end", ">=", d(today)), ("date_end", "<=", d(today + timedelta(days=60)))], attention=True),
            ]))

        quick = []

        def q(label, model, ctx=None, group=None):
            if model in env and (group is None or has(group)) and env[model].has_access("create"):
                quick.append({"label": label, "action": {"name": label, "res_model": model, "context": ctx or {}}})

        q("Jauns klienta rēķins", "account.move", {"default_move_type": "out_invoice"}, "account.group_account_invoice")
        q("Jauns pieteikums", "helpdesk.ticket", None, "helpdesk.group_helpdesk_user")
        q("Jauns apkopes pieprasījums", "maintenance.request", None, "maintenance.group_equipment_manager")
        q("Jauns pirkuma pasūtījums", "purchase.order", None, "purchase.group_purchase_user")
        q("Pieteikt prombūtni", "hr.leave")
        q("Izdevumu atskaite", "hr.expense")

        months = ["janvāris", "februāris", "marts", "aprīlis", "maijs", "jūnijs", "jūlijs",
                  "augusts", "septembris", "oktobris", "novembris", "decembris"]
        return {
            "user": user.name,
            "company": user.company_id.name,
            "date": "%s. gada %s. %s" % (today.year, today.day, months[today.month - 1]),
            "sections": [s for s in sections if s],
            "quick": quick,
        }
