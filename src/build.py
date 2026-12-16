"""Builds the Greenville with Josh static site into ../site."""
import json, os
OUT = os.path.join(os.path.dirname(__file__), "..", "site")
S = "https://joshua.xsellupstate.com"   # Josh's Sierra Interactive site (IDX + CRM)
PHONE, TEL = "(864) 752-7547", "+18647527547"
EMAIL = "Joshua@XSellUpstate.com"
HEADSHOT = "/img/josh-headshot.jpg"
SEARCH_ALL = f"{S}/property-search/results/"
MAP = f"{S}/property-search/results/?searchtype=3"
VALUE = f"{S}/sellers/free-market-analysis/"
TRACKER = f"{S}/property-search/property-tracker/#register"
TOWNS = [("Greenville","greenville"),("Greer","greer"),("Simpsonville","simpsonville"),("Mauldin","mauldin"),
 ("Taylors","taylors"),("Travelers Rest","travelers-rest"),("Fountain Inn","fountain-inn"),("Easley","easley"),
 ("Piedmont","piedmont"),("Anderson","anderson"),("Spartanburg","spartanburg"),("Duncan","duncan"),
 ("Landrum","landrum"),("Clemson","clemson"),("Lake Keowee","lake-keowee"),("Lake Hartwell","lake-hartwell")]
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,500&family=Public+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">'
GA_ID = "G-V0J2V6LMTB"  # Google Analytics 4 measurement ID (Josh's)
GA = f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","{GA_ID}");</script>'

TAGS = {"greenville":"downtown","greer":"commute small new","simpsonville":"new commute","mauldin":"downtown commute",
 "taylors":"downtown value","travelers-rest":"small outdoors downtown","fountain-inn":"small new","easley":"small value",
 "piedmont":"value commute","anderson":"lake value commute","spartanburg":"commute value","duncan":"commute new",
 "landrum":"small outdoors","clemson":"lake small","lake-keowee":"lake outdoors","lake-hartwell":"lake outdoors"}
BLURB = {"greenville":"Downtown, Main Street, Falls Park","greer":"Small-town downtown, near GSP","simpsonville":"Suburbs and new neighborhoods",
 "mauldin":"Minutes from downtown","taylors":"Close in, good value","travelers-rest":"Swamp Rabbit Trail town","fountain-inn":"Small town, newer builds",
 "easley":"Small town, more space","piedmont":"Quiet, between cities","anderson":"Near Lake Hartwell","spartanburg":"Its own downtown, on I-85",
 "duncan":"I-85 commute, new builds","landrum":"Foothills small town","clemson":"College town by the lake","lake-keowee":"Lake life","lake-hartwell":"Lake life"}

# Structured data for Google and AI assistants. Areas come from Josh's own service-area list.
AREAS = ["Greenville","Greer","Taylors","Travelers Rest","Mauldin","Simpsonville","Fountain Inn","Easley",
 "Anderson","Spartanburg","Clemson","Seneca","Walhalla","Salem","Keowee Key"]
SAME_AS = ["https://facebook.com/joshuataylorRE","https://www.tiktok.com/@gvlwithjosh"]  # add Instagram once Josh's new handle is set
AGENT_LD = json.dumps({"@context":"https://schema.org","@type":"RealEstateAgent","name":"Josh Taylor",
 "alternateName":"Greenville with Josh","slogan":"Real Estate Made Clear.","telephone":PHONE,"email":EMAIL,
 "url":"https://greenvillewithjosh.com","image":"https://greenvillewithjosh.com"+HEADSHOT,
 "parentOrganization":{"@type":"RealEstateAgent","name":"XSell Upstate"},
 "address":{"@type":"PostalAddress","streetAddress":"490 Garlington Rd","addressLocality":"Greenville","addressRegion":"SC","postalCode":"29615"},
 "areaServed":[{"@type":"City","name":a+", SC"} for a in AREAS]+[{"@type":"Place","name":"Lake Keowee and Lake Jocassee area, SC"}],
 "knowsAbout":["First-time home buyers","Home selling","New construction","Real estate investment properties"],
 "sameAs":SAME_AS})

