{
    "name": "FabricQ Backend Theme",
    "summary": "FabricQ look for the Odoo backend: FabricQ blue accents and IBM Plex Sans, line app icons and a plain home screen on the standard Odoo layout",
    "version": "20.0.1.2.0",
    "category": "Themes/Backend",
    "author": "FabricQ",
    "website": "https://fabricq.org",
    "license": "LGPL-3",
    "depends": ["web", "web_enterprise", "mail", "mysubscription"],
    "data": [
        "views/webclient_templates.xml",
        "data/menus.xml",
    ],
    "assets": {
        "web._assets_primary_variables": [
            ("prepend", "fabricq_backend_theme/static/src/scss/primary_variables.scss"),
        ],
        "web.assets_backend": [
            "fabricq_backend_theme/static/src/js/mysubscription_patch.js",
            "fabricq_backend_theme/static/src/scss/fonts.scss",
            "fabricq_backend_theme/static/src/scss/backend.scss",
            "fabricq_backend_theme/static/src/home_menu/home_menu_groups.js",
            "fabricq_backend_theme/static/src/home_menu/home_menu_groups.xml",
            "fabricq_backend_theme/static/src/home_menu/home_menu_groups.scss",
        ],
        "web.assets_frontend": [
            "fabricq_backend_theme/static/src/scss/fonts.scss",
        ],
    },
    "installable": True,
}
