<?php get_header(); ?>
<div class="hero"><div class="wrap">
<div class="hero-copy">
<h1>Greenville is home.<br>Let's find yours.</h1>
<p>I'm Josh Taylor. I grew up here, I sell homes here, and I'll walk you through every step in plain language.</p>
<div class="agent"><img src="<?php echo esc_url( get_template_directory_uri() ); ?>/img/josh-headshot.jpg" alt=""><div><b>Josh Taylor, Realtor®</b><span>XSell Upstate · <a href="tel:+18647527547">(864) 752-7547</a></span></div></div>
</div></div>
<div class="wrap finder-wrap"><div class="finder">
<div class="tabs" role="tablist"><button role="tab" aria-selected="true" data-pane="p-buy">Buy</button><button role="tab" aria-selected="false" data-pane="p-sell">Sell</button></div>
<form class="pane" id="p-buy" onsubmit="event.preventDefault();location.href=this.town.value">
<div class="bar-row"><label for="town">Homes for sale in</label><select id="town" name="town"><option value="<?php echo esc_url( gwj_search_url() ); ?>">All of the Upstate</option><option value="<?php echo esc_url( gwj_town_url( 'greenville' ) ); ?>">Greenville</option><option value="<?php echo esc_url( gwj_town_url( 'greer' ) ); ?>">Greer</option><option value="<?php echo esc_url( gwj_town_url( 'simpsonville' ) ); ?>">Simpsonville</option><option value="<?php echo esc_url( gwj_town_url( 'mauldin' ) ); ?>">Mauldin</option><option value="<?php echo esc_url( gwj_town_url( 'taylors' ) ); ?>">Taylors</option><option value="<?php echo esc_url( gwj_town_url( 'travelers-rest' ) ); ?>">Travelers Rest</option><option value="<?php echo esc_url( gwj_town_url( 'fountain-inn' ) ); ?>">Fountain Inn</option><option value="<?php echo esc_url( gwj_town_url( 'easley' ) ); ?>">Easley</option><option value="<?php echo esc_url( gwj_town_url( 'piedmont' ) ); ?>">Piedmont</option><option value="<?php echo esc_url( gwj_town_url( 'anderson' ) ); ?>">Anderson</option><option value="<?php echo esc_url( gwj_town_url( 'spartanburg' ) ); ?>">Spartanburg</option><option value="<?php echo esc_url( gwj_town_url( 'duncan' ) ); ?>">Duncan</option><option value="<?php echo esc_url( gwj_town_url( 'landrum' ) ); ?>">Landrum</option><option value="<?php echo esc_url( gwj_town_url( 'clemson' ) ); ?>">Clemson</option><option value="<?php echo esc_url( gwj_town_url( 'lake-keowee' ) ); ?>">Lake Keowee</option><option value="<?php echo esc_url( gwj_town_url( 'lake-hartwell' ) ); ?>">Lake Hartwell</option></select><button class="btn btn-navy" type="submit">Search homes</button></div>
<div class="quick"><a class="link" href="<?php echo esc_url( gwj_search_url() ); ?>">Search on a map</a><a class="link" href="<?php echo esc_url( gwj_search_url() ); ?>">Email me new listings</a><a class="link" href="#areas">Not sure where? Try the town finder</a></div></form>
<div class="pane" id="p-sell" hidden><div class="bar-row"><label>Thinking of selling?</label><p style="margin:0;color:var(--soft)">Get a free market analysis from Josh, based on recent sales near you.</p><a class="btn btn-navy" href="<?php echo esc_url( home_url( '/#contact' ) ); ?>">Get my home's value</a></div></div>
</div></div></div>

<div class="wrap ratings reveal"><span class="r-title">XSell Upstate team reviews</span>
<div class="r"><b>5.0</b><span class="stars" aria-hidden="true">★★★★★</span><span>Zillow · 85+ reviews</span></div>
<div class="r"><b>4.9</b><span class="stars" aria-hidden="true">★★★★★</span><span>Google · 129+ reviews</span></div>
<div class="r"><b>5.0</b><span class="stars" aria-hidden="true">★★★★★</span><span>Facebook · 69+ reviews</span></div></div>


