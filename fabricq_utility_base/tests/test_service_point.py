from psycopg2 import IntegrityError

from odoo.tests import TransactionCase, tagged
from odoo.tools import mute_logger


@tagged("post_install", "-at_install")
class TestServicePoint(TransactionCase):
    def test_default_services_exist(self):
        water = self.env.ref("fabricq_utility_base.service_water")
        self.assertEqual(water.uom_id, self.env.ref("uom.product_uom_cubic_meter"))

    def test_reference_unique_per_company(self):
        self.env["fabricq.service.point"].create({"name": "SP-1"})
        with mute_logger("odoo.sql_db"), self.assertRaises(IntegrityError):
            self.env["fabricq.service.point"].create({"name": "SP-1"})
