# Greenville with Josh

Editing with Claude? Read `CLAUDE.md` first. It covers the workflow (always start from the latest `main`, use a branch and a PR, check the Netlify preview, then merge), where content lives, and the design rules.

Static site for Josh Taylor (Realtor, XSell Upstate) at greenvillewithjosh.com. Built by Amplify.

- `src/build.py` generates every page into `site/` (run `python3 src/build.py`).
- `site/` is the publish folder: HTML, `styles.css`, `app.js`, `img/`.
- Netlify: publish directory `site`, build command `python3 src/build.py` (set in `netlify.toml`).
- Listing search, saved searches, home value requests and alerts hand off to Josh's Sierra Interactive site (joshua.xsellupstate.com), which carries the IDX feed and the XSell lead CRM. No IDX credentials live in this repo.
- The contact form uses Netlify Forms (form name `contact`). Turn on form detection in Netlify and set the notification email.
- gvlwithjosh.com redirects to greenvillewithjosh.com (rules in `netlify.toml`) once both domains are added in Netlify.