<section id="listings" style="padding-top:48px"><div class="wrap">
<div class="head-row"><div><span class="kicker">Featured listings</span><h2 style="margin:0">Homes for sale right now</h2></div><a class="link" href="<?php echo esc_url( gwj_search_url() ); ?>">See all homes</a></div>
<div class="idx"><?php echo gwj_listings(); ?></div></div></section>
<section><div class="wrap intro reveal">
<div class="portrait"><img src="<?php echo esc_url( get_template_directory_uri() ); ?>/img/josh-headshot.jpg" alt="Josh Taylor"><div class="badge"><b><span class="dot"></span>Available 24/7</b>for questions and showings</div></div>
<div><span class="kicker">Hi, I'm Josh</span>
<p class="lede">This city and the towns around it aren't just my market. They're where I grew up, where I go to church, and where I volunteer.</p>
<p class="soft">I've been a full-time agent for more than five years, mostly helping first-time buyers and people selling a home. Real estate and home repair run in my family, so I'll often spot a problem on the first walk-through, before we ever get to an inspection. If something about buying or selling doesn't make sense, call me and I'll explain it.</p>
<p class="sig">Josh</p>
<div class="stats"><div><b data-count="5" data-suffix="+">5+</b><span>years full-time</span></div><div><b data-count="50" data-suffix="+">50+</b><span>SC families helped</span></div><div><b data-count="140" data-suffix="+">140+</b><span>five-star reviews for the XSell team</span></div><div><b data-count="40" data-suffix="+">40+</b><span>XSell agents behind you</span></div></div>
</div></div></section>

<section style="padding-top:0"><div class="wrap duo">
<article class="panel reveal" id="buying"><span class="kicker">Buying</span><h2>Your first home, without the guesswork</h2>
<ul><li>A clear budget, plus the SC down payment assistance programs you may qualify for</li><li>Trusted Greenville contractors when something needs fixing</li><li>Builder relationships that help on new construction</li><li>After closing, a reminder to file for SC's 4% owner-occupied tax rate</li></ul>
<div class="acts"><a class="btn btn-navy" href="<?php echo esc_url( gwj_search_url() ); ?>">Search homes</a><a class="link" href="<?php echo esc_url( home_url( '/#listings' ) ); ?>">See our team's listings</a></div></article>
<article class="panel reveal" id="selling"><span class="kicker">Selling</span><h2>Get seen, and get to closing</h2>
<ul><li>Hand-picked photographers and videographers</li><li>Zillow Showcase and other tools that keep your home in front of buyers</li><li>I talk with every buyer's agent and lender before advising you on an offer</li><li>A Best of Zillow team behind every sale</li></ul>
<div class="track-rec"><div><b>$70M+</b><span>sold by the XSell team</span></div><div><b>300+</b><span>homes sold</span></div><div><b>97%</b><span>of asking price, on average</span></div></div>
<div class="acts"><a class="btn btn-navy" href="<?php echo esc_url( home_url( '/#contact' ) ); ?>">Get your home's value</a><a class="link" href="#contact">Talk it through</a></div></article>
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
<a class="btn btn-green" href="<?php echo esc_url( home_url( '/#contact' ) ); ?>">Get pre-approved</a>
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
<ul class="towns"><li><a href="<?php echo esc_url( gwj_town_url( 'greenville' ) ); ?>" data-tags="downtown"><b>Greenville</b><span>Downtown, Main Street, Falls Park</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'greer' ) ); ?>" data-tags="commute small new"><b>Greer</b><span>Small-town downtown, near GSP</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'simpsonville' ) ); ?>" data-tags="new commute"><b>Simpsonville</b><span>Suburbs and new neighborhoods</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'mauldin' ) ); ?>" data-tags="downtown commute"><b>Mauldin</b><span>Minutes from downtown</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'taylors' ) ); ?>" data-tags="downtown value"><b>Taylors</b><span>Close in, good value</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'travelers-rest' ) ); ?>" data-tags="small outdoors downtown"><b>Travelers Rest</b><span>Swamp Rabbit Trail town</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'fountain-inn' ) ); ?>" data-tags="small new"><b>Fountain Inn</b><span>Small town, newer builds</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'easley' ) ); ?>" data-tags="small value"><b>Easley</b><span>Small town, more space</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'piedmont' ) ); ?>" data-tags="value commute"><b>Piedmont</b><span>Quiet, between cities</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'anderson' ) ); ?>" data-tags="lake value commute"><b>Anderson</b><span>Near Lake Hartwell</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'spartanburg' ) ); ?>" data-tags="commute value"><b>Spartanburg</b><span>Its own downtown, on I-85</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'duncan' ) ); ?>" data-tags="commute new"><b>Duncan</b><span>I-85 commute, new builds</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'landrum' ) ); ?>" data-tags="small outdoors"><b>Landrum</b><span>Foothills small town</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'clemson' ) ); ?>" data-tags="lake small"><b>Clemson</b><span>College town by the lake</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'lake-keowee' ) ); ?>" data-tags="lake outdoors"><b>Lake Keowee</b><span>Lake life</span></a></li><li><a href="<?php echo esc_url( gwj_town_url( 'lake-hartwell' ) ); ?>" data-tags="lake outdoors"><b>Lake Hartwell</b><span>Lake life</span></a></li></ul></div></section>

