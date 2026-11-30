from datetime import date

from odoo.exceptions import UserError, ValidationError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestMeterReading(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.point = cls.env["fabricq.service.point"].create({"name": "SP-T1"})
        cls.meter = cls.env["fabricq.meter"].create({
            "name": "M-T1",
            "service_point_id": cls.point.id,
            "service_id": cls.env.ref("fabricq_utility_base.service_water").id,
            "digits": 5,
        })
        cls.meter.action_install()

    def _read(self, day, value, validate=True, meter=None):
        reading = self.env["fabricq.meter.reading"].create({
            "meter_id": (meter or self.meter).id, "date": day, "value": value,
        })
        if validate:
            reading.action_validate()
        return reading

    def test_first_reading_has_no_consumption(self):
        r = self._read(date(2026, 1, 31), 100)
        self.assertEqual(r.consumption, 0)
        self.assertFalse(r.previous_reading_id)

    def test_consumption_from_previous_validated(self):
        self._read(date(2026, 1, 31), 100)
        r2 = self._read(date(2026, 2, 28), 112.5)
        self.assertAlmostEqual(r2.consumption, 12.5)
        self.assertEqual(self.meter.last_reading_value, 112.5)

    def test_rejected_reading_is_skipped(self):
        self._read(date(2026, 1, 31), 100)
        bad = self._read(date(2026, 2, 28), 900, validate=False)
        bad.action_reject()
        r3 = self._read(date(2026, 3, 31), 120)
        self.assertAlmostEqual(r3.consumption, 20)

    def test_rollover(self):
        self._read(date(2026, 1, 31), 99990)
        r2 = self._read(date(2026, 2, 28), 15)
        self.assertTrue(r2.rollover)
        self.assertAlmostEqual(r2.consumption, 25)

    def test_lower_value_without_digits_is_refused(self):
        meter = self.meter.copy({"name": "M-T2", "digits": 0})
        meter.action_install()
        self._read(date(2026, 1, 31), 100, meter=meter)
        r2 = self._read(date(2026, 2, 28), 90, validate=False, meter=meter)
        with self.assertRaises(UserError):
            r2.action_validate()

    def test_anomaly_flag(self):
        self._read(date(2026, 1, 31), 100)
        self._read(date(2026, 2, 28), 110)
        self._read(date(2026, 3, 31), 120)
        normal = self._read(date(2026, 4, 30), 131, validate=False)
        self.assertFalse(normal.anomaly)
        normal.action_validate()
        spike = self._read(date(2026, 5, 31), 200, validate=False)
        self.assertTrue(spike.anomaly)

    def test_negative_value_refused(self):
        with self.assertRaises(ValidationError):
            self._read(date(2026, 1, 31), -1, validate=False)

    def test_reading_requires_installed_meter(self):
        meter = self.meter.copy({"name": "M-T3"})
        r = self._read(date(2026, 1, 31), 10, validate=False, meter=meter)
        with self.assertRaises(UserError):
            r.action_validate()

    def test_verification_due(self):
        self.meter.write({"verification_date": date(2020, 1, 1), "verification_interval_years": 4})
        self.assertEqual(self.meter.next_verification_date, date(2024, 1, 1))
        self.assertTrue(self.meter.verification_due)
        self.assertIn(self.meter, self.env["fabricq.meter"].search([("verification_due", "=", True)]))
