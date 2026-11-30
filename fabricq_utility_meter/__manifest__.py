{
    "name": "FabricQ Utilities: Meters & readings",
    "summary": "Meter register, verification dates and readings with consumption, rollover and anomaly checks.",
    "version": "19.0.0.1.0",
    "category": "FabricQ Utilities",
    "author": "FabricQ",
    "website": "https://github.com/FabricQ-ERP/fabricq-utilities",
    "license": "LGPL-3",
    "depends": ["fabricq_utility_base"],
    "data": [
        "security/ir.model.access.csv",
        "views/fabricq_meter_reading_views.xml",
        "views/fabricq_meter_views.xml",
        "views/fabricq_service_point_views.xml",
        "views/fabricq_meter_menus.xml",
    ],
    "installable": True,
}