def head(title, desc, path, solid=False):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{GA}
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="https://greenvillewithjosh.com{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://greenvillewithjosh.com/img/liberty-bridge.jpg">
{FONTS}<link rel="stylesheet" href="/styles.css"><link rel="icon" href="/favicon.svg">
<script type="application/ld+json">{AGENT_LD}</script>
</head><body{' data-solid="1"' if solid else ''}><a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="name" href="/"><b>Josh Taylor</b><span>Greenville with Josh · XSell Upstate</span></a>
<nav><ul><li><a href="{SEARCH_ALL}">Search homes</a></li><li><a href="/#buying">Buying</a></li><li><a href="/#selling">Selling</a></li><li><a href="/#areas">Towns</a></li><li><a href="/#faq">FAQ</a></li><li><a href="/about/">About</a></li></ul></nav>
<a class="btn btn-green tel" href="tel:{TEL}">Call or text {PHONE}</a>
<button class="menu" aria-label="Menu">Menu</button>
</div></header><main id="main">"""

FOOT = f"""</main><footer><div class="wrap">
<div><h3>Josh Taylor, Realtor®</h3><p>Greenville native. Full-time agent helping first-time buyers and sellers across the Upstate.</p>
<p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="https://facebook.com/joshuataylorRE">Facebook</a></p></div>
<div><h3>Homes</h3><ul><li><a href="{SEARCH_ALL}">Search all homes</a></li><li><a href="{MAP}">Map search</a></li><li><a href="{S}/featured-listings/">Featured listings</a></li><li><a href="{TRACKER}">New-listing alerts</a></li><li><a href="{VALUE}">Home value</a></li></ul></div>
<div><h3>XSell Upstate</h3><p>Greg Taylor, Broker in Charge<br>490 Garlington Rd<br>Greenville, SC 29615</p><p><a href="{S}/about/">Thinking about a real estate career? Join XSell</a></p></div>
<div class="legal">© 2026 Josh Taylor, XSell Upstate. Home search is provided through XSell Upstate's IDX website. Listing data comes from MLS Internet Data Exchange programs and is deemed reliable but not guaranteed. Equal Housing Opportunity. · <a href="/privacy/">Privacy</a> · Photo: Liberty Bridge by Thomson200, CC0 · Site by <a href="https://amplifyyourbusiness.io">Amplify</a></div>
</div></footer><a class="fab" href="tel:{TEL}">Call or text Josh</a><script src="/app.js"></script></body></html>"""

def write(path, body):
    p = os.path.join(OUT, "404.html") if path == "/404" else os.path.join(OUT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(body)

town_opts = "".join(f'<option value="{S}/{slug}/">{t}</option>' for t, slug in TOWNS)
towns = "".join(f'<li><a href="{S}/{slug}/" data-tags="{TAGS[slug]}"><b>{t}</b><span>{BLURB[slug]}</span></a></li>' for t, slug in TOWNS)

FAQS = [
 ('How much do I need for a down payment in South Carolina?',
  'Less than most people think. Many first-time buyers put down 3 to 5%, and some loans need nothing down. SC Housing and other programs offer down payment help to buyers who qualify. Josh will walk you through which ones fit before you start looking.'),
 ('Should I get pre-approved before I look at homes?',
  "Yes. A pre-approval tells you your real budget and shows sellers you're serious. In a multiple-offer situation it can be the difference. Josh can connect you with local lenders he trusts."),
 ('What is the 4% property tax rate?',
  "In South Carolina, the home you live in is taxed at a 4% assessment ratio instead of 6%. It doesn't happen on its own, so you have to apply with the county after you close. Josh reminds every buyer to file."),
 ("I'm buying new construction. Do I still need an inspection?",
  "Yes, and ideally two. Inspect before closing, then schedule a second inspection before your builder's 12-month warranty ends so anything that shows up gets fixed on their dime."),
 ('How much does it cost to work with Josh as a buyer?',
  'Buyer agent pay is now agreed to in writing before you tour homes. In many deals the seller still covers some or all of it. Josh will explain the agreement in plain language before you sign anything.'),
 ("What's my home worth?",
  'It depends on recent sales right around you, not a national estimate. Request a free market analysis and Josh will put one together for your address.'),
]
faq_html = "".join(f'<details class="qa"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS)
FAQ_LD = json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
 {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in FAQS]})

home = head("Josh Taylor | Greenville, SC Realtor | Greenville with Josh",
 "Josh Taylor is a Greenville, SC Realtor with XSell Upstate who helps first-time buyers and home sellers across the Upstate. Search homes, estimate a payment, or call (864) 752-7547.", "/") + f"""
