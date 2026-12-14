{
    "name": "FabricQ Workspace",
    "summary": "Mana darba vieta: role-based home screen with live work counts and quick actions",
    "description": "A home screen for each role (finance, customer service, maintenance, procurement, HR, management) showing what needs attention now, with one-click access to the filtered lists and the most common new records.",
    "version": "20.0.1.0.3",
    "category": "Productivity",
    "author": "FabricQ",
    "website": "https://fabricq.org",
    "license": "LGPL-3",
    "depends": ["web", "mail"],
    "data": [
        "data/workspace.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "fabricq_workspace/static/src/workspace.js",
            "fabricq_workspace/static/src/workspace.xml",
            "fabricq_workspace/static/src/workspace.scss",
        ],
    },
    "installable": True,
}
