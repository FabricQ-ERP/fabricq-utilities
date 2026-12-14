{
    "name": "Demo Water Utility Website",
    "summary": "Bright, contemporary Odoo website for a fictional water utility",
    "description": "A responsive water utility landing page with an animated SVG infrastructure illustration.",
    "category": "Website/Theme",
    "version": "20.0.1.0.0",
    "author": "FabricQ Demo",
    "license": "LGPL-3",
    "depends": ["website"],
    "data": [
        "views/homepage.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "website_demo_water_utility/static/src/scss/water_utility.scss",
            "website_demo_water_utility/static/src/js/water_utility.js",
        ],
    },
    "installable": True,
    "application": False,
}
