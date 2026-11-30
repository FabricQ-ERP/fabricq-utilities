# FabricQ Utilities

Water, wastewater and heat utility processes as standard modules, with no custom code per customer.

Part of [FabricQ](https://github.com/FabricQ-ERP/fabricq), an open-source ERP distribution built on the unmodified Odoo Community 19.0 core.

## Modules

| Module | Name | Scope | Status |
| --- | --- | --- | --- |
| `fabricq_utility_base` | Utilities base | Service points, utility services and units of measure shared by all utility modules. | Implemented |
| `fabricq_utility_meter` | Meters & readings | Meter register, installation and verification history; manual, remote and customer readings with validation. | Implemented |
| `fabricq_utility_connection` | Service contracts & connections | Connection applications, technical conditions, service contracts and their lifecycle. | Planned |
| `fabricq_utility_tariff` | Tariffs | Water and wastewater tariffs as versioned rule packages with validity dates. | Planned |
| `fabricq_utility_billing` | Mass billing | Billing periods, estimated consumption, mass invoicing and corrections. | Planned |
| `fabricq_utility_debt` | Debt management | Reminders, payment plans, collection stages and hand-over to debt collectors. | Planned |
| `fabricq_utility_forecast` | Consumption forecasting | Consumption forecasts per customer group, area and season from reading history. | Planned |
| `fabricq_utility_fault` | Faults & outages | Emergency calls, network faults, planned outages and customer notifications. | Planned |
| `fabricq_utility_network` | Network operations planning | Inspection and maintenance plans for pipes, pump stations and treatment plants. | Planned |
| `fabricq_utility_asset` | Linear asset lifecycle | Pipe sections, pump stations and plant equipment from commissioning to replacement, linked to GIS. | Planned |
| `fabricq_utility_loto` | Safety & LOTO | Lock-out / tag-out procedures, permits to work and safety checklists. | Planned |

Modules marked *Planned* have a manifest and description only and are set to `installable: False` until they are implemented and tested.

## Installation

1. Install Odoo Community 19.0 (official [odoo/odoo](https://github.com/odoo/odoo), branch `19.0`).
2. Add this repository to the Odoo `--addons-path`.
3. Install the modules from Apps.

## Licence

LGPL-3.0. Odoo is a trademark of Odoo S.A.; FabricQ is not affiliated with Odoo S.A.