<div class="hero"><div class="wrap">
<div class="hero-copy">
<span class="kicker" style="background:rgba(9,181,38,.18);color:#8ff09f">Real Estate Made Clear.</span>
<h1>Greenville is home.<br>Let's find yours.</h1>
<p>I'm Josh Taylor. I grew up here, I sell homes here, and I'll walk you through every step in plain language.</p>
<div class="agent"><img src="{HEADSHOT}" alt=""><div><b>Josh Taylor, Realtor®</b><span>XSell Upstate · <a href="tel:{TEL}">{PHONE}</a></span></div></div>
</div></div>
<div class="wrap finder-wrap"><div class="finder">
<div class="tabs" role="tablist"><button role="tab" aria-selected="true" data-pane="p-buy">Buy</button><button role="tab" aria-selected="false" data-pane="p-sell">Sell</button></div>
<form class="pane" id="p-buy" onsubmit="event.preventDefault();location.href=this.town.value">
<div class="bar-row"><label for="town">Homes for sale in</label><select id="town" name="town"><option value="{SEARCH_ALL}">All of the Upstate</option>{town_opts}</select><button class="btn btn-navy" type="submit">Search homes</button></div>
<div class="quick"><a class="link" href="{MAP}">Search on a map</a><a class="link" href="{TRACKER}">Email me new listings</a><a class="link" href="#areas">Not sure where? Try the town finder</a></div></form>
<div class="pane" id="p-sell" hidden><div class="bar-row"><label>Thinking of selling?</label><p style="margin:0;color:var(--soft)">Get a free market analysis from Josh, based on recent sales near you.</p><a class="btn btn-navy" href="{VALUE}">Get my home's value</a></div></div>
</div></div></div>

<div class="wrap ratings reveal"><span class="r-title">XSell Upstate team reviews</span>
<div class="r"><b>5.0</b><span class="stars" aria-hidden="true">★★★★★</span><span>Zillow · 85+ reviews</span></div>
<div class="r"><b>4.9</b><span class="stars" aria-hidden="true">★★★★★</span><span>Google · 129+ reviews</span></div>
<div class="r"><b>5.0</b><span class="stars" aria-hidden="true">★★★★★</span><span>Facebook · 69+ reviews</span></div></div>

<section><div class="wrap intro reveal">
<div class="portrait"><img src="{HEADSHOT}" alt="Josh Taylor"><div class="badge"><b><span class="dot"></span>Available 24/7</b>for questions and showings</div></div>
<div><span class="kicker">Hi, I'm Josh</span>
<p class="lede">This city and the towns around it aren't just my market. They're where I grew up, where I go to church, and where I volunteer.</p>
<p class="soft">I've been a full-time agent for more than five years, mostly helping first-time buyers and people selling a home. Real estate and home repair run in my family, so I'll often spot a problem on the first walk-through, before we ever get to an inspection. If something about buying or selling doesn't make sense, call me and I'll explain it.</p>
<p class="sig">Josh</p>
<div class="stats"><div><b data-count="5" data-suffix="+">5+</b><span>years full-time</span></div><div><b data-count="50" data-suffix="+">50+</b><span>SC families helped</span></div><div><b data-count="140" data-suffix="+">140+</b><span>five-star reviews for the XSell team</span></div><div><b data-count="40" data-suffix="+">40+</b><span>XSell agents behind you</span></div></div>
</div></div></section>

