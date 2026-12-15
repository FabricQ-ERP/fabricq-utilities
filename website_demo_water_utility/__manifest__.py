{
    "name": "Demo Water Utility Website",
    "summary": "Public website for the fictional water utility in the FabricQ demo",
    "description": "Latvian homepage for Demo Ūdenssaimniecība SIA: network status, self-service links to the Odoo portal and helpdesk, planned works with address filter, water quality and contacts.",
    "category": "Website/Theme",
    "version": "20.0.3.1.0",
    "author": "FabricQ",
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
