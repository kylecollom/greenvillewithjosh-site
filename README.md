# Greenville with Josh

Static site for Josh Taylor (Realtor, XSell Upstate) at greenvillewithjosh.com. Built by Amplify.

- `src/build.py` generates every page into `site/` (run `python3 src/build.py`).
- `site/` is the publish folder: HTML, `styles.css`, `app.js`, `img/`.
- Netlify: publish directory `site`, build command `python3 src/build.py` (set in `netlify.toml`).
- Listing search, saved searches, home value requests and alerts hand off to Josh's Sierra Interactive site (joshua.xsellupstate.com), which carries the IDX feed and the XSell lead CRM. No IDX credentials live in this repo.
- The contact form uses Netlify Forms (form name `contact`). Turn on form detection in Netlify and set the notification email.
- gvlwithjosh.com redirects to greenvillewithjosh.com (rules in `netlify.toml`) once both domains are added in Netlify.

## WordPress + Showcase IDX version

Showcase IDX only runs as a WordPress plugin, so `src/build_wp.py` turns the same design into a WordPress theme at `wordpress/greenville-with-josh/` (run it after `src/build.py`).

Setup on the WordPress host:
1. Zip `wordpress/greenville-with-josh` and upload it in Appearance > Themes > Add New > Upload, then activate it.
2. Install and activate the Showcase IDX plugin, and connect it with the API key from Josh's Showcase IDX dashboard.
3. In Showcase, set the search page (default `/search/`), and create a hotsheet for Josh's featured listings.
4. Settings > Reading: show a static page as the homepage (any page; the theme's front-page template draws the home page).
5. Appearance > Customize > Listings and contact: paste the hotsheet or slideshow shortcode, and confirm the search page path. A contact form plugin shortcode can go there too.
6. Optional: create pages like `/greer-homes/` with a Showcase hotsheet for that town. The town finder links to them automatically and falls back to the search page.