<section style="padding-top:0"><div class="wrap duo">
<article class="panel reveal" id="buying"><span class="kicker">Buying</span><h2>Your first home, or your next one</h2>
<p>First-time buyers are my specialty. I also help move-up buyers, families relocating to the Upstate and investors.</p>
<ul><li>A clear budget, plus the SC down payment assistance programs you may qualify for</li><li>Moving up? Help planning your sale and your purchase together</li><li>Relocating? A local's guide to the towns and neighborhoods that fit you</li><li>Investing? Help finding and weighing rental and investment properties</li><li>Builder relationships that help on new construction</li><li>Trusted Greenville contractors when something needs fixing</li><li>After closing, a reminder to file for SC's 4% owner-occupied tax rate</li></ul>
<div class="acts"><a class="btn btn-navy" href="{SEARCH_ALL}">Search homes</a><a class="link" href="{S}/featured-listings/">See our team's listings</a></div></article>
<article class="panel reveal" id="selling"><span class="kicker">Selling</span><h2>Get seen, and get to closing</h2>
<ul><li>Hand-picked photographers and videographers</li><li>Zillow Showcase and other tools that keep your home in front of buyers</li><li>I talk with every buyer's agent and lender before advising you on an offer</li><li>A Best of Zillow team behind every sale</li></ul>
<div class="track-rec"><div><b>$70M+</b><span>sold by the XSell team</span></div><div><b>300+</b><span>homes sold</span></div><div><b>97%</b><span>of asking price, on average</span></div></div>
<div class="acts"><a class="btn btn-navy" href="{VALUE}">Get your home's value</a><a class="link" href="#contact">Talk it through</a></div></article>
</div></section>

<section id="payment" style="padding-top:0"><div class="wrap"><div class="calcband reveal">
<div><span class="kicker" style="background:rgba(9,181,38,.18);color:#8ff09f">Payment estimator</span><h2>What would my monthly payment be?</h2><p>Move the numbers and see a rough monthly cost, including Upstate property taxes. Josh can connect you with a lender for a real quote.</p>
<form class="calc" id="calc" onsubmit="event.preventDefault()">
<label class="full">Home price<input name="price" type="number" inputmode="numeric" min="50000" step="5000" value="325000"></label>
<label class="full">Down payment <span id="downOut"></span><input name="down" type="range" min="0" max="40" step="1" value="5"></label>
<label>Interest rate (%)<input name="rate" type="number" step="0.05" min="0" max="15" value="7.0"></label>
<label>Loan term<select name="term" style="font:inherit;font-size:16px;padding:.75em .85em;border-radius:12px;border:0"><option value="30">30 years</option><option value="15">15 years</option></select></label>
<label class="full">Home insurance per month<input name="ins" type="number" min="0" step="10" value="150"></label>
</form></div>
<div class="out" aria-live="polite"><div class="fine" style="margin-bottom:6px">Estimated payment</div><div class="big" id="total"></div><div class="bar"></div><ul class="legend"></ul>
<a class="btn btn-green" href="{S}/buyers/mortgage-pre-approval/">Get pre-approved</a>
<p class="fine" style="margin-top:14px">Rough estimate only. The example rate is near the late-2026 national average. Taxes use about 0.55% a year for an owner-occupied home in SC. Mortgage insurance is added under 20% down. Your lender's numbers will differ.</p></div>
</div></div></section>

