# Demo Water Utility Website — Odoo 20

A bright, contemporary Latvian-language landing page for the fictional **Demo Ūdenssaimniecība SIA** website.

## Included
- Odoo 20 website module (`website` dependency only).
- Homepage replacement using an inherited QWeb view.
- Responsive layout using Odoo's Bootstrap-based frontend.
- Custom SCSS registered in `web.assets_frontend`.
- Animated, inline SVG water infrastructure hero illustration (no external image or JS library).
- Lightweight animated statistic counters.
- Reduced-motion accessibility support.

## Installation
1. Copy `website_demo_water_utility` into an Odoo addons directory.
2. Restart Odoo and update the Apps list.
3. Install **Demo Water Utility Website** from Apps.
4. Open the website and clear/refresh frontend assets if the browser shows cached styles.

For command-line deployment, update the module with:
`odoo-bin -d <database> -u website_demo_water_utility --stop-after-init`

## Notes
- The module changes the homepage only; existing Odoo header, footer, menus, contact page and backend remain in place.
- The contact and about links use standard Odoo routes (`/contactus`, `/about-us`). Adjust these if the demo uses different routes.
- Replace the fictional metrics and contact information with verified demo data before presenting it as live operational information.
- Content sections are wrapped in Odoo website structure containers to retain Website Builder compatibility. The custom illustration is inline SVG for crisp scaling and low page weight.
