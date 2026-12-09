<?php
/**
 * Greenville with Josh theme. Listings come from the Showcase IDX plugin.
 * Set the shortcodes in Appearance > Customize > Listings and contact.
 */
add_action( 'after_setup_theme', function () {
	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'html5', array( 'search-form', 'gallery', 'caption', 'style', 'script' ) );
} );

add_action( 'wp_enqueue_scripts', function () {
	$v = wp_get_theme()->get( 'Version' );
	wp_enqueue_style( 'gwj-fonts', 'https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,500&family=Public+Sans:wght@400;500;600;700&display=swap', array(), null );
	wp_enqueue_style( 'gwj', get_stylesheet_uri(), array( 'gwj-fonts' ), $v );
	wp_enqueue_script( 'gwj', get_template_directory_uri() . '/app.js', array(), $v, true );
} );

add_action( 'wp_head', function () {
	echo '<link rel="icon" href="' . esc_url( get_template_directory_uri() . '/favicon.svg' ) . '">' . "\n";
	if ( is_front_page() ) {
		echo '<meta name="description" content="Josh Taylor is a Greenville, SC Realtor with XSell Upstate who helps first-time buyers and home sellers across the Upstate. Search homes, estimate a payment, or call (864) 752-7547.">' . "\n";
	}
} );

add_filter( 'document_title_parts', function ( $t ) {
	if ( is_front_page() ) {
		$t = array( 'title' => 'Josh Taylor | Greenville, SC Realtor | Greenville with Josh' );
	}
	return $t;
} );

/* Customizer: where Showcase lives on this site, and which shortcodes to show. */
add_action( 'customize_register', function ( $c ) {
	$c->add_section( 'gwj_idx', array( 'title' => 'Listings and contact', 'priority' => 30 ) );
	$fields = array(
		'gwj_search_path'    => array( 'Showcase search page path', '/search/', 'The page you chose as the Showcase IDX search page.' ),
		'gwj_listings_code'  => array( 'Home page listings shortcode', '', 'Paste a Showcase hotsheet or slideshow shortcode, for example Josh\'s featured listings.' ),
		'gwj_contact_code'   => array( 'Contact form shortcode', '', 'Optional. A form plugin shortcode (WPForms, Contact Form 7, etc.). Empty shows phone and email.' ),
	);
	foreach ( $fields as $id => $f ) {
		$c->add_setting( $id, array( 'default' => $f[1], 'sanitize_callback' => 'wp_kses_post' ) );
		$c->add_control( $id, array( 'label' => $f[0], 'description' => $f[2], 'section' => 'gwj_idx', 'type' => 'text' ) );
	}
} );

function gwj_search_url() {
	return home_url( get_theme_mod( 'gwj_search_path', '/search/' ) );
}

/* A town links to a page with that slug + "-homes" (e.g. /greer-homes/) when one exists, else to the search page. */
function gwj_town_url( $slug ) {
	$page = get_page_by_path( $slug . '-homes' );
	return $page ? get_permalink( $page ) : gwj_search_url();
}

function gwj_listings() {
	$code = trim( (string) get_theme_mod( 'gwj_listings_code', '' ) );
	if ( '' === $code ) {
		return current_user_can( 'edit_theme_options' )
			? '<p class="fine">Add Josh\'s featured listings in Appearance &gt; Customize &gt; Listings and contact. (Only admins see this note.)</p>'
			: '<p><a class="btn btn-navy" href="' . esc_url( gwj_search_url() ) . '">Search all homes for sale</a></p>';
	}
	return do_shortcode( $code );
}

function gwj_contact_form() {
	$code = trim( (string) get_theme_mod( 'gwj_contact_code', '' ) );
	if ( '' !== $code ) {
		return '<div class="contact-fallback">' . do_shortcode( $code ) . '</div>';
	}
	return '<div class="contact-fallback"><h3>Call or text Josh</h3><p><a class="btn btn-green" href="tel:+18647527547">(864) 752-7547</a></p><p><a href="mailto:Joshua@XSellUpstate.com">Joshua@XSellUpstate.com</a></p></div>';
}

/* Pages that hold Showcase shortcodes get a wide layout instead of the narrow text column. */
function gwj_is_idx_page() {
	global $post;
	return $post && ( has_shortcode( $post->post_content, 'showcaseidx' ) || false !== strpos( $post->post_content, '[showcase' ) || untrailingslashit( get_permalink( $post ) ) === untrailingslashit( gwj_search_url() ) );
}