<section style="padding-top:0"><div class="wrap">
<div class="head-row"><div><span class="kicker">Recent moves</span><h2 style="margin:0">A few families I've helped</h2></div><div class="arrows"><button class="prev" aria-label="Previous story">←</button><button class="next" aria-label="Next story">→</button></div></div>
<div class="track" tabindex="0" aria-label="Client stories">
<article class="story"><div class="q">“</div><h3>A 12-year wait, over</h3><p>A family who'd wanted a home for 12 years finally found the one that was right for them.</p></article>
<article class="story"><div class="q">“</div><h3>Winning against 15 offers</h3><p>A first-time buyer won a home with 15 offers on it, and the appraisal still came in above our price.</p></article>
<article class="story"><div class="q">“</div><h3>First in line on new construction</h3><p>With three competing offers on a new build, a builder relationship got ours confirmed first.</p></article>
<article class="story"><div class="q">“</div><h3>A smooth move from out of state</h3><p>A widow relocating to Greenville settled into a safe neighborhood that fit her well.</p></article>
<article class="story"><div class="q">“</div><h3>A tax refund nobody expected</h3><p>While selling, one family learned they'd been overpaying property taxes for years. We won back tens of thousands.</p></article>
</div></div></section>

<section id="areas" style="padding-top:0"><div class="wrap reveal"><span class="kicker">Town finder</span><h2>Not sure where to look? Start with what matters.</h2>
<p style="color:var(--soft);max-width:40em;margin:0">Pick one or more and the towns that fit will light up. It's a general guide, so ask Josh about specific neighborhoods.</p>
<div class="chips"><button class="chip" aria-pressed="false" data-tag="downtown">Near downtown Greenville</button><button class="chip" aria-pressed="false" data-tag="small">Small-town feel</button><button class="chip" aria-pressed="false" data-tag="lake">Lake life</button><button class="chip" aria-pressed="false" data-tag="outdoors">Trails and outdoors</button><button class="chip" aria-pressed="false" data-tag="new">New construction</button><button class="chip" aria-pressed="false" data-tag="value">More house for the money</button><button class="chip" aria-pressed="false" data-tag="commute">Easy I-85 commute</button></div>
<p class="count" aria-live="polite"></p>
<ul class="towns">{towns}</ul></div></section>

<section id="faq" style="padding-top:0"><div class="wrap faq reveal"><div><span class="kicker">First-time buyers</span><h2>Questions I hear every week</h2><p style="color:var(--soft)">Short answers to get you started. For your situation, call or text and ask.</p><a class="btn btn-navy" href="tel:{TEL}">Ask Josh</a></div><div>{faq_html}</div></div></section>
<script type="application/ld+json">{FAQ_LD}</script>

