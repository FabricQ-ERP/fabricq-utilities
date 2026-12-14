{
    "name": "FabricQ Backend Theme",
    "summary": "FabricQ look for the Odoo backend: navy navigation bar, IBM Plex Sans, calmer colours",
    "version": "20.0.1.0.1",
    "category": "Themes/Backend",
    "author": "FabricQ",
    "website": "https://fabricq.org",
    "license": "LGPL-3",
    "depends": ["web", "mail"],
    "data": [
        "views/webclient_templates.xml",
        "data/menus.xml",
    ],
    "assets": {
        "web._assets_primary_variables": [
            ("prepend", "fabricq_backend_theme/static/src/scss/primary_variables.scss"),
        ],
        "web.assets_backend": [
            "fabricq_backend_theme/static/src/scss/fonts.scss",
            "fabricq_backend_theme/static/src/scss/backend.scss",
        ],
        "web.assets_frontend": [
            "fabricq_backend_theme/static/src/scss/fonts.scss",
        ],
    },
    "installable": True,
}
