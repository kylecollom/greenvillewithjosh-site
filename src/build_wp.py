"""Turns the built static site (site/) into a WordPress theme (wordpress/greenville-with-josh/).
Run after src/build.py. Listings come from the Showcase IDX plugin via shortcodes set in the Customizer."""
import os, re, shutil
ROOT = os.path.join(os.path.dirname(__file__), "..")
SITE, OUT = os.path.join(ROOT, "site"), os.path.join(ROOT, "wordpress", "greenville-with-josh")
S = "https://joshua.xsellupstate.com"
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(os.path.join(OUT, "img"))
html = open(os.path.join(SITE, "index.html")).read()

def phpize(h):
    # Sierra hand-offs -> WordPress / Showcase equivalents
    h = re.sub(re.escape(S) + r'/(?!property-search|sellers|featured-listings|buyers|about)([a-z-]+)/', r"<?php echo esc_url( gwj_town_url( '\1' ) ); ?>", h)
    rep = {
        f"{S}/property-search/results/?searchtype=3": "<?php echo esc_url( gwj_search_url() ); ?>",
        f"{S}/property-search/results/": "<?php echo esc_url( gwj_search_url() ); ?>",
        f"{S}/property-search/property-tracker/#register": "<?php echo esc_url( gwj_search_url() ); ?>",
        f"{S}/featured-listings/": "<?php echo esc_url( home_url( '/#listings' ) ); ?>",
        f"{S}/sellers/free-market-analysis/": "<?php echo esc_url( home_url( '/#contact' ) ); ?>",
        f"{S}/buyers/mortgage-pre-approval/": "<?php echo esc_url( home_url( '/#contact' ) ); ?>",
        f"{S}/about/": f"{S}/about/",
        'src="/img/': 'src="<?php echo esc_url( get_template_directory_uri() ); ?>/img/',
        'href="/about/"': 'href="<?php echo esc_url( home_url( \'/about/\' ) ); ?>"',
        'href="/privacy/"': 'href="<?php echo esc_url( home_url( \'/privacy/\' ) ); ?>"',
        'href="/#': 'href="<?php echo esc_url( home_url( \'/\' ) ); ?>#',
        'href="/"': 'href="<?php echo esc_url( home_url( \'/\' ) ); ?>"',
        "Home search is provided through XSell Upstate's IDX website. ": "",
    }
    for a, b in rep.items(): h = h.replace(a, b)
    return h

head_end = html.index("</head>"); body_open = html.index("<body"); main_open = html.index('<main id="main">') + len('<main id="main">')
main_close = html.index("</main>")
header = """<!DOCTYPE html><html <?php language_attributes(); ?>><head><meta charset="<?php bloginfo( 'charset' ); ?>"><meta name="viewport" content="width=device-width,initial-scale=1">
<?php wp_head(); ?></head><body <?php body_class( is_front_page() ? '' : 'solid-top' ); ?><?php echo is_front_page() ? '' : ' data-solid="1"'; ?>><?php wp_body_open(); ?>""" + phpize(html[html.index(">", body_open) + 1:main_open])
footer = phpize(html[main_close:]).replace('<script src="/app.js"></script>', "<?php wp_footer(); ?>")
front = phpize(html[main_open:main_close])

# Featured listings straight from Showcase, right after the reviews strip
listings = """
<section id="listings" style="padding-top:48px"><div class="wrap">
<div class="head-row"><div><span class="kicker">Featured listings</span><h2 style="margin:0">Homes for sale right now</h2></div><a class="link" href="<?php echo esc_url( gwj_search_url() ); ?>">See all homes</a></div>
<div class="idx"><?php echo gwj_listings(); ?></div></div></section>
"""
front = front.replace('<section><div class="wrap intro reveal">', listings + '<section><div class="wrap intro reveal">', 1)
# Contact: use a WordPress form plugin's shortcode if set, else keep phone/email only
front = re.sub(r'<form class="c".*?</form>', '<?php echo gwj_contact_form(); ?>', front, flags=re.S)
# Remove the inline town <select> onsubmit hand-off to Sierra: search goes to the Showcase page instead
front = front.replace('onsubmit="event.preventDefault();location.href=this.town.value"', 'onsubmit="event.preventDefault();location.href=this.town.value"')
open(os.path.join(OUT, "header.php"), "w").write(header)
open(os.path.join(OUT, "footer.php"), "w").write(footer)
open(os.path.join(OUT, "front-page.php"), "w").write("<?php get_header(); ?>" + front + "<?php get_footer(); ?>")

page = """<?php get_header(); ?>
<div class="page-head"><div class="wrap"><h1><?php the_title(); ?></h1></div></div>
<section><div class="wrap <?php echo gwj_is_idx_page() ? 'idx' : 'prose'; ?>"><?php while ( have_posts() ) { the_post(); the_content(); } ?></div></section>
<?php get_footer(); ?>"""
for name in ("page.php", "index.php", "singular.php"): open(os.path.join(OUT, name), "w").write(page)

css = open(os.path.join(SITE, "styles.css")).read().replace("url(/img/", "url(img/")
css += """
/* WordPress + Showcase IDX */
.idx{min-height:200px}.idx a{color:var(--navy)}
.contact-fallback{background:#fff;border-radius:20px;padding:24px;box-shadow:var(--shadow)}
.admin-bar .top{top:32px}@media(max-width:782px){.admin-bar .top{top:46px}}
.wp-block-image img{border-radius:12px}
"""
open(os.path.join(OUT, "style.css"), "w").write("""/*
Theme Name: Greenville with Josh
Author: Amplify
Description: Josh Taylor's site. Listings come from the Showcase IDX plugin (set shortcodes in Appearance > Customize > Listings).
Version: 1.0.0
Requires PHP: 7.4
Text Domain: gwj
*/
""" + css)
shutil.copy(os.path.join(SITE, "app.js"), OUT)
for f in os.listdir(os.path.join(SITE, "img")): shutil.copy(os.path.join(SITE, "img", f), os.path.join(OUT, "img"))
shutil.copy(os.path.join(SITE, "favicon.svg"), OUT)
shutil.copy(os.path.join(ROOT, "src", "functions.php"), OUT)
print("theme built:", sorted(os.listdir(OUT)))
