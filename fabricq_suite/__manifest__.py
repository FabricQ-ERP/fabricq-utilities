{
    "name": "FabricQ Suite",
    "summary": "Entry points for the FabricQ industry modules (water billing, payment plans, network and assets, contract register, procurement plan, investment plan)",
    "description": "Adds the FabricQ industry apps to the home screen with their own icon shade, so they stand apart from the standard Odoo apps. Each app opens its module page until the module itself is installed.",
    "version": "20.0.1.0.0",
    "category": "FabricQ",
    "author": "FabricQ",
    "website": "https://fabricq.org",
    "license": "LGPL-3",
    "depends": ["web"],
    "data": ["data/menus.xml"],
    "assets": {
        "web.assets_backend": [
            "fabricq_suite/static/src/module_page.js",
            "fabricq_suite/static/src/module_page.xml",
            "fabricq_suite/static/src/module_page.scss",
        ],
    },
    "installable": True,
}