<section id="faq" style="padding-top:0"><div class="wrap faq reveal"><div><span class="kicker">First-time buyers</span><h2>Questions I hear every week</h2><p style="color:var(--soft)">Short answers to get you started. For your situation, call or text and ask.</p><a class="btn btn-navy" href="tel:+18647527547">Ask Josh</a></div><div><details class="qa"><summary>How much do I need for a down payment in South Carolina?</summary><p>Less than most people think. Many first-time buyers put down 3 to 5%, and some loans need nothing down. SC Housing and other programs offer down payment help to buyers who qualify. Josh will walk you through which ones fit before you start looking.</p></details><details class="qa"><summary>Should I get pre-approved before I look at homes?</summary><p>Yes. A pre-approval tells you your real budget and shows sellers you're serious. In a multiple-offer situation it can be the difference. Josh can connect you with local lenders he trusts.</p></details><details class="qa"><summary>What is the 4% property tax rate?</summary><p>In South Carolina, the home you live in is taxed at a 4% assessment ratio instead of 6%. It doesn't happen on its own, so you have to apply with the county after you close. Josh reminds every buyer to file.</p></details><details class="qa"><summary>I'm buying new construction. Do I still need an inspection?</summary><p>Yes, and ideally two. Inspect before closing, then schedule a second inspection before your builder's 12-month warranty ends so anything that shows up gets fixed on their dime.</p></details><details class="qa"><summary>How much does it cost to work with Josh as a buyer?</summary><p>Buyer agent pay is now agreed to in writing before you tour homes. In many deals the seller still covers some or all of it. Josh will explain the agreement in plain language before you sign anything.</p></details><details class="qa"><summary>What's my home worth?</summary><p>It depends on recent sales right around you, not a national estimate. Request a free market analysis and Josh will put one together for your address.</p></details></div></div></section>

<section id="contact" style="padding-top:0"><div class="wrap"><div class="contact reveal">
<div class="direct"><span class="kicker">Get in touch</span><h2>Buying your first home, or ready to sell?</h2><p style="color:var(--soft)">Call or text anytime. Josh answers nights and weekends too.</p>
<a class="big" href="tel:+18647527547">(864) 752-7547</a><a href="mailto:Joshua@XSellUpstate.com">Joshua@XSellUpstate.com</a>
<p class="fine" style="margin-top:18px">XSell Upstate · 490 Garlington Rd, Greenville, SC 29615</p></div>
<?php echo gwj_contact_form(); ?>
</div></div></section>
<?php get_footer(); ?>