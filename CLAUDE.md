# Greenville with Josh: instructions for Claude

This is the website for Josh Taylor, a Realtor with XSell Upstate in Greenville, SC. It's a static site hosted on Netlify. Two people edit it with Claude: Josh, and Kyle (Amplify, the designer). Most requests come from people who aren't developers, so explain what you changed in plain language.

## Workflow (follow it every time)

GitHub `main` is the only source of truth, and Netlify publishes `main` to the live site at https://gvlwithjosh.netlify.app. Pull request previews are at `https://deploy-preview-<number>--gvlwithjosh.netlify.app`.

1. **Start from the latest `main`.** Before any change, fetch and start your branch from `origin/main`. The other person may have merged changes since your last session. Never work from an old copy or a zip file.
2. **Work on a branch**, never directly on `main`.
3. **Build and check.** Run `python3 src/build.py`, and make sure it prints `built` with no errors. Then preview with `cd site && python3 -m http.server 8000`.
4. **Open a pull request** with a short plain-English summary of what changed.
5. **Netlify posts a Deploy Preview link** on the pull request. Give that link to the person so they can check the change on a phone and a computer.
6. **Merge only when the person says it looks good.** After the merge, Netlify updates the live site in about a minute.
7. **Merge or close your pull request before the session ends,** so the next person starts from an up-to-date `main`. If another pull request is still open, mention it before starting new work, so two people don't edit the same thing at once.

If `main` changed while you were working, merge `origin/main` into your branch and rebuild before merging.

## How the site is built

- `src/build.py` is the source of all page content. It writes every page into `site/`. Edit content in `build.py`, never in `site/**/*.html`, because the next build overwrites those files. Commit both `src/build.py` and the rebuilt `site/` files.
- `site/styles.css` is all the styling, edited by hand.
- `site/app.js` handles all the interactions, edited by hand. That covers the header turning solid on scroll, the Buy/Sell tabs, count-up stats, the payment estimator, the story carousel, the town finder, the contact form chips and the floating call button on phones.
- `site/img/` holds the Liberty Bridge photo (CC0, credit in `docs/PHOTO-CREDITS.md`) and Josh's headshot. Add new photos here and keep them under about 300 KB.
- `netlify.toml` holds the build settings, the gvlwithjosh.com redirect, and redirects for old `/property-search/` links. Don't change it unless asked.

## Where content lives in `src/build.py`

| What | Where |
|---|---|
| Phone, email, headshot, Sierra links | Constants at the top (`PHONE`, `EMAIL`, `HEADSHOT`, `SEARCH_ALL`, `MAP`, `VALUE`, `TRACKER`) |
| Towns, their tags and short blurbs | `TOWNS`, `TAGS`, `BLURB` |
| Header, nav menu, page titles and SEO tags | `head()` |
| Footer and legal line | `FOOT` |
| Home page sections, in order: hero and search, team ratings, intro and stats, buying and selling, payment estimator, stories, town finder, FAQ, contact | the `home = ...` block |
| About page | the `about = ...` block |
| Thanks, privacy and 404 pages | the `simple(...)` calls at the bottom |

## Design rules

- **Colors:** XSell navy `#142C72` for buttons and headings. Green `#09B526` is only an accent for small labels, underlines and the call button. White and the light mist background `#f3f5f9`.
- **Fonts:** Newsreader for headlines, Public Sans for everything else.
- **Look:** rounded panels with soft shadows and real photos. Kyle rejected designs that looked generic or "AI", such as gradients, clipart and icon tiles, and also designs that were too blocky and stark. Stay in between. Avoid all-caps headings and tiny cramped labels.
- Keep every page working on phones, and keep `prefers-reduced-motion` respected.
- Use real photos only, never AI-generated or stock clipart. Josh can supply photos.

## Don't touch without asking

- **Listing search stays on Sierra.** Search, town, map, home value, listing alerts and featured listing links go to Josh's Sierra Interactive site (`joshua.xsellupstate.com`). That site carries the MLS (IDX) feed and sends leads to the XSell CRM. Don't remove these links or try to build an MLS search into this site.
- **Never put logins, passwords, API keys or IDX credentials in the repo.**
- **Facts.** Josh's numbers (5+ years, 50+ families) are his. The $70M sold, 300+ homes, 97% of asking and the review counts belong to the XSell team, and the site says so. Keep that labeling. Don't invent reviews, testimonials, awards or credentials.
- **Required real estate details** stay in the footer on every page: the brokerage name and address (XSell Upstate, Greg Taylor, Broker in Charge), the MLS/IDX disclaimer and Equal Housing Opportunity.
- **The contact form** (`name="contact"`, Netlify Forms) needs its `form-name` hidden field and honeypot to keep working.
- **The payment estimator** uses rough example numbers (rate 7.0%, tax 0.55% a year). Update the rate when asked, and keep the "rough estimate" note.

## Open items

- Turn on Netlify form detection and the notification email, if that's not done yet.
- greenvillewithjosh.com and gvlwithjosh.com still point to the Sierra site. Switching DNS is a separate decision for Kyle and Josh.
- "Your Home Sold Guaranteed" was left out because no terms were published. Add it only with the real terms.