<section id="contact" style="padding-top:0"><div class="wrap"><div class="contact reveal">
<div class="direct"><span class="kicker">Get in touch</span><h2>Buying your first home, or ready to sell?</h2><p style="color:var(--soft)">Call or text anytime. Josh answers nights and weekends too.</p>
<a class="big" href="tel:{TEL}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a>
<p class="fine" style="margin-top:18px">XSell Upstate · 490 Garlington Rd, Greenville, SC 29615</p></div>
<form class="c" name="contact" method="POST" data-netlify="true" netlify-honeypot="company" action="/thanks/">
<input type="hidden" name="form-name" value="contact"><input type="hidden" name="interest" value="Buy a home"><p class="hidden"><label>Leave blank <input name="company"></label></p>
<div><div style="font-weight:600;font-size:.9rem;margin-bottom:8px">I'm looking to</div><div class="seg"><button type="button" class="chip" aria-pressed="true">Buy a home</button><button type="button" class="chip" aria-pressed="false">Sell my home</button><button type="button" class="chip" aria-pressed="false">Buy and sell</button><button type="button" class="chip" aria-pressed="false">Ask a question</button></div></div>
<label>Your name<input name="name" required autocomplete="name"></label>
<label>Phone or email<input name="contact" required></label>
<label>Message<textarea name="message" rows="3" placeholder="Where are you hoping to live, and when?"></textarea></label>
<div><button class="btn btn-green" type="submit">Send to Josh</button></div></form>
</div></div></section>
""" + FOOT
write("/", home)

about = head("About Josh Taylor | Greenville, SC Realtor", "Meet Josh Taylor, a Greenville native and full-time Realtor with XSell Upstate.", "/about/", True) + f"""
<div class="page-head"><div class="wrap"><h1>Josh Taylor</h1><p>Greenville, SC Realtor with XSell Upstate. I work mostly with first-time buyers and home sellers, and I help move-up buyers, people relocating and investors too. Real Estate Made Clear.</p></div></div>
<section><div class="wrap intro"><div class="portrait"><img src="{HEADSHOT}" alt="Josh Taylor"></div>
<div class="prose">
<p>I grew up in Greenville, so this city and the towns around it aren't just my market. They're home. I've been a full-time agent for more than five years and have helped over 50 South Carolina families buy and sell homes.</p>
<h2>A family business</h2>
<p>I work alongside my family at XSell Upstate, the brokerage my dad started about ten years ago. Our 40+ agents have earned more than 140 five-star reviews, and any of them can help while I work on your move. I've also completed extra training in property inspections, disclosures, market analysis and real estate law.</p>
<h2>Around town</h2>
<p>I hold a leadership position in the Greenville Mastermind networking group, attend Brookwood Church in Simpsonville, and volunteer with Veritas Preparatory School and nonprofits around town. I also get real estate coaching and coach other agents, because this business keeps changing.</p>
<p><a class="btn btn-navy" href="tel:{TEL}">Call or text Josh</a> &nbsp; <a class="link" href="mailto:{EMAIL}">Email</a></p>
</div></div></section>
""" + FOOT
write("/about/", about)
simple = lambda t, h, b: head(t + " | Greenville with Josh", t, h, True) + f'<div class="page-head"><div class="wrap">{b}</div></div><section></section>' + FOOT
write("/thanks/", simple("Thanks", "/thanks/", f'<h1>Thanks. Your message is on its way.</h1><p>Josh will get back to you soon. Need him now? Call or text <a href="tel:{TEL}">{PHONE}</a>.</p><p><a class="btn btn-navy" href="{SEARCH_ALL}">Browse homes</a></p>'))
write("/privacy/", simple("Privacy", "/privacy/", f'<h1>Privacy</h1><div class="prose"><p>When you send a message through this site, we collect the name, contact details and message you give us and use them only to reply to you about real estate. We do not sell your information. This site also uses Google Analytics, which uses cookies to show us how visitors find and use the site, like which pages get the most views. We use it only to make the site better. Home searches, saved searches and listing alerts run on XSell Upstate\'s property search site, which has its own <a href="{S}/privacy-policy/">privacy policy</a>. Questions? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>'))
write("/404", simple("Page not found", "/404", f'<h1>That page moved.</h1><p><a class="btn btn-navy" href="{SEARCH_ALL}">Search homes</a> &nbsp; <a class="link" href="/">Home</a></p>'))
# Sitemap and robots.txt, so search engines and AI assistants can find every page
PAGES = ["/", "/about/", "/privacy/"]
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
 + "".join(f"<url><loc>https://greenvillewithjosh.com{u}</loc></url>\n" for u in PAGES) + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write("# Search engines and AI assistants are welcome to read this site.\n"
 + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in ["GPTBot","OAI-SearchBot","ChatGPT-User","ClaudeBot","Claude-SearchBot","Claude-User","PerplexityBot","Google-Extended","Applebot-Extended","Bingbot","Googlebot"])
 + "User-agent: *\nAllow: /\nDisallow: /thanks/\n\nSitemap: https://greenvillewithjosh.com/sitemap.xml\n")

print("built")
